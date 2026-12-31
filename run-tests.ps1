# Chạy test rồi in đường dẫn báo cáo. Tài khoản admin chỉ dùng trong lần chạy này, không lưu lại.
#   .\run-tests.ps1                        chạy tất cả
#   .\run-tests.ps1 -Spec specs/get_room   chỉ chạy một thư mục, một file, hoặc một scenario (file:số dòng)
#   .\run-tests.ps1 -Tags smoke            chạy một nhóm theo tag
#   .\run-tests.ps1 -NoAdmin               không đăng nhập admin, bỏ qua các scenario phải xem booking bằng quyền admin
param([string]$Spec, [string]$Tags, [switch]$NoAdmin)

Set-Location $PSScriptRoot
$startTime = Get-Date

# Để chữ tiếng Việt hiện đúng trong Terminal
[Console]::OutputEncoding = [Text.Encoding]::UTF8
$env:MAVEN_OPTS = "-Dfile.encoding=UTF-8 -Dstdout.encoding=UTF-8 -Dstderr.encoding=UTF-8"

# Gauge cài bằng npm không tự có gauge.exe trong PATH
$gaugeFolder = "$env:APPDATA\npm\node_modules\@getgauge\cli\bin"
if (Test-Path "$gaugeFolder\gauge.exe") { $env:Path = "$gaugeFolder;$env:Path" }

# Chạy chưa đủ thì ghi báo cáo chỗ khác, để không ghi đè báo cáo đầy đủ
$reportFolder = if ($Spec -or $Tags -or $NoAdmin) { "target\report" } else { "reports" }

# Nhớ giá trị đã khai báo sẵn, để trả lại như cũ khi chạy xong
$oldUsername = $env:BOOKING_ADMIN_USERNAME
$oldPassword = $env:BOOKING_ADMIN_PASSWORD

try {
    $env:gauge_reports_dir = $reportFolder
    if ($NoAdmin) {
        Remove-Item Env:BOOKING_ADMIN_USERNAME, Env:BOOKING_ADMIN_PASSWORD -ErrorAction SilentlyContinue
    }
    # Đã khai báo sẵn hai biến này thì dùng luôn, không hỏi
    elseif (-not $env:BOOKING_ADMIN_USERNAME -or -not $env:BOOKING_ADMIN_PASSWORD) {
        $env:BOOKING_ADMIN_USERNAME = Read-Host "Tài khoản admin"
        $password = Read-Host "Mật khẩu (không hiện khi gõ)" -AsSecureString
        $env:BOOKING_ADMIN_PASSWORD = (New-Object System.Net.NetworkCredential("", $password)).Password
        # Thiếu tài khoản thì dừng, để không ghi đè báo cáo đầy đủ bằng báo cáo thiếu scenario
        if (-not $env:BOOKING_ADMIN_USERNAME -or -not $env:BOOKING_ADMIN_PASSWORD) {
            Write-Host "Chưa nhập đủ tài khoản. Không có tài khoản thì thêm -NoAdmin."
            exit 1
        }
    }
    $arguments = @("-q", "test-compile", "gauge:execute")
    if ($Spec) { $arguments += "-DspecsDir=$Spec" }
    if ($Tags) { $arguments += "-Dtags=$Tags" }
    & .\mvnw.cmd @arguments
    $result = $LASTEXITCODE
}
finally {
    $env:BOOKING_ADMIN_USERNAME = $oldUsername
    $env:BOOKING_ADMIN_PASSWORD = $oldPassword
    Remove-Item Env:gauge_reports_dir -ErrorAction SilentlyContinue
}

# Build lỗi thì chưa có báo cáo mới, không in đường dẫn để khỏi mở nhầm báo cáo cũ
$report = "$PSScriptRoot\$reportFolder\html-report\index.html"
if ((Test-Path $report) -and (Get-Item $report).LastWriteTime -ge $startTime) {
    Write-Host "Báo cáo: $report"
    # Không xóa được booking thì test vẫn Pass, nên báo ở đây để người chạy biết
    $notDeleted = Get-ChildItem "$PSScriptRoot\$reportFolder\html-report\specs" -Recurse -Filter *.html |
        Where-Object { $_.LastWriteTime -ge $startTime } |
        Select-String -Pattern "Không xóa được booking \d+" -AllMatches -Encoding UTF8 |
        ForEach-Object { $_.Matches.Value } | Sort-Object -Unique
    if ($notDeleted) { Write-Host "Còn $(@($notDeleted).Count) booking chưa xóa được, tìm chữ 'Không xóa được' trong báo cáo." }
}
else { Write-Host "Chưa chạy được test, xem lỗi ở trên." }
exit $result
