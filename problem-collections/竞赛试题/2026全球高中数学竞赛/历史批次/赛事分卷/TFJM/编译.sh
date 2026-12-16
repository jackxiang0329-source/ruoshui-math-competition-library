#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
root="$PWD"
round="${1:-119}"
if [[ $# -gt 1 ]]; then echo "用法：bash 编译.sh [109|112|119]" >&2; exit 2; fi
case "$round" in
  109)
    master="第109轮_TFJM2026_V2_full_working.tex"
    declare -a src=(
      "第109轮_Preamble.tex"
      "第109轮_Q1.tex"
      "第109轮_Q2.tex"
      "第97轮_TFJM2026_V2_Q3_review.tex"
      "第109轮_Q4.tex"
      "第109轮_Q5.tex"
      "第109轮_Q6.tex"
      "第97轮_TFJM2026_V2_Q7_Q8_review.tex"
      "第109轮_Appendix.tex"
    )
    ;;
  112)
    master="第112轮_TFJM2026_V2_full_working.tex"
    declare -a src=(
      "第109轮_Preamble.tex"
      "第109轮_Q1.tex"
      "第109轮_Q2.tex"
      "第112轮_Q3.tex"
      "第109轮_Q4.tex"
      "第112轮_Q5.tex"
      "第112轮_Q6.tex"
      "第97轮_TFJM2026_V2_Q7_Q8_review.tex"
      "第109轮_Appendix.tex"
    )
    ;;
  119)
    master="第119轮_TFJM2026_V2_full_working_corrected.tex"
    declare -a src=(
      "第109轮_Preamble.tex"
      "第109轮_Q1.tex"
      "第109轮_Q2.tex"
      "第119轮_Q3.tex"
      "第109轮_Q4.tex"
      "第112轮_Q5.tex"
      "第112轮_Q6.tex"
      "第97轮_TFJM2026_V2_Q7_Q8_review.tex"
      "第109轮_Appendix.tex"
    )
    ;;
  *) echo "用法：bash 编译.sh [109|112|119]" >&2; exit 2;;
esac
# 历史重复源码固定为原始 Git blob；绝不随当前工作稿变化。
copy_source() {
  local name="$1" dest="$2" blob=""
  case "$name" in
    "第109轮_Appendix.tex") blob="39beb7f597968b3e78d407601f5ae45d1c43ae9f" ;;
    "第109轮_Preamble.tex") blob="42469ea678fcdbb41cd791333a29b41a5a416238" ;;
    "第109轮_Q1.tex") blob="0763ad8c4b8036b1f8736482552168e0f5e4a7e9" ;;
    "第112轮_Q6.tex") blob="b472dbbd8b36a3d098dc8c9633616ca6c492786d" ;;
    "第119轮_TFJM2026_V2_full_working_corrected.tex") blob="6c707facdee51fd0f55fd89113bb4e78578ff497" ;;
    "第97轮_TFJM2026_V2_Q7_Q8_review.tex") blob="de593385c7d3242ae56cfa5051d03201ba9a222c" ;;
  esac
  if [[ -n "$blob" ]]; then
    if ! git cat-file blob "$blob" > "$dest"; then
      rm -f -- "$dest"
      echo "缺少历史 Git 对象 $blob ($name)；请使用完整 Git 克隆（浅克隆需 git fetch --unshallow）。" >&2
      return 1
    fi
    [[ "$(git hash-object "$dest")" == "$blob" ]] || { echo "历史源码 SHA 不符：$name" >&2; return 1; }
  else
    cp -- "$root/$name" "$dest"
  fi
}

# 独立临时构建目录，避免覆盖 Git 中的历史源码和跨轮次生成文件。
work="$(mktemp -d)"
trap 'rm -rf -- "$work"' EXIT
mkdir -p "$work/sources"
parts=(Preamble Q1 Q2 Q3 Q4 Q5 Q6 Q7 Appendix)
for i in "${!parts[@]}"; do
  copy_source "${src[$i]}" "$work/sources/${parts[$i]}.tex"
done
copy_source "$master" "$work/master.tex"
for stem in "${parts[@]}"; do
  for pass in 1 2; do
    (cd "$work/sources" && xelatex -interaction=nonstopmode -halt-on-error -file-line-error "$stem.tex" > "$stem-pass$pass.log" 2>&1) || { cat "$work/sources/$stem-pass$pass.log" >&2; exit 1; }
  done
done
for pass in 1 2; do
  (cd "$work" && xelatex -interaction=nonstopmode -halt-on-error -file-line-error master.tex > "master-pass$pass.log" 2>&1) || { cat "$work/master-pass$pass.log" >&2; exit 1; }
done
# 保留按轮次命名的二次编译日志和 PDF；只在成功后复制生成物。
for stem in "${parts[@]}"; do
  for pass in 1 2; do cp -- "$work/sources/$stem-pass$pass.log" "$root/第${round}轮_${stem}-pass$pass.log"; done
done
for pass in 1 2; do cp -- "$work/master-pass$pass.log" "$root/第${round}轮_master-pass$pass.log"; done
cp -- "$work/master.pdf" "$root/${master%.tex}.pdf"
if grep -Eiq 'Overfull \\hbox|Missing character|LaTeX Error' "$work/master-pass2.log" "$work/sources/"*-pass2.log; then
  echo "警告：发现版式或字符警告，请查阅相应日志。" >&2
fi
echo "编译完成：${master%.tex}.pdf；仍需逐页视觉检查。"
