# ENS Ulm course PDFs: authenticated private-repo archive for Windows.
# Requires Git, GitHub CLI, and Python 3. Never embeds tokens in this file.
$ErrorActionPreference = 'Stop'
$Repo = 'jackxiang0329-source/math-delivery-packs'
$Dest = '外部数学资料/ENS_巴黎高师数学讲义'
$Work = Join-Path $env:TEMP ("ens-archive-" + $PID)

function Assert-Command($name) {
    if (-not (Get-Command $name -ErrorAction SilentlyContinue)) {
        throw "未找到 $name。请先安装后重新运行。"
    }
}
Assert-Command git
Assert-Command gh
if (-not (Get-Command py -ErrorAction SilentlyContinue) -and
    -not (Get-Command python -ErrorAction SilentlyContinue)) {
    throw '请先安装 Python 3。'
}

& gh auth status 2>$null
if ($LASTEXITCODE -ne 0) {
    Write-Host '请通过浏览器完成 GitHub 登录...' -ForegroundColor Yellow
    & gh auth login --hostname github.com --git-protocol https --web
    if ($LASTEXITCODE -ne 0) { throw 'GitHub 登录失败。' }
}
& gh auth setup-git
if ($LASTEXITCODE -ne 0) { throw '未能配置 GitHub Git 凭据。' }

Write-Host '正在拉取仓库的最小工作副本...' -ForegroundColor Cyan
& git clone --depth 1 --filter=blob:none --sparse "https://github.com/$Repo.git" $Work
if ($LASTEXITCODE -ne 0) { throw '仓库克隆失败。' }
Push-Location $Work
try {
    & git sparse-checkout set scripts $Dest
    if ($LASTEXITCODE -ne 0) { throw '无法准备稀疏检出。' }

    if (Get-Command py -ErrorAction SilentlyContinue) {
        & py -3 -m pip install --user requests beautifulsoup4
        if ($LASTEXITCODE -ne 0) { throw 'Python 依赖安装失败。' }
        & py -3 scripts/ens_ulm_pdfs.py --max-pages 12 --max-file-mb 90 --max-total-mb 1024
    } else {
        & python -m pip install --user requests beautifulsoup4
        if ($LASTEXITCODE -ne 0) { throw 'Python 依赖安装失败。' }
        & python scripts/ens_ulm_pdfs.py --max-pages 12 --max-file-mb 90 --max-total-mb 1024
    }
    if ($LASTEXITCODE -ne 0) { throw '爬取未成功。请检查网络连接、robots.txt 与 ENS 页面结构。' }

    & git add -- $Dest
    if ($LASTEXITCODE -ne 0) { throw 'git add 失败。' }
    & git diff --cached --quiet
    if ($LASTEXITCODE -eq 0) {
        Write-Host 'PDF 和索引已是最新，无须推送。' -ForegroundColor Green
    } else {
        & git -c user.name='ENS Private Archiver' -c user.email='41898282+github-actions[bot]@users.noreply.github.com' commit -m 'data: archive ENS Ulm mathematics course PDFs'
        if ($LASTEXITCODE -ne 0) { throw 'Git 提交失败。' }
        & git push origin HEAD:main
        if ($LASTEXITCODE -ne 0) { throw 'GitHub 推送失败。' }
        Write-Host '已推送到私有 GitHub 仓库。' -ForegroundColor Green
    }
    Write-Host "归档地址：https://github.com/$Repo/tree/main/$Dest"
} finally {
    Pop-Location
    Write-Host "本地工作目录（可手动删除）：$Work"
}
