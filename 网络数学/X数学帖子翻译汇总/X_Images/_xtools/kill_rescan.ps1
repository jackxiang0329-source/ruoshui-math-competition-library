Get-CimInstance Win32_Process -Filter "Name='python.exe'" |
    Where-Object { $_.CommandLine -like '*rescan_pending*' } |
    ForEach-Object { Stop-Process -Id $_.ProcessId -Force;
                     Write-Output ("killed " + $_.ProcessId) }
Write-Output "kill pass done"
