$ErrorActionPreference = "Stop"
Push-Location $PSScriptRoot
try {
    if (-not (Get-Command xelatex -ErrorAction SilentlyContinue)) {
        throw "未找到 xelatex，请安装 TeX Live 或 MiKTeX。"
    }
    New-Item -ItemType Directory -Force -Path "build" | Out-Null
    for ($pass = 1; $pass -le 3; $pass++) {
        Write-Host "XeLaTeX 编译 $pass/3 ..."
        & xelatex "-no-shell-escape" "-interaction=nonstopmode" "-halt-on-error" "-file-line-error" "-output-directory=build" "main.tex"
        if ($LASTEXITCODE -ne 0) {
            throw "第 $pass 轮编译失败，请检查 build/main.log。"
        }
    }
    Write-Host "编译完成：build/main.pdf（仍需人工复核公式和版面）。"
}
finally {
    Pop-Location
}
