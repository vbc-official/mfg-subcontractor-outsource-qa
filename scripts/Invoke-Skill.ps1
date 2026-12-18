<#
.SYNOPSIS
PowerShell runner for standalone skill repository mfg-subcontractor-outsource-qa.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/mfg-subcontractor-outsource-qa'
)

$ErrorActionPreference = 'Stop'
$SkillId = '291'
$SkillSlug = 'mfg-subcontractor-outsource-qa'
$RepoUrl = 'https://github.com/vbc-official/mfg-subcontractor-outsource-qa.git'

$RequiredInputs = @(
    @{ Field = 'Danh mục công đoạn thuê ngoài'; Detail = 'Tên công đoạn gia công, mức độ ảnh hưởng đến chất lượng/an toàn sản phẩm cuối cùng và sản lượng giao dịch.' },
    @{ Field = 'Tiêu chuẩn kỹ thuật và mẫu chuẩn'; Detail = 'Bản vẽ, dung sai, độ dày lớp mạ/sơn, mẫu màu (Golden Sample) và phương pháp kiểm tra nghiệm thu.' },
    @{ Field = 'Hồ sơ pháp lý và năng lực nhà thầu'; Detail = 'Giấy phép kinh doanh, chứng nhận ISO/môi trường (nếu là ngành gây ô nhiễm như xi mạ, nhuộm), năng lực máy móc.' },
    @{ Field = 'Lịch sử chất lượng và giao hàng'; Detail = 'Dữ liệu tỷ lệ lỗi (PPM/Defect Rate) và tỷ lệ giao hàng đúng hạn (OTD) của nhà thầu trong các kỳ trước.' }
)
$Checklist = @(
    'Checklist đánh giá năng lực nhà thầu phụ tại hiện trường (Subcontractor Audit Checklist).',
    'Mẫu Thỏa thuận chất lượng (Quality Agreement) kèm điều khoản PCN và trách nhiệm bồi thường.',
    'Biểu mẫu Yêu cầu khắc phục nhà cung cấp (SCAR) và Theo dõi giao nhận phôi - phế phẩm gia công.',
    'Bảng chấm điểm hiệu suất nhà thầu định kỳ (Supplier Scorecard) theo quý/năm.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Kiểm soát chất lượng nhà thầu phụ và đơn vị gia công bên ngoài'
            Category = 'Sản xuất, Chất lượng, ISO & An toàn'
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
