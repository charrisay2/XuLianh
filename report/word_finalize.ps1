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

    # Cap nhat tat ca field (gom TOC) hai lan de on dinh so trang
    foreach ($pass in 1..2) {
        $doc.Fields.Update() | Out-Null
        foreach ($toc in $doc.TablesOfContents) { $toc.Update() }
        $doc.Repaginate()
    }

    $pages = $doc.ComputeStatistics(2)   # wdStatisticPages
    $words = $doc.ComputeStatistics(0)   # wdStatisticWords

    $doc.Save()

    if (Test-Path $Pdf) { Remove-Item $Pdf -Force }
    $doc.ExportAsFixedFormat($Pdf, 17)   # wdExportFormatPDF

    Write-Output "PAGES=$pages"
    Write-Output "WORDS=$words"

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
