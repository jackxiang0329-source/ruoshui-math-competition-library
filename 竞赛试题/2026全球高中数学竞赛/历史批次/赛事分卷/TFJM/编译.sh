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
# 独立临时构建目录，避免覆盖 Git 中的历史源码和跨轮次生成文件。
work="$(mktemp -d)"
trap 'rm -rf -- "$work"' EXIT
mkdir -p "$work/sources"
parts=(Preamble Q1 Q2 Q3 Q4 Q5 Q6 Q7 Appendix)
for i in "${!parts[@]}"; do
  cp -- "$root/${src[$i]}" "$work/sources/${parts[$i]}.tex"
done
cp -- "$root/$master" "$work/master.tex"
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
