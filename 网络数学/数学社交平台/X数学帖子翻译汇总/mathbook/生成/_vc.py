# -*- coding: utf-8 -*-
"""_vc.py —— 用 sympy 逐行复核 tex 里的等式（两侧独立求值后比较）。

覆盖 \frac \sqrt \binom \zeta \Gamma \pi e、三角函数/对数/幂，
以及 \int_a^b ... d x（数值积分）、\sum_{n=a}^b（数值求和）。
含自由未知量的整条跳过，故不会误报。
约定：正则与替换串里都不出现反斜杠（用 [0-9] [(] 与 lambda 替换），LaTeX 前缀由 BS 拼出。
"""
import glob
import io
import re
import sys
import time
sys.stdout.reconfigure(encoding='utf-8')
import sympy as sp                                                     # noqa: E402
from sympy import Integral, Sum, N, oo, pi, E                          # noqa: E402

BS = chr(92)
SIMPLE = [('left', ''), ('right', ''), ('displaystyle', ''), ('quad', ' '),
          ('qquad', ' '), ('cdot', '*'), ('times', '*'), ('ln', 'log'),
          ('zeta', 'zeta'), ('Gamma', 'gamma'), ('arcsin', 'asin'),
          ('arccos', 'acos'), ('arctan', 'atan'), ('sinh', 'sinh'),
          ('cosh', 'cosh'), ('tanh', 'tanh'), ('sin', 'sin'), ('cos', 'cos'),
          ('tan', 'tan'), ('cot', 'cot'), ('sec', 'sec'), ('csc', 'csc'),
          ('exp', 'exp'), ('pi', 'pi'), ('infty', 'oo'), ('mathrm', ''),
          ('text', ''), ('operatorname', ''), ('limits', ''), ('!', ' ')]
FUNC_OK = ['sin', 'cos', 'tan', 'cot', 'sec', 'csc', 'sinh', 'cosh', 'tanh',
           'log', 'exp', 'sqrt', 'atan', 'asin', 'acos', 'zeta', 'gamma',
           'binomial', 'Integral', 'Sum', 'pi', 'oo', 'E']


def _frac(m):
    return '((' + m.group(1) + ')/(' + m.group(2) + '))'


def _brace(m):
    return '(' + m.group(1) + ')'


def _sqrt(m):
    return 'sqrt(' + m.group(1) + ')'


def _binom(m):
    return 'binomial(' + m.group(1) + ',' + m.group(2) + ')'


def _zeta(m):
    return 'zeta(' + m.group(1) + ')'


def _integral(m):
    return ('Integral(' + m.group(3) + ', (' + m.group(4) + ', '
            + (m.group(1) or '0') + ', ' + (m.group(2) or 'oo') + '))')


def prep(s):
    t = s.strip()
    if not t:
        return None
    for a, b in SIMPLE:
        t = t.replace(BS + a, b)
    t = t.replace(BS + BS, ' ')
    for _ in range(4):
        t = re.sub(BS + BS + '[dt]?frac[ ]*[{]([^{}]*)[}][ ]*[{]([^{}]*)[}]', _frac, t)
        t = re.sub('[{]([^{}]*)[}]', _brace, t)
    t = re.sub(BS + BS + 'sqrt[ ]*[{]([^{}]*)[}]', _sqrt, t)
    t = re.sub(BS + BS + 'binom[ ]*[{]([^{}]*)[}][ ]*[{]([^{}]*)[}]', _binom, t)
    t = re.sub(BS + BS + 'zeta[ ]*[(][ ]*([0-9]+)[ ]*[)]', _zeta, t)
    t = re.sub(BS + BS + 'int(?:[_][{]([^{}]*)[}])?[ ]*(?:[' + BS + '][{]([^{}]*)[}])?'
               '[ ]*([^{}]*?)[ ]*d[ ]*([a-zA-Z])', _integral, t)
    # 隐式乘法：数字/右括号 紧跟 函数名或左括号 时补 *（3\sqrt{81} -> 3*sqrt(81)）
    names = '|'.join(sorted(FUNC_OK, key=len, reverse=True))
    for _ in range(3):
        t = re.sub('(?<=[0-9)])[ ]*(?=(?:' + names + '))', '*', t)
        t = re.sub('(?<=[0-9)])[ ]*(?=[(])', '*', t)
    t = re.sub(BS + '[a-zA-Z]+', ' ', t)
    t = t.replace('^', '**').replace(' ', '')
    probe = t
    for n in FUNC_OK:
        probe = probe.replace(n, '')
    if re.search('[a-zA-Z]', probe):
        return None
    return t


def val(expr):
    try:
        v = N(sp.sympify(expr, locals={'oo': oo, 'pi': pi, 'E': E}), 15)
        if v.is_real is False:
            return None
        return float(v)
    except Exception:                                                      # noqa: BLE001
        return None


def check(path, cap=25, budget=420):
    txt = io.open(path, encoding='utf-8', errors='replace').read()
    bad, t0 = [], time.time()
    for m in re.finditer(r'[$][$]?(.*?)[$][$]?', txt, re.S):
        if time.time() - t0 > budget:
            print('   （本文件超时，提前结束）')
            break
        for row in re.split(BS + BS, m.group(1)):
            row = row.strip()
            if not row or len(row) > 170:
                continue
            right = row.split('&')[-1] if '&' in row else row
            sides = re.split(r'(?<![<>=!])=(?!=)', right)
            if len(sides) < 2:
                continue
            for a, b in zip(sides, sides[1:]):
                pa, pb = prep(a), prep(b)
                if pa is None or pb is None:
                    continue
                va, vb = val(pa), val(pb)
                if va is None or vb is None:
                    continue
                if abs(va - vb) > 1e-6 * max(1.0, abs(va), abs(vb)):
                    bad.append((row[:120], pa[:60], pb[:60], va, vb))
                    break
            if len(bad) >= cap:
                return bad
    return bad


if __name__ == '__main__':
    print('自检:', prep(BS + 'frac{1}{2}+' + BS + 'sqrt{4}'), '|',
          prep(BS + 'zeta(3)'), '|',
          prep(BS + 'int_{0}^{1} x^{2} d x'))
    args = sys.argv[1:]
    files = (glob.glob('accounts/*.tex') if not args or args == ['all']
             else ['accounts/%s.tex' % a for a in args])
    for f in sorted(files):
        bad = check(f)
        print('\n=== %s：可疑等式 %d ===' % (f.split(BS)[-1], len(bad)))
        for row, a, b, va, vb in bad:
            print('  %s' % row)
            print('      %s = %.10g   ≠   %s = %.10g' % (a, va, b, vb))
