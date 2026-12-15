# ENS Ulm: non-destructive Windows diagnostic, no installs, no GitHub upload.
# This script does not read or print credentials or private tokens.
$ErrorActionPreference = 'Continue'
$log = Join-Path $env:TEMP ("ENS_Diagnostic_" + (Get-Date -Format "yyyyMMdd_HHmmss") + ".txt")
$report = New-Object System.Collections.Generic.List[string]
function Line([string]$Message) {
    $report.Add($Message)
    Write-Host $Message
}
function CommandCheck([string]$name,[string[]]$arguments) {
    $command = Get-Command $name -ErrorAction SilentlyContinue
    if (-not $command) { Line ("MISSING " + $name); return }
    Line ("FOUND " + $name + " at " + $command.Source)
    try {
        # Read ALL stdout before truncating presentation. Piping into
        # Select-Object -First used to close stdout prematurely; gh exited -1.
        $value = @(& $name @arguments 2>&1)
        $exitCode = $LASTEXITCODE
        foreach ($v in ($value | Select-Object -First 2)) { Line ("  " + [string]$v) }
        Line ("  Exit code: " + $exitCode)
    } catch {
        Line ("  Error: " + $_.Exception.Message)
    }
}
function SiteCheck([string]$name,[string]$url) {
    Line ("CHECK " + $name + " " + $url)
    try {
        [Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
        $response = Invoke-WebRequest -Uri $url -UseBasicParsing -TimeoutSec 15 -MaximumRedirection 4 -ErrorAction Stop
        Line ("  HTTP " + [int]$response.StatusCode + "; URL " + $response.BaseResponse.ResponseUri.AbsoluteUri)
        Line ("  Bytes " + $response.RawContentLength)
    } catch {
        Line ("  FAILED: " + $_.Exception.GetType().FullName + ": " + $_.Exception.Message)
    }
}

Line "=== ENS Windows preflight diagnostic ==="
Line ("Date: " + (Get-Date -Format s))
Line ("Windows: " + [Environment]::OSVersion.VersionString)
Line ("PowerShell: " + $PSVersionTable.PSVersion.ToString())
Line ("Architecture: " + [Environment]::Is64BitOperatingSystem)
Line ("Work directory: " + (Get-Location).Path)
Line ("Log file: " + $log)
Line "--- Tools ---"
CommandCheck "git.exe" @("--version")
CommandCheck "gh.exe" @("--version")
CommandCheck "py.exe" @("-3", "--version")
CommandCheck "python.exe" @("--version")
CommandCheck "winget.exe" @("--version")
Line "--- Connectivity ---"
SiteCheck "GitHub" "https://github.com"
Line "DNS math.ens.psl.eu:"
try {
    $addresses = [Net.Dns]::GetHostAddresses("www.math.ens.psl.eu")
    foreach ($address in $addresses) {
        Line ("  " + $address.ToString() + " (" + $address.AddressFamily + ")")
    }
} catch { Line ("  DNS FAILED: " + $_.Exception.Message) }
if (Get-Command curl.exe -ErrorAction SilentlyContinue) {
    Line "CHECK ENS HTTPS over IPv4 (curl; max 12 sec)"
    # Do not send auth headers; just ask for HTTP headers. Retain curl output
    # and code for distinguishable timeouts, TLS errors and HTTP 200/30x.
    try {
        $probe = @(& curl.exe --ipv4 --head --location --silent --show-error --max-time 12 --output NUL --write-out "HTTP=%{http_code} remote_ip=%{remote_ip}" "https://www.math.ens.psl.eu/lenseignement/polycopies-de-cours/" 2>&1)
        $curlCode = $LASTEXITCODE
        foreach ($line in $probe) { Line ("  " + [string]$line) }
        Line ("  curl exit: " + $curlCode)
    } catch { Line ("  curl FAILED: " + $_.Exception.Message) }
}
SiteCheck "ENS mathematics" "https://www.math.ens.psl.eu/"
SiteCheck "ENS lecture listing" "https://www.math.ens.psl.eu/lenseignement/polycopies-de-cours/"
Line "--- Summary ---"
Line "A failed GitHub workflow does not prove that ENS is offline."
Line "Send the missing/FAILED/error lines to support; redact private paths if desired."
try {
    $report | Out-File -FilePath $log -Encoding UTF8 -ErrorAction Stop
    Line ("Saved diagnostic report: " + $log)
    Start-Process -FilePath notepad.exe -ArgumentList @($log) -ErrorAction SilentlyContinue | Out-Null
} catch {
    Line ("Cannot save report: " + $_.Exception.Message)
}
