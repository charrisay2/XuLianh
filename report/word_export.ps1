param(
    [Parameter(Mandatory=$true)][string]$Docx,
    [Parameter(Mandatory=$true)][string]$Pdf
)

$ErrorActionPreference = "Stop"

$beforePids = @(Get-Process WINWORD -ErrorAction SilentlyContinue | Select-Object -ExpandProperty Id)
$word = New-Object -ComObject Word.Application
$word.Visible = $false
$word.DisplayAlerts = 0

try {
    $doc = $word.Documents.Open($Docx, $false, $false)
    # KHONG cap nhat field o buoc nay: giu nguyen ket qua da xu ly XML
    $doc.Repaginate()

    $pages = $doc.ComputeStatistics(2)
    $doc.Save()

    if (Test-Path $Pdf) { Remove-Item $Pdf -Force }
    $doc.ExportAsFixedFormat($Pdf, 17)

    Write-Output "PAGES=$pages"
    $doc.Close($false)
}
finally {
    try { $word.Quit() } catch { }
    [System.Runtime.InteropServices.Marshal]::ReleaseComObject($word) | Out-Null
    Start-Sleep -Milliseconds 500
    Get-Process WINWORD -ErrorAction SilentlyContinue |
        Where-Object { $beforePids -notcontains $_.Id } |
        Stop-Process -Force -Confirm:$false
}
