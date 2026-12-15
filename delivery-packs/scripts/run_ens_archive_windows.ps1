# ENS Ulm: one-click private PDF mirror, for Windows PowerShell 5.1 or 7.
# Includes dependency bootstrap, browser-based GitHub sign-in and error logging.
# Keep this script together with run_ens_archive_windows.cmd, or run with -File.
param([switch]$NoInstall)

$ErrorActionPreference = 'Stop'
$Repo = 'jackxiang0329-source/math-delivery-packs'
$Target = '外部数学资料/ENS_巴黎高师数学讲义'
$Log = Join-Path $env:TEMP ("ens-ulm-" + (Get-Date -Format 'yyyyMMdd-HHmmss') + ".log")
$Work = Join-Path $env:TEMP ("ens-ulm-work-" + [guid]::NewGuid().ToString('N').Substring(0,8))
$TranscriptStarted = $false

function Refresh-Path {
    $machine = [Environment]::GetEnvironmentVariable('Path', 'Machine')
    $user = [Environment]::GetEnvironmentVariable('Path', 'User')
    if ($machine -or $user) { $env:Path = "$machine;$user;$env:Path" }
}
function Exists([string]$Name) {
    return $null -ne (Get-Command $Name -ErrorAction SilentlyContinue)
}
function Run([string]$Program, [string[]]$Arguments, [string]$Stage) {
    Write-Host ">>> $Stage" -ForegroundColor Cyan
    # Windows PowerShell 5.1 sometimes promotes native stderr (e.g. Git progress)
    # into terminating errors when ErrorActionPreference is Stop.
    $prior = $ErrorActionPreference
    $ErrorActionPreference = 'Continue'
    try {
        & $Program @Arguments
        $code = $LASTEXITCODE
    } finally {
        $ErrorActionPreference = $prior
    }
    if ($code -ne 0) { throw "$Stage failed (exit=$code)." }
}
function Ensure-Tool([string]$Name, [string]$PackageId) {
    if (Exists $Name) { return }
    if ($NoInstall) { throw "$Name not installed (winget package: $PackageId)." }
    if (-not (Exists 'winget')) {
        throw "Missing $Name and Windows Package Manager (winget). Install $Name manually from the official website."
    }
    Write-Host "Installing $PackageId using winget..." -ForegroundColor Yellow
    Run 'winget' @('install','--id',$PackageId,'--exact','--source','winget','--accept-source-agreements','--accept-package-agreements') "Install $Name"
    Refresh-Path
    if (-not (Exists $Name)) {
        throw "Installed $Name but it is not on PATH. Open a new terminal and run again."
    }
}
function Detect-Python {
    foreach ($p in @('py','python')) {
        if (-not (Exists $p)) { continue }
        $arguments = if ($p -eq 'py') { @('-3','--version') } else { @('--version') }
        try {
            & $p @arguments | Out-Host
            if ($LASTEXITCODE -eq 0) { return $p }
        } catch {}
    }
    return $null
}
function Invoke-Python([string]$Python, [string[]]$Arguments, [string]$Stage) {
    if ($Python -eq 'py') { Run $Python (@('-3') + $Arguments) $Stage }
    else { Run $Python $Arguments $Stage }
}

try {
    try {
        Start-Transcript -Path $Log -ErrorAction Stop | Out-Null
        $TranscriptStarted = $true
    } catch { Write-Host "Cannot open transcript, continuing: $_" -ForegroundColor Yellow }

    [Console]::OutputEncoding = [System.Text.UTF8Encoding]::new($false)
    $env:PYTHONIOENCODING = 'utf-8'
    Write-Host "ENS archive / log: $Log"
    Ensure-Tool 'git' 'Git.Git'
    Ensure-Tool 'gh' 'GitHub.cli'
    $Python = Detect-Python
    if ($null -eq $Python) {
        Ensure-Tool 'py' 'Python.Python.3.13'
        $Python = Detect-Python
        if ($null -eq $Python) { throw 'Python 3 could not be started.' }
    }

    # gh auth status may write to stderr when not logged in. Avoid ErrorAction Stop
    # converting stderr to a terminating Windows PowerShell error.
    $previousPreference = $ErrorActionPreference
    $ErrorActionPreference = 'Continue'
    try {
        & gh auth status --hostname github.com 2>$null
        $authenticated = ($LASTEXITCODE -eq 0)
    } catch { $authenticated = $false }
    finally { $ErrorActionPreference = $previousPreference }

    if (-not $authenticated) {
        Write-Host 'Sign in to GitHub using your browser.' -ForegroundColor Yellow
        Run 'gh' @('auth','login','--hostname','github.com','--git-protocol','https','--web') 'GitHub browser sign-in'
    }
    Run 'gh' @('auth','setup-git') 'Configure GitHub authentication'
    Run 'git' @('clone','--depth','1','--filter=blob:none','--sparse',"https://github.com/$Repo.git",$Work) 'Clone private repository (sparse)'
    Push-Location $Work
    try {
        Run 'git' @('sparse-checkout','set','scripts',$Target) 'Select archive folders'
        Run 'git' @('config','core.quotepath','false') 'Set Unicode filename support'
        Invoke-Python $Python @('-m','pip','install','--user','requests','beautifulsoup4') 'Install Python packages'
        Invoke-Python $Python @('scripts/ens_ulm_pdfs.py','--ipv4','--max-pages','12','--max-file-mb','90','--max-total-mb','1024') 'Fetch and verify ENS PDFs (IPv4)'

        Run 'git' @('add','--',$Target) 'Stage ENS archive'
        & git diff --cached --quiet
        $code = $LASTEXITCODE
        if ($code -eq 0) {
            Write-Host 'Everything is up to date; no new files.' -ForegroundColor Green
        } elseif ($code -eq 1) {
            Run 'git' @('-c','user.name=ENS Private Archiver','-c','user.email=41898282+github-actions[bot]@users.noreply.github.com','commit','-m','data: update ENS course PDF archive') 'Commit PDFs'
            Run 'git' @('push','origin','HEAD:main') 'Push PDFs to private GitHub repo'
        } else {
            throw "git diff failed (exit=$code)."
        }
        Write-Host "SUCCESS! Repository: https://github.com/$Repo" -ForegroundColor Green
        Write-Host "Local work folder: $Work"
    } finally {
        Pop-Location
    }
    exit 0
} catch {
    Write-Host ""
    Write-Host ("ERROR: " + $_.Exception.Message) -ForegroundColor Red
    Write-Host "Log file: $Log" -ForegroundColor Yellow
    Write-Host "If there is a downloaded copy, it remains here: $Work"
    Write-Host 'If ENS timed out: your GitHub access can be fine while the ENS server/network is unreachable.' -ForegroundColor Yellow
    Write-Host 'Check DNS and forced IPv4 with diagnose_ens_windows.cmd. No upload occurs without PDFs.' -ForegroundColor Yellow
    Write-Host 'Official site: https://www.math.ens.psl.eu/lenseignement/polycopies-de-cours/'
    exit 1
} finally {
    if ($TranscriptStarted) {
        try { Stop-Transcript | Out-Null } catch {}
    }
}
