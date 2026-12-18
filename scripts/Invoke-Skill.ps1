<#
.SYNOPSIS
PowerShell runner for standalone skill repository reb-commercial-building-pm-sop.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal', 'Playbook')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/reb-commercial-building-pm-sop'
)

$ErrorActionPreference = 'Stop'
$SkillId = '330'
$SkillSlug = 'reb-commercial-building-pm-sop'
$RepoUrl = 'https://github.com/vbc-official/reb-commercial-building-pm-sop.git'

$RequiredInputs = @(
    @{ Field = 'Thông số kỹ thuật tòa nhà'; Detail = 'Tổng diện tích sàn (GFA), diện tích cho thuê (NLA), số tầng hầm/nổi, số lượng thang máy, hệ thống chiller, PCCC và trạm biến áp.' },
    @{ Field = 'Mô hình sở hữu và khách thuê'; Detail = 'Chung cư thương mại, tòa nhà văn phòng đơn chủ hay phức hợp; tỷ lệ lấp đầy hiện tại và danh sách khách thuê trọng yếu.' },
    @{ Field = 'Cơ cấu nhân sự và nhà thầu dịch vụ'; Detail = 'Đội ngũ Ban quản lý (PM, kỹ thuật, lễ tân) và các gói thầu thuê ngoài (bảo vệ, vệ sinh, diệt côn trùng, bảo trì thang máy).' },
    @{ Field = 'Ngân sách vận hành và mức phí quản lý'; Detail = 'Đơn giá phí dịch vụ/m2/tháng, dự toán chi phí điện nước khu vực chung, bảo trì định kỳ và quỹ bảo trì (nếu là chung cư).' }
)
$Checklist = @(
    'Bộ Sổ tay quy trình vận hành tòa nhà (Building Operations SOP Manual).',
    'Kế hoạch bảo trì phòng ngừa năm (Annual PPM Schedule) cho hệ thống MEP & PCCC.',
    'Mẫu Hợp đồng dịch vụ thuê ngoài kèm bảng SLA và KPI nghiệm thu hàng tháng.',
    'Bảng dự toán ngân sách vận hành năm (Annual OPEX Budget) và mẫu báo cáo thu chi.'
)

$WorkflowSteps = @(
    @{ Step = 'Tiếp nhận bàn giao hồ sơ hoàn công và kiểm định hệ thống kỹ thuật'; Actions = @('Rà soát toàn bộ hồ sơ hoàn công hệ thống MEP, PCCC, thang máy, quy trình vận hành O&M từ chủ đầu tư/nhà thầu.', 'Lập danh mục tài sản kỹ thuật (Asset Register) và kiểm tra hiệu lực tem kiểm định an toàn của các thiết bị có yêu cầu nghiêm ngặt.') },
    @{ Step = 'Thiết lập lịch bảo trì phòng ngừa (PPM) và nhật ký vận hành ca'; Actions = @('Xây dựng lịch kiểm tra hàng ngày/tuần/tháng/quý cho hệ thống HVAC, bơm nước, máy phát điện, tủ điện trung thế và hệ thống báo cháy tự động.', 'Áp dụng phiếu kiểm tra (Checklist) theo ca trực kỹ thuật và quy trình xử lý sự cố khẩn cấp (mất điện, ngập hầm, kẹt thang máy, báo cháy giả).') },
    @{ Step = 'Chuẩn hóa quy trình an ninh, vệ sinh, kiểm soát ra vào và PCCC'; Actions = @('Ban hành Nội quy tòa nhà, quy trình đăng ký khách ra vào, vận chuyển hàng hóa, thi công nội thất (Fit-out) và cấp thẻ từ.', 'Tổ chức diễn tập PCCC và cứu nạn cứu hộ định kỳ theo quy định, kiểm tra lối thoát nạn và áp suất buồng thang.') },
    @{ Step = 'Quản lý thu chi phí dịch vụ và minh bạch ngân sách (OPEX)'; Actions = @('Phát hành thông báo phí quản lý, điện điều hòa ngoài giờ, phí gửi xe hàng tháng đúng kỳ và theo dõi công nợ khách thuê.', 'Báo cáo quyết toán thu chi quỹ vận hành hàng tháng/quý; với chung cư, tách bạch hoàn toàn tài khoản Quỹ vận hành và Quỹ bảo trì 2%.') },
    @{ Step = 'Đo lường chất lượng dịch vụ (SLA) và khảo sát hài lòng khách thuê'; Actions = @('Đặt chỉ số SLA cho thời gian phản hồi yêu cầu sửa chữa (ví dụ <= 15 phút với sự cố khẩn, <= 24h với sửa chữa thông thường).', 'Đánh giá KPI nhà thầu vệ sinh, bảo vệ hàng tháng và thực hiện khảo sát CSAT khách thuê định kỳ 6 tháng/lần.') }
)
$Rules = @(
    'Tỷ lệ hiệu quả diện tích cho thuê (Efficiency Ratio) = NLA / GFA (tòa nhà văn phòng chuẩn thường đạt 75%-82%).',
    'Công thức phân bổ chi phí chung (CAM): Chi phí mỗi khách thuê = (Diện tích thuê của khách / Tổng NLA) x Tổng chi phí vận hành khu vực chung.',
    'Quỹ bảo trì chung cư (2% giá trị căn hộ/phần diện tích giữ lại) chỉ được chi cho bảo trì phần sở hữu chung theo kế hoạch được Hội nghị nhà chung cư thông qua.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Quy trình quản lý vận hành tòa nhà văn phòng và chung cư thương mại'
            Category = 'Bất động sản, Xây dựng & Đấu thầu'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Playbook' {
        Write-Output "Playbook for $SkillSlug ($SkillId)"
        for ($i = 0; $i -lt $WorkflowSteps.Count; $i++) {
            Write-Output ("{0}. {1}" -f ($i + 1), $WorkflowSteps[$i].Step)
            foreach ($act in $WorkflowSteps[$i].Actions) { Write-Output "   - $act" }
        }
        Write-Output "Rules:"
        foreach ($r in $Rules) { Write-Output "  * $r" }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
