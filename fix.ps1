$path = "lib\main.dart"
$bytes = [System.IO.File]::ReadAllBytes($path)
$badText = [System.Text.Encoding]::UTF8.GetString($bytes)
$rawBytes = [System.Text.Encoding]::GetEncoding(1252).GetBytes($badText)
[System.IO.File]::WriteAllBytes($path, $rawBytes)
Write-Output "Restored UTF-8 Bytes"
