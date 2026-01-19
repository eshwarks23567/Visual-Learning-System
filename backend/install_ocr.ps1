# OCR Installation Script for Visual Learning Assistant
# This script installs Tesseract OCR and Python packages for image-based PDF extraction

Write-Host "============================================" -ForegroundColor Cyan
Write-Host "   OCR Setup for Visual Learning Assistant" -ForegroundColor Cyan
Write-Host "============================================" -ForegroundColor Cyan
Write-Host ""

# Check if running in virtual environment
if ($env:VIRTUAL_ENV) {
    Write-Host "✅ Virtual environment detected: $env:VIRTUAL_ENV" -ForegroundColor Green
} else {
    Write-Host "⚠️  No virtual environment detected!" -ForegroundColor Yellow
    Write-Host "   Recommended: Activate your venv first" -ForegroundColor Yellow
    $continue = Read-Host "Continue anyway? (y/n)"
    if ($continue -ne "y") {
        exit
    }
}

Write-Host ""
Write-Host "Step 1: Installing Python packages..." -ForegroundColor Cyan
pip install pytesseract pdf2image pillow

Write-Host ""
Write-Host "Step 2: Installing Tesseract OCR Engine..." -ForegroundColor Cyan
Write-Host ""

# Check if Tesseract is already installed
$tesseractPath = "C:\Program Files\Tesseract-OCR\tesseract.exe"
if (Test-Path $tesseractPath) {
    Write-Host "✅ Tesseract is already installed at: $tesseractPath" -ForegroundColor Green
} else {
    Write-Host "Tesseract not found. Installing..." -ForegroundColor Yellow
    Write-Host ""
    Write-Host "OPTIONS:" -ForegroundColor Yellow
    Write-Host "  1. Install via Chocolatey (easiest - requires admin)" -ForegroundColor White
    Write-Host "  2. Download installer manually" -ForegroundColor White
    Write-Host ""
    
    $choice = Read-Host "Choose installation method (1 or 2)"
    
    if ($choice -eq "1") {
        Write-Host ""
        Write-Host "Installing Tesseract via Chocolatey..." -ForegroundColor Cyan
        Write-Host "NOTE: This requires administrator privileges" -ForegroundColor Yellow
        
        # Check if chocolatey is installed
        if (Get-Command choco -ErrorAction SilentlyContinue) {
            choco install tesseract -y
        } else {
            Write-Host ""
            Write-Host "❌ Chocolatey not found!" -ForegroundColor Red
            Write-Host "   Install Chocolatey first: https://chocolatey.org/install" -ForegroundColor Yellow
            Write-Host "   Or choose option 2 for manual download" -ForegroundColor Yellow
        }
    } elseif ($choice -eq "2") {
        Write-Host ""
        Write-Host "📥 Manual Download Required:" -ForegroundColor Cyan
        Write-Host ""
        Write-Host "1. Download Tesseract installer from:" -ForegroundColor White
        Write-Host "   https://github.com/UB-Mannheim/tesseract/wiki" -ForegroundColor Cyan
        Write-Host ""
        Write-Host "2. Download the latest Windows installer (.exe)" -ForegroundColor White
        Write-Host "   Recommended: tesseract-ocr-w64-setup-5.x.x.exe" -ForegroundColor Cyan
        Write-Host ""
        Write-Host "3. Run the installer (default location is fine)" -ForegroundColor White
        Write-Host ""
        Write-Host "4. After installation, add to PATH or set TESSERACT_CMD" -ForegroundColor White
        Write-Host ""
        Write-Host "Press any key to open download page..." -ForegroundColor Yellow
        $null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
        Start-Process "https://github.com/UB-Mannheim/tesseract/wiki"
    }
}

Write-Host ""
Write-Host "Step 3: Installing Poppler (for pdf2image)..." -ForegroundColor Cyan
Write-Host ""

# Check if Poppler is installed
$popplerPath = "C:\Program Files\poppler\Library\bin"
if (Test-Path $popplerPath) {
    Write-Host "✅ Poppler found at: $popplerPath" -ForegroundColor Green
} else {
    Write-Host "Poppler not found. Installing..." -ForegroundColor Yellow
    Write-Host ""
    Write-Host "📥 Manual Download Required:" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "1. Download Poppler for Windows from:" -ForegroundColor White
    Write-Host "   https://github.com/oschwartz10612/poppler-windows/releases/" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "2. Download 'Release-XX.XX.X-0.zip' (latest version)" -ForegroundColor White
    Write-Host ""
    Write-Host "3. Extract to C:\Program Files\poppler\" -ForegroundColor White
    Write-Host ""
    Write-Host "4. Add to PATH: C:\Program Files\poppler\Library\bin" -ForegroundColor White
    Write-Host ""
    Write-Host "Press any key to open download page..." -ForegroundColor Yellow
    $null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
    Start-Process "https://github.com/oschwartz10612/poppler-windows/releases/"
}

Write-Host ""
Write-Host "============================================" -ForegroundColor Cyan
Write-Host "   Installation Complete!" -ForegroundColor Green
Write-Host "============================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "NEXT STEPS:" -ForegroundColor Yellow
Write-Host "1. Restart PowerShell/Terminal to apply PATH changes" -ForegroundColor White
Write-Host "2. Verify Tesseract: tesseract --version" -ForegroundColor White
Write-Host "3. Restart the backend server" -ForegroundColor White
Write-Host "4. Upload your image-based PDF (like EOM.pdf)" -ForegroundColor White
Write-Host ""
Write-Host "TROUBLESHOOTING:" -ForegroundColor Yellow
Write-Host "If you get 'tesseract not found' errors:" -ForegroundColor White
Write-Host "  Set environment variable in PowerShell:" -ForegroundColor White
Write-Host '  $env:TESSERACT_CMD = "C:\Program Files\Tesseract-OCR\tesseract.exe"' -ForegroundColor Cyan
Write-Host ""
Write-Host "If you get 'Unable to get page count' errors:" -ForegroundColor White
Write-Host "  Add Poppler to PATH or set in Python:" -ForegroundColor White
Write-Host '  poppler_path = r"C:\Program Files\poppler\Library\bin"' -ForegroundColor Cyan
Write-Host ""

Read-Host "Press Enter to exit"
