# Visual Learning Assistant - Quick Start Installation
# Run this script in PowerShell

Write-Host "================================" -ForegroundColor Cyan
Write-Host "Visual Learning Assistant Setup" -ForegroundColor Cyan
Write-Host "================================" -ForegroundColor Cyan
Write-Host ""

# Step 1: Check Python version
Write-Host "[1/6] Checking Python version..." -ForegroundColor Yellow
$pythonVersion = python --version 2>&1
Write-Host "      Found: $pythonVersion" -ForegroundColor Green

# Step 2: Create virtual environment
Write-Host "`n[2/6] Creating virtual environment..." -ForegroundColor Yellow
if (Test-Path "venv") {
    Write-Host "      Virtual environment already exists, skipping..." -ForegroundColor Green
} else {
    python -m venv venv
    Write-Host "      ✓ Virtual environment created" -ForegroundColor Green
}

# Step 3: Activate virtual environment
Write-Host "`n[3/6] Activating virtual environment..." -ForegroundColor Yellow
& ".\venv\Scripts\Activate.ps1"
Write-Host "      ✓ Virtual environment activated" -ForegroundColor Green

# Step 4: Upgrade pip
Write-Host "`n[4/6] Upgrading pip..." -ForegroundColor Yellow
python -m pip install --upgrade pip --quiet
Write-Host "      ✓ pip upgraded" -ForegroundColor Green

# Step 5: Install dependencies
Write-Host "`n[5/6] Installing dependencies (this may take 5-10 minutes)..." -ForegroundColor Yellow
Write-Host "      Installing core packages..." -ForegroundColor Cyan
pip install fastapi uvicorn python-multipart pydantic aiofiles python-dotenv --quiet

Write-Host "      Installing document processing..." -ForegroundColor Cyan
pip install PyPDF2 python-docx markdown beautifulsoup4 --quiet

Write-Host "      Installing AI/ML packages (this is the big one)..." -ForegroundColor Cyan
pip install sentence-transformers chromadb numpy --quiet

Write-Host "      Installing LLM clients..." -ForegroundColor Cyan
pip install openai anthropic --quiet

Write-Host "      Installing visualization..." -ForegroundColor Cyan
pip install matplotlib pillow --quiet

Write-Host "      ✓ All dependencies installed!" -ForegroundColor Green

# Step 6: Setup environment file
Write-Host "`n[6/6] Setting up environment file..." -ForegroundColor Yellow
if (Test-Path ".env") {
    Write-Host "      .env file already exists, skipping..." -ForegroundColor Yellow
} else {
    Copy-Item ".env.example" ".env"
    Write-Host "      ✓ .env file created from template" -ForegroundColor Green
}

# Final instructions
Write-Host "`n================================" -ForegroundColor Cyan
Write-Host "✓ Installation Complete!" -ForegroundColor Green
Write-Host "================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Next Steps:" -ForegroundColor Yellow
Write-Host "1. Edit .env file and add your API key:" -ForegroundColor White
Write-Host "   notepad .env" -ForegroundColor Cyan
Write-Host ""
Write-Host "2. Choose your LLM provider and add the key:" -ForegroundColor White
Write-Host "   OpenAI: Get key from https://platform.openai.com/api-keys" -ForegroundColor Cyan
Write-Host "   Anthropic: Get key from https://console.anthropic.com/" -ForegroundColor Cyan
Write-Host ""
Write-Host "3. Test the system:" -ForegroundColor White
Write-Host "   python main.py stats" -ForegroundColor Cyan
Write-Host ""
Write-Host "4. Ingest a document:" -ForegroundColor White
Write-Host "   python main.py ingest sample.pdf" -ForegroundColor Cyan
Write-Host ""
Write-Host "5. Ask a question:" -ForegroundColor White
Write-Host '   python main.py query "What is AI?"' -ForegroundColor Cyan
Write-Host ""
Write-Host "6. Start API server:" -ForegroundColor White
Write-Host "   python main.py serve" -ForegroundColor Cyan
Write-Host ""
Write-Host "For detailed API key setup, see: API_KEYS_SETUP.md" -ForegroundColor Yellow
Write-Host ""
