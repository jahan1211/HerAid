$path = "lib\main.dart"
$bytes = [System.IO.File]::ReadAllBytes($path)
$text = [System.Text.Encoding]::GetEncoding(1252).GetString($bytes)
[System.IO.File]::WriteAllText($path, $text, [System.Text.Encoding]::UTF8)
