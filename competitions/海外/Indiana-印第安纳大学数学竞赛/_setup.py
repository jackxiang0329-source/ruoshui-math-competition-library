# -*- coding: utf-8 -*-
import shutil, os, sys, glob
sys.stdout.reconfigure(encoding='utf-8')
proj = r"c:\Users\zyx12\Desktop\办公汇总\CodeBuddy\编译文件\印第安纳大学数学竞赛"
tpl = r"c:\Users\zyx12\Desktop\办公汇总\CodeBuddy\编译文件\编译完毕\竞赛试题\多伦多大学数学竞赛试题"

# 1. 复制模板
shutil.copy(os.path.join(tpl, "elegantbook.cls"), proj)
shutil.copy(os.path.join(tpl, "logo-blue.png"), proj)
print("cls & logo copied")

# 2. 封面: cover_p0.png -> cover.jpg
src = os.path.join(proj, "cover_p0.png")
dst = os.path.join(proj, "cover.jpg")
if os.path.exists(src):
    shutil.copy(src, dst)
    print("cover.jpg created")
else:
    print("cover_p0.png missing!")

# 3. 清理临时
for f in ["cover_p3.png"]:
    p = os.path.join(proj, f)
    if os.path.exists(p):
        os.remove(p)
        print("removed", f)

# 4. 检查 res_papers 目录
res = os.path.join(proj, "res_papers")
if os.path.isdir(res):
    print("res_papers exists, contents:", os.listdir(res))
else:
    print("no res_papers")

print("proj files:", sorted(os.listdir(proj)))
