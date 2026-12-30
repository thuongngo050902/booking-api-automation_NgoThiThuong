# Chạy test rồi in đường dẫn báo cáo. Tài khoản admin chỉ dùng trong lần chạy này, không lưu lại.
#   .\run-tests.ps1                 chạy tất cả
#   .\run-tests.ps1 -Tags TS018     chạy theo tag
#   .\run-tests.ps1 -NoAdmin        không đăng nhập admin, bỏ qua TS054, TS068, TS069
param([string]$Tags, [switch]$NoAdmin)

Set-Location $PSScriptRoot

# Để chữ tiếng Việt hiện đúng trong Terminal
[Console]::OutputEncoding = [Text.Encoding]::UTF8
$env:MAVEN_OPTS = "-Dfile.encoding=UTF-8 -Dstdout.encoding=UTF-8 -Dstderr.encoding=UTF-8"

# Gauge cài bằng npm không tự có gauge.exe trong PATH
$gaugeFolder = "$env:APPDATA\npm\node_modules\@getgauge\cli\bin"
if (Test-Path "$gaugeFolder\gauge.exe") { $env:Path = "$gaugeFolder;$env:Path" }

# Chạy chưa đủ thì ghi báo cáo chỗ khác, để không ghi đè báo cáo đầy đủ
$reportFolder = if ($Tags -or $NoAdmin) { "target\report" } else { "reports" }

try {
    $env:gauge_reports_dir = $reportFolder
    if ($NoAdmin) {
        Remove-Item Env:BOOKING_ADMIN_USERNAME, Env:BOOKING_ADMIN_PASSWORD -ErrorAction SilentlyContinue
    }
    else {
        $env:BOOKING_ADMIN_USERNAME = Read-Host "Tài khoản admin"
        $password = Read-Host "Mật khẩu (không hiện khi gõ)" -AsSecureString
        $env:BOOKING_ADMIN_PASSWORD = (New-Object System.Net.NetworkCredential("", $password)).Password
    }
    $arguments = @("-q", "test-compile", "gauge:execute")
    if ($Tags) { $arguments += "-Dtags=$Tags" }
    & .\mvnw.cmd @arguments
    $result = $LASTEXITCODE
}
finally {
    Remove-Item Env:BOOKING_ADMIN_USERNAME, Env:BOOKING_ADMIN_PASSWORD, Env:gauge_reports_dir -ErrorAction SilentlyContinue
}

Write-Host "Báo cáo: $PSScriptRoot\$reportFolder\html-report\index.html"
exit $result
