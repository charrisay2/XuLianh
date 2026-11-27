param(
    [string]$Docx = "C:\Users\Lenovo\WorkBuddy AI\Xulianh\Tieu_luan_Nhan_dien_trai_cay_CNN.docx",
    [string]$Pdf  = "C:\Users\Lenovo\WorkBuddy AI\Xulianh\_preview_tieuluan.pdf"
)

$ErrorActionPreference = "Stop"

$py  = "C:\Users\Lenovo\WorkBuddy AI\Xulianh\fruit_cnn\.venv\Scripts\python.exe"
$rep = "C:\Users\Lenovo\WorkBuddy AI\Xulianh\fruit_cnn\report"

Get-Process WINWORD -ErrorAction SilentlyContinue | Stop-Process -Force -Confirm:$false
Start-Sleep -Milliseconds 500

$pages = Join-Path $rep "figpages.json"
if (Test-Path $pages) { Remove-Item $pages -Force }

function Step($label) { Write-Output "== $label ==" }

Step "1/2 build (placeholder page numbers)"
& $py "$rep\build_all.py"

Step "2/2 update fields + export"
& "$rep\word_finalize.ps1" -Docx $Docx -Pdf $Pdf

Step "3/2 fix TOC end + styles"
& $py "$rep\fix_toc_end.py"
& $py "$rep\postprocess_toc.py"
& "$rep\word_export.ps1" -Docx $Docx -Pdf $Pdf

Step "4/2 measure real page numbers"
& $py "$rep\fill_figpages.py" $Pdf

Step "5/2 rebuild with real page numbers"
& $py "$rep\build_all.py"
& "$rep\word_finalize.ps1" -Docx $Docx -Pdf $Pdf

Step "6/2 finalise"
& $py "$rep\fix_toc_end.py"
& $py "$rep\postprocess_toc.py"
& "$rep\word_export.ps1" -Docx $Docx -Pdf $Pdf

Write-Output "XONG"
