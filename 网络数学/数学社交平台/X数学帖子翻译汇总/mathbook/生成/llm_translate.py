# -*- coding: utf-8 -*-
r"""llm_translate.py —— 用智谱 GLM 把 OCR 英文散文译为中文（带磁盘缓存）。

* key 复用 ~/.codebuddy/mcp.json 中 GLM-OCR MCP 的 GLMOCR_API_KEY；
* 只处理"散文行"（含英文单词的行）；公式、命令、编号交给调用方原样保留；
* 结果按原文缓存到 _tr_cache.json，重跑不重复请求（可断点续跑）；
* 请求失败 / 解析失败 → 逐条重试 → 仍失败则返回原文（不写缓存，下次再试）。

用法（自检）：python llm_translate.py
"""
import io
import json
import os
import re
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

import requests

sys.stdout.reconfigure(encoding="utf-8")

D = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(D, "_tr_cache.json")
MCP_JSON = os.path.join(os.path.expanduser("~"), ".codebuddy", "mcp.json")
URL = "https://open.bigmodel.cn/api/paas/v4/chat/completions"
MODEL = "glm-4-flash"
WORKERS = 8
BATCH = 20

SYS = (
    "你是中文数学书的译审。用户给出一个 JSON 对象，键是编号、值是英文片段，"
    "请你把每个片段里的英文散文译成简洁通顺的数学中文，并以 JSON 对象回答："
    "键仍是编号，值是译文。硬性要求：\n"
    "1. 只输出 JSON，不要解释；不要用 markdown 代码块包裹；\n"
    "2. 片段里的 @@数字@@ 占位符、公式、数字、日期、人名、账号名一律原样保留；\n"
    "3. 数学术语用大陆通用译法（integral=积分，series=级数，convergent=收敛，"
    "eigenvalue=特征值，etc.）；\n"
    "4. 已是中文的片段原样返回；只有公式没有散文的片段原样返回；\n"
    "5. 译文里不要出现反斜杠、不要出现 $ 符号；\n"
    "6. 每个键都必须出现，值的长度可以很短。"
)

_lock = threading.Lock()
_cache = None
_dirty = 0
_stats = {"hit": 0, "req": 0, "fail": 0}

EN_WORD = re.compile(r"(?<![\w\\])[A-Za-z]{3,}(?![\w])")
CJK = re.compile(r"[\u3400-\u9fff]")
# 屏蔽 \command 及其花括号参数，避免把 \mathrm{sin} 之类的命令当成英文
CMD_MASK = re.compile(r"\\[A-Za-z]+\s*(?:\{[^{}]*\})*")


def _api_key():
    with io.open(MCP_JSON, encoding="utf-8") as f:
        cfg = json.load(f)
    return cfg["mcpServers"]["GLM-OCR MCP"]["env"]["GLMOCR_API_KEY"]


def need_translate(s):
    """只译"有英文散文"的片段；纯公式 / 纯中文 / 纯数字不译。"""
    if not s or not s.strip():
        return False
    return bool(EN_WORD.search(CMD_MASK.sub(" ", s)))


def load_cache():
    global _cache
    with _lock:
        if _cache is None:
            try:
                with io.open(CACHE, encoding="utf-8") as f:
                    _cache = json.load(f)
            except Exception:                                          # noqa: BLE001
                _cache = {}
    return _cache


def save_cache(force=False):
    global _dirty
    with _lock:
        if not _dirty and not force:
            return
        _dirty = 0
        tmp = CACHE + ".tmp"
        with io.open(tmp, "w", encoding="utf-8", newline="\n") as f:
            f.write(json.dumps(_cache, ensure_ascii=False, indent=0))
        os.replace(tmp, CACHE)


def _chat(user, timeout=120):
    r = requests.post(
        URL,
        json={"model": MODEL, "temperature": 0.2,
              "response_format": {"type": "json_object"},
              "messages": [{"role": "system", "content": SYS},
                           {"role": "user", "content": user}]},
        headers={"Authorization": "Bearer " + _api_key()},
        timeout=timeout)
    if r.status_code != 200:
        raise RuntimeError("HTTP %s %s" % (r.status_code, r.text[:200]))
    return r.json()["choices"][0]["message"]["content"]


def _san(s):
    """译文清洗：去掉 markdown 记号；反斜杠保留（原文里的 LaTeX 命令要留着）。"""
    if not s:
        return s
    s = s.replace("`", "").replace("**", "")
    s = s.replace("\\,", " ")
    s = re.sub(r"[ \t]{2,}", " ", s)
    return s.strip()


def _parse(out, n):
    """模型应回 JSON；兼容 <<<n>>> 分隔的老格式。"""
    t = out.strip()
    m = re.search(r"\{.*\}", t, re.S)
    if m:
        try:
            d = json.loads(m.group(0))
            res = []
            for i in range(n):
                v = d.get(str(i + 1))
                if v is None:
                    v = d.get(i + 1)
                res.append(v.strip() if isinstance(v, str) and v.strip() else None)
            if any(res):
                return res
        except Exception:                                              # noqa: BLE001
            pass
    parts = re.split(r"<<<\s*(\d+)\s*>>>", t)
    got = {}
    for i in range(1, len(parts) - 1, 2):
        got[int(parts[i])] = parts[i + 1].strip()
    return [got.get(i + 1) for i in range(n)]


def _payload(items):
    return json.dumps({str(i + 1): t for i, t in enumerate(items)},
                      ensure_ascii=False)


def _batch(items, retries=2):
    """items -> list[str|None]，长度与 items 相同。"""
    prompt = _payload(items)
    last = None
    for a in range(retries):
        _stats["req"] += 1
        try:
            res = _parse(_chat(prompt), len(items))
        except Exception as e:                                         # noqa: BLE001
            last = e
            time.sleep(0.8 * (a + 1))
            continue
        if sum(1 for x in res if x) >= len(items) * 0.6:
            return res
        last = "too-many-missing"
        time.sleep(0.5)
    raise RuntimeError(str(last))


def _one(item, retries=2):
    for a in range(retries):
        try:
            res = _parse(_chat(_payload([item])), 1)
            if res[0]:
                return res[0]
        except Exception:                                              # noqa: BLE001
            pass
        time.sleep(0.5 * (a + 1))
    return None


def translate_lines(lines, workers=WORKERS, batch=BATCH, progress=True):
    """lines: list[str] -> 等长译文列表（未命中的原样返回）。"""
    global _dirty
    cache = load_cache()
    todo = []
    for s in lines:
        if s in cache or not need_translate(s):
            continue
        if s not in todo:
            todo.append(s)
    _stats["hit"] += sum(1 for s in lines if s in cache)

    if todo:
        chunks = [todo[i:i + batch] for i in range(0, len(todo), batch)]
        done = 0
        with ThreadPoolExecutor(max_workers=workers) as ex:
            futs = {ex.submit(_batch, c): c for c in chunks}
            for fu in as_completed(futs):
                chunk = futs[fu]
                try:
                    res = fu.result()
                except Exception:                                      # noqa: BLE001
                    res = [None] * len(chunk)
                miss = [i for i, r in enumerate(res) if not r]
                for i in miss:                     # 批失败 → 逐条重试
                    res[i] = _one(chunk[i])
                for src, dst in zip(chunk, res):
                    if dst:
                        cache[src] = _san(dst)
                    else:
                        _stats["fail"] += 1
                done += len(chunk)
                _dirty += 1
                if progress:
                    sys.stdout.write("\r  译 %d/%d" % (done, len(todo)))
                    sys.stdout.flush()
                if _dirty >= 5:
                    save_cache()
        save_cache(force=True)
        if progress:
            print()
    return [cache.get(s, s) for s in lines]


def stats():
    c = load_cache()
    return dict(_stats, cache=len(c))


if __name__ == "__main__":
    demo = [
        "After four iterations, the Newton-Raphson method converges very close to "
        "one of the WolframAlpha solutions:",
        "To prove two sets are equal we use the basic definition of set equality:",
        "$$ \\int_0^1 \\frac{\\ln x}{1+x} dx = -\\frac{\\pi^2}{12} $$",
        "已 是 中文 的 行",
    ]
    for a, b in zip(demo, translate_lines(demo)):
        print("IN :", a)
        print("OUT:", b)
    print(stats())
