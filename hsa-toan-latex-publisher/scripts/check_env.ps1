# Kiem tra nhanh moi truong Windows cho skill hsa-toan-latex-publisher
$env:PATH = [System.Environment]::GetEnvironmentVariable('Path','Machine') + ';' + [System.Environment]::GetEnvironmentVariable('Path','User')

Write-Host '=== CLI TOOLS ==='
foreach ($cmd in @('lualatex','xelatex','pdflatex','latexmk','asy','pdftoppm','pdfinfo','pdfcrop','magick')) {
  $found = Get-Command $cmd -ErrorAction SilentlyContinue
  if ($found) { Write-Host "[OK]    $cmd -> $($found.Source)" }
  else { Write-Host "[THIEU] $cmd" }
}

Write-Host '=== LATEX CORE PACKAGES ==='
foreach ($pkg in @('luadraw.sty','tkz-elements.sty','tkz-euclide.sty','tkz-tab.sty','tikz-3dplot.sty','pgfplots.sty','tcolorbox.sty','adjustbox.sty','needspace.sty','booktabs.sty','caption.sty','tabularx.sty','tikz.sty')) {
  $p = (& kpsewhich $pkg 2>$null)
  if ($p) { Write-Host "[OK]    $pkg" }
  else { Write-Host "[THIEU] $pkg" }
}

Write-Host '=== PYTHON .VENV ==='
$py = Join-Path (Get-Location) '.venv\Scripts\python.exe'
if (Test-Path $py) {
  & $py -c "
for pkg in ['sympy','numpy','scipy','PIL','cv2','fitz','pypdf','pdfplumber','pypdfium2','matplotlib','lxml']:
    try:
        __import__(pkg)
        print('[OK]   ', pkg)
    except Exception as e:
        print('[THIEU]', pkg, e)
"
} else {
  Write-Host "[THIEU] Khong tim thay $py"
}
