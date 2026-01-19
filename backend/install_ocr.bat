@echo off
echo ============================================
echo    OCR Setup for Visual Learning Assistant
echo ============================================
echo.

echo Step 1: Installing Python packages...
pip install pytesseract pdf2image pillow
echo.

echo Step 2: Install Tesseract OCR
echo.
echo Please download and install Tesseract:
echo 1. Visit: https://github.com/UB-Mannheim/tesseract/wiki
echo 2. Download: tesseract-ocr-w64-setup-5.x.x.exe
echo 3. Run installer (use default location)
echo.
start https://github.com/UB-Mannheim/tesseract/wiki
echo.
pause

echo.
echo Step 3: Install Poppler
echo.
echo Please download and install Poppler:
echo 1. Visit: https://github.com/oschwartz10612/poppler-windows/releases
echo 2. Download: Release-XX.XX.X-0.zip
echo 3. Extract to: C:\Program Files\poppler\
echo 4. Add to PATH: C:\Program Files\poppler\Library\bin
echo.
start https://github.com/oschwartz10612/poppler-windows/releases
echo.
pause

echo.
echo ============================================
echo    Installation Complete!
echo ============================================
echo.
echo NEXT STEPS:
echo 1. Restart PowerShell/Terminal
echo 2. Test: tesseract --version
echo 3. Restart backend server
echo 4. Upload your image-based PDF
echo.
echo TROUBLESHOOTING:
echo - If tesseract not found: Add C:\Program Files\Tesseract-OCR to PATH
echo - If poppler error: Add C:\Program Files\poppler\Library\bin to PATH
echo.
pause
