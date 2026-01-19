# Visual Learning Assistant 🎓✨

A **100% FREE** Retrieval-Augmented Generation (RAG) system with AI-powered image generation, content moderation, and enhanced multi-level educational explanations.

**🆓 No paid API keys required! Runs completely FREE using open-source models.**

**⚡ CURRENT**: Default model is **TinyLlama (1.1B)** - Ultra-fast and lightweight with optional upgrades!

## 🎯 Key Features

### 🚀 **Powered by Local LLMs via Ollama**
- **⚡ Multiple Model Options**:
  - **TinyLlama (1.1B)**: Default - Ultra-fast, only 637MB, perfect for quick responses
  - **Llama2 (7B)**: Optional upgrade - Better quality, 6x more parameters
  - **Phi-3 Mini (3.8B)**: Optional - Microsoft's optimized model
  - **Mistral models**: Optional - Various sizes available
- **🔒 100% Private**: Runs locally via Ollama - your data never leaves your machine
- **⚡ Completely FREE**: No API costs, no cloud dependencies
- **🔄 Fallback Support**: Automatic fallback to alternative models if primary fails
- **🎛️ Multiple LLM Providers**: Supports Ollama (local), HuggingFace (cloud), Mistral AI, Google Gemini

### 🎓 **Educational Excellence**
- **📚 5 Difficulty Levels**: From Elementary (8-12) to Expert/Research level
  - **Elementary**: 300-500 words, simple analogies, fun examples
  - **High School**: 500-800 words, technical terms defined, real-world connections
  - **Undergraduate**: 800-1200 words, detailed mechanisms, quantitative analysis
  - **Graduate**: 1000-1500 words, advanced concepts, research analysis
  - **Expert**: 1200-2000 words, cutting-edge research, critical evaluation
- **� Comprehensive Coverage**: Each level provides detailed, precise, and structured explanations
- **📖 Document Summaries**: Exhaustive analysis with 15+ sections (1000-1500 words)
- **✍️ Enhanced Prompts**: 300+ word specification per difficulty level

### 🛡️ **Content Safety**
- **🚫 Automatic Content Filtering**: Blocks profanity, inappropriate language, and harmful requests
- **� Educational Focus**: Ensures platform is used only for learning
- **💬 Helpful Guidance**: Polite rejection messages guide users to appropriate topics
- **🖼️ Image Moderation**: Prevents generation of inappropriate visuals

### 🎨 **AI-Powered Visualization**
- **🖌️ Multi-Provider Support**: SDXL, Stable Diffusion 2.1, SD 1.5, Pollinations.ai
- **✨ Auto-Fallback**: Tries multiple models for maximum reliability
- **📝 Clean Labels**: Professional text overlays on generated images
- **🎯 Educational Focus**: Optimized prompts for learning materials

### 💬 **Modern User Experience**
- **🌓 Dark/Light Mode**: Beautiful themes with persistent preferences (CSS custom properties)
- **⚡ Real-Time Streaming**: Live response generation with async fetch and Server-Sent Events
- **💬 ChatGPT-Style Interface**: Modern message bubbles with sidebar navigation
- **📱 Responsive Design**: Works on desktop, tablet, and mobile (CSS flexbox/grid)
- **💾 Session Management**: Save and restore chat history (localStorage)
- **� Theme Persistence**: Remembers dark/light mode preference across sessions
- **📜 Conversation Context**: Multi-turn conversations with full history support

### 📚 **Advanced Document Processing**
- **🔍 Layout-Aware Extraction**: Preserves document structure with PyMuPDF (fitz)
- **📊 Table Detection**: Extracts and formats tables automatically with pdfplumber
- **🖼️ OCR Support**: Image-based PDF text extraction with Tesseract (pytesseract + pdf2image)
- **🧠 Semantic Chunking**: Topic-aware text splitting with LangChain RecursiveCharacterTextSplitter
- **🧹 Smart Cleaning**: Fixes hyphenation, removes artifacts, normalizes text
- **📄 Multi-Format**: PDF, DOCX, TXT, Markdown, HTML support (PyPDF2, python-docx, markdown, BeautifulSoup4)

### 🆓 **100% FREE Infrastructure**
- **🤖 Local LLM**: TinyLlama/Llama2/Phi-3 via Ollama (completely free, runs locally)
- **🔍 Free Embeddings**: SentenceTransformers `all-MiniLM-L6-v2` (runs locally)
- **💾 Free Vector Database**: ChromaDB 0.4.18 (local storage with SQLite)
- **🎨 Free Images**: Multiple AI providers with automatic fallback
  - HuggingFace SDXL, SD 2.1, SD 1.5 (free tier)
  - Pollinations.ai with Flux model (always-available backup)

## 🏗️ System Architecture

```
┌──────────────────────────────────────────────────────────────────┐
│         Visual Learning Assistant (Enhanced Edition)             │
│              Content Filtering • Multi-Level Learning            │
└──────────────────────────────────────────────────────────────────┘
                              │
        ┌─────────────────────┼─────────────────────┐
        │                     │                     │
        ▼                     ▼                     ▼
┌───────────────┐   ┌──────────────────┐   ┌──────────────────┐
│ Content Filter│   │ Enhanced LLM     │   │  AI Image Gen    │
│ (Moderation)  │   │ (5 Levels)       │   │  (Multi-Model)   │
└───────┬───────┘   └────────┬─────────┘   └──────┬───────────┘
        │                    │                     │
        └────────────────────┼─────────────────────┘
                             │
        ┌────────────────────┼────────────────────┐
        │                    │                    │
        ▼                    ▼                    ▼
┌───────────────┐   ┌──────────────────┐   ┌──────────────┐
│ Data Ingestion│   │ Semantic Search  │   │  Session     │
│ (Advanced)    │   │   (Vector DB)    │   │  Management  │
└───────────────┘   └──────────────────┘   └──────────────┘
```

## 📊 5-Level Difficulty System

| Level | Age/Audience | Word Count | Depth | Example Topics |
|-------|-------------|------------|-------|----------------|
| **Elementary** | 8-12 years | 300-500 | Simple analogies | "What is gravity?" |
| **High School** | 14-18 years | 500-800 | Technical basics | "How does DNA work?" |
| **Undergraduate** | College | 800-1200 | Detailed mechanisms | "Explain neural networks" |
| **Graduate** | Masters | 1000-1500 | Advanced research | "Analyze transformers" |
| **Expert** | PhD/Research | 1200-2000 | Cutting-edge | "Quantum error correction" |

**📖 See `DIFFICULTY_LEVELS_GUIDE.md` for complete specifications**  
**📖 See `EXAMPLE_DIFFICULTY_COMPARISON.md` for side-by-side examples**

## 📋 Workflow - Enhanced Pipeline

1. **🛡️ Content Moderation** (NEW!)
   - Automatic profanity filtering
   - Harmful content detection
   - Educational focus enforcement
   - Polite rejection messages

2. **📚 Enhanced Data Ingestion & Processing**
   - **Advanced PDF extraction** with PyMuPDF layout analysis
   - **Table extraction** with pdfplumber for structured data
   - **Smart text cleaning** (hyphenation, ligatures, page numbers)
   - **Topic-aware semantic chunking** that respects document structure
   - Support for PDF, DOCX, TXT, Markdown, HTML

3. **🔍 Embedding Generation & Storage**
   - Generate embeddings using SentenceTransformers (local, free)
   - Store in ChromaDB vector database
   - Enable efficient semantic retrieval

4. **🔎 Semantic Search**
   - Convert query to embedding
   - Retrieve top-K relevant passages
   - Rank by cosine similarity

5. **🎓 LLM Explanation Generation** (ENHANCED!)
   - **5 difficulty levels** with detailed specifications
   - **300+ word prompts** per level for precision
   - **Comprehensive structure**: 10-15 sections per response
   - **Word count targets**: 300 (elementary) to 2000 (expert)
   - Adaptive to difficulty level and language

6. **🎨 Multi-Model Visualization Creation**
   - Auto-fallback across 4 AI models (SDXL → SD2.1 → SD1.5 → Pollinations)
   - Content-filtered image generation
   - Clean text overlays with topic labels
   - Educational prompt optimization

## 🚀 Quick Start (5 Minutes to FREE Setup!)

### Step 0: Install Ollama and Choose Your Model (One-Time Setup)
```powershell
# 1. Download and install Ollama from: https://ollama.ai/download
# 2. Choose and pull a model (pick one):

# Option A: TinyLlama (Recommended for beginners - Fast & Small)
ollama pull tinyllama    # Only 637MB, ultra-fast

# Option B: Llama2 (Better quality - Recommended for production)
ollama pull llama2       # 3.8GB, higher quality responses

# Option C: Phi-3 Mini (Microsoft's optimized model)
ollama pull phi3         # 2.2GB, good balance

# 3. Verify installation:
ollama list
# You should see your chosen model in the list

# That's it! Ollama will run in the background automatically.
```

### Step 1: Install Python Dependencies
```powershell
# Navigate to the project
cd visual-learning-assistant

# Install backend dependencies (includes enhanced document processing)
cd backend
pip install -r requirements.txt

# This installs:
# Core Framework:
#   - FastAPI 0.104.1 (REST API framework)
#   - Uvicorn 0.24.0 (ASGI server)
#   - Pydantic 2.5.2 (data validation)
# 
# Document Processing:
#   - PyMuPDF/fitz >=1.23.0 (advanced PDF extraction with layout analysis)
#   - pdfplumber >=0.10.0 (table extraction and formatting)
#   - pytesseract >=0.3.10 (OCR for image-based PDFs)
#   - pdf2image >=1.16.3 (PDF to image conversion for OCR)
#   - PyPDF2 3.0.1 (PDF fallback)
#   - python-docx 1.1.0 (Word documents)
#   - markdown 3.5.1, beautifulsoup4 4.12.2 (HTML/Markdown)
# 
# AI & Embeddings:
#   - langchain-text-splitters >=0.0.1 (semantic chunking)
#   - sentence-transformers 2.2.2 (local embeddings)
#   - chromadb 0.4.18 (vector database)
# 
# Visualization:
#   - matplotlib 3.8.2 (charts)
#   - pillow 10.1.0 (image processing)
# 
# Utilities:
#   - requests 2.31.0 (HTTP client for Ollama/HF APIs)
#   - python-dotenv 1.0.0 (environment variables)
#   - numpy 1.24.3, aiofiles 23.2.1
```

### Step 2: Configure API Keys (FREE Tiers)
```powershell
# Copy example config
copy .env.example .env

# Edit .env and add your FREE API keys:
# 1. HuggingFace Token (FREE): https://huggingface.co/settings/tokens
#    - Used for: SDXL image generation, LLM models
#    - Free tier: Generous rate limits
# 
# 2. (Optional) Google Gemini (FREE): https://makersuite.google.com/app/apikey
#    - Used for: Alternative LLM option
#    - Free tier: 60 requests/minute
```

**🔑 API Key Setup**:
```env
# Required for AI Image Generation
HUGGINGFACE_API_KEY=hf_your_token_here

# LLM Provider Options (choose one)
LLM_PROVIDER=ollama              # Local, 100% free (recommended)
# LLM_PROVIDER=huggingface       # Cloud, free tier
# LLM_PROVIDER=mistralai         # Mistral AI, free tier (1M tokens/month)
# LLM_PROVIDER=gemini            # Google Gemini, requires API key

# LLM Models (depends on provider)
LLM_MODEL=tinyllama              # For ollama (default - 637MB, fast)
# LLM_MODEL=llama2               # For ollama (3.8GB, better quality)
# LLM_MODEL=phi3                 # For ollama (2.2GB, Microsoft optimized)
# LLM_MODEL=mistralai/Mistral-7B-Instruct-v0.1  # For huggingface
# LLM_MODEL=gemini-pro           # For gemini

# Fallback Options (automatic fallback if primary fails)
FALLBACK_LLM_PROVIDER=ollama     # Fallback provider
FALLBACK_LLM_MODEL=tinyllama     # Fallback model

# Optional: Additional LLM API Keys
# MISTRALAI_API_KEY=your_key_here  # For Mistral AI provider
# GEMINI_API_KEY=your_key_here     # For Google Gemini provider
```

### Step 3: Start the Servers
```powershell
# From the project root directory
.\START_SERVERS.bat
```

This will start:
- **Backend Server** on http://localhost:8000 (FastAPI with TinyLlama)
- **Frontend Server** on http://localhost:3000 (Web UI)

### Step 4: Open the App
Open your browser and go to:
```
http://localhost:3000/index_new.html
```

**🎉 You're running with FREE models! No credit card needed!**

---

## ⚡ Latest Updates (v2.3 - October 2025)

### 🚀 **Flexible LLM System with Multi-Provider Support**
- **Multiple Model Options**: TinyLlama (default), Llama2, Phi-3, or any Ollama-compatible model
- **Multi-Provider Architecture**: Supports Ollama (local), HuggingFace, Mistral AI, Google Gemini
- **Automatic Fallback**: If primary LLM fails, automatically switches to fallback provider/model
- **No Instruction Echoing**: Cleaned responses with 40+ skip patterns to remove system prompt repetition
- **Still 100% FREE**: Default setup uses local Ollama - no API costs, completely private

### 🔧 **Technical Stack**
- **Backend Framework**: FastAPI 0.104.1 + Uvicorn 0.24.0 (async REST API)
- **LLM Integration**: Ollama (local), HuggingFace Inference API, Mistral AI, Google Gemini
- **Vector Database**: ChromaDB 0.4.18 with SQLite backend
- **Embeddings**: sentence-transformers 2.2.2 (`all-MiniLM-L6-v2` model)
- **Document Processing**: PyMuPDF, pdfplumber, pytesseract, PyPDF2, python-docx
- **OCR Support**: Tesseract OCR via pytesseract + pdf2image
- **Text Splitting**: LangChain RecursiveCharacterTextSplitter for semantic chunking
- **Frontend**: Vanilla HTML/CSS/JavaScript with async streaming and localStorage
- **Image Generation**: Multi-model fallback (SDXL → SD 2.1 → SD 1.5 → Pollinations.ai)

---

## ✨ Recent Improvements (v2.0)

### 🎓 Enhanced Multi-Level Learning System
- **5 Difficulty Levels**: Elementary to Expert with precise specifications
- **Detailed Prompts**: 300+ words of guidelines per level
- **Comprehensive Output**: 
  - Elementary: 300-500 words with simple analogies
  - High School: 500-800 words with defined technical terms
  - Undergraduate: 800-1200 words with detailed mechanisms
  - Graduate: 1000-1500 words with research analysis
  - Expert: 1200-2000 words with cutting-edge insights
- **Structured Sections**: 10-15 sections per explanation (Introduction, Core Concepts, Examples, Takeaways, etc.)
- **Document Summaries**: Exhaustive 1000-1500 word analysis with 15+ sections

### 🛡️ Content Moderation & Safety
- **Automatic Filtering**: Blocks profanity, inappropriate language, and harmful content
- **Educational Focus**: Ensures platform is used only for learning
- **Smart Detection**: Pattern-based recognition with variations (case-insensitive)
- **Helpful Guidance**: Polite rejection messages with suggested topics
- **Image Safety**: Prevents generation of inappropriate visuals
- **Privacy-Preserving**: All filtering happens locally

### 🎨 Multi-Model AI Image Generation
- **4-Model Fallback System**: SDXL → SD 2.1 → SD 1.5 → Pollinations.ai
- **Smart Retry Logic**: Automatically tries next model if one fails
- **Enhanced Prompts**: Optimized for educational clarity
- **Clean Overlays**: Professional topic labels with bold fonts
- **Content Filtering**: Blocks inappropriate image generation

### � Document Processing Overhaul
- **�🔍 Layout-Aware PDF Extraction**: Preserves headers, paragraphs, and document structure using PyMuPDF
- **📊 Smart Table Extraction**: Automatically detects and formats tables with pdfplumber
- **🧠 Topic-Aware Chunking**: Uses LangChain for intelligent text splitting that respects section boundaries
- **🧹 Advanced Text Cleaning**: Fixes hyphenation, ligatures, removes page numbers, normalizes punctuation
- **📈 Quality Metrics**: Every document gets a quality score and extractability assessment
- **🎯 Better Error Handling**: Graceful handling of empty or corrupted documents

### 💬 User Experience Improvements
- **Streaming Display**: Real-time response with typing animation
- **Enhanced Formatting**: Bold terms, clear hierarchy, better readability
- **Debug Logging**: Comprehensive console output for troubleshooting
- **Session Persistence**: Save and restore chat history
- **Responsive Design**: Works beautifully on all screen sizes

**📖 Documentation Added**:
- `DIFFICULTY_LEVELS_GUIDE.md` - Complete specification of all 5 levels
- `EXAMPLE_DIFFICULTY_COMPARISON.md` - Side-by-side examples showing differences
- `CONTENT_FILTERING.md` - Content moderation system details
- `backend/DOCUMENT_EXTRACTION_ENHANCEMENTS.md` - Technical details of processing improvements

---

## 🆓 FREE Setup Details

| Component | Technology | Cost | Setup Time | Details |
|-----------|----------|------|------------|---------|
| **LLM** | Ollama (TinyLlama/Llama2/Phi-3) | $0 forever | 2 minutes | Local, Private, Multiple model options |
| **Image Generation** | HuggingFace + Pollinations.ai | $0 (generous limits) | 2 minutes | 4-model fallback system |
| **Embeddings** | SentenceTransformers 2.2.2 | $0 forever | Automatic | Local `all-MiniLM-L6-v2` model |
| **Vector DB** | ChromaDB 0.4.18 | $0 forever | Automatic | SQLite-backed, local storage |
| **Content Filter** | Custom Python regex | $0 forever | Automatic | Privacy-preserving, pattern-based |
| **Backend** | FastAPI 0.104.1 + Uvicorn | $0 forever | Included | Async REST API with streaming |
| **Frontend** | Vanilla JS + localStorage | $0 forever | Included | No build step, no dependencies |

**Total Monthly Cost**: **$0.00** 💰

**📖 See `backend/API_KEYS_SETUP.md` for detailed setup instructions!**

---

## 🚀 Installation

### Prerequisites
- Python 3.8+
- pip package manager
- Windows/Linux/Mac

### Automated Setup (Recommended)

```powershell
# 1. Install backend dependencies
cd backend
pip install -r requirements.txt

# 2. Configure API keys
copy .env.example .env
# Edit .env with your free API keys (see API_KEYS_SETUP.md)

# 3. Start both servers
cd ..
.\START_SERVERS.bat  # Windows
# Or: ./START_SERVERS.sh  # Linux/Mac

# 4. Open browser
# http://localhost:3000/index_new.html
```

### Environment Variables

Create a `.env` file in the `backend/` directory:

```bash
# HuggingFace (for image generation and optional HF LLM)
HUGGINGFACE_API_KEY=hf_your_token_here

# LLM Configuration
LLM_PROVIDER=ollama                    # Options: ollama, huggingface, mistralai, gemini
LLM_MODEL=tinyllama                   # For ollama: tinyllama, llama2, phi3, etc.
OLLAMA_BASE_URL=http://localhost:11434 # Ollama server URL

# Fallback Configuration (optional)
FALLBACK_LLM_PROVIDER=ollama
FALLBACK_LLM_MODEL=tinyllama

# Optional: Additional Provider API Keys
# MISTRALAI_API_KEY=your_key_here     # For Mistral AI provider (1M tokens/month free)
# GEMINI_API_KEY=your_key_here        # For Google Gemini provider

# LLM Settings
MAX_TOKENS=8192                        # Maximum tokens for LLM responses
TEMPERATURE=0.7                        # LLM temperature (0.0-1.0)

# Embedding & Vector Database
EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2
TOP_K_RESULTS=10                       # Number of context chunks to retrieve

# Document Processing
CHUNK_SIZE=500                         # Size of text chunks
CHUNK_OVERLAP=50                       # Overlap between chunks
```

**📖 For detailed API key setup, see `backend/API_KEYS_SETUP.md`**

## 📖 Usage Guide

### Web Interface (Recommended)

**Starting the System**:
```powershell
.\START_SERVERS.bat  # Windows
# Or: ./START_SERVERS.sh  # Linux/Mac
```

**Using the Interface**:
1. 🌐 Open browser: `http://localhost:3000/index_new.html`
2. 📎 Upload documents (PDF, DOCX, TXT, MD, HTML)
3. 🎚️ Select difficulty level:
   - **Elementary** (8-12): Simple, fun explanations
   - **High School** (14-18): Clear, engaging content
   - **Undergraduate**: Detailed, academic
   - **Graduate**: Advanced, research-focused
   - **Expert**: Cutting-edge, authoritative
4. 💬 Ask questions in natural language
5. 🎨 Get AI-generated visualizations automatically
6. 📥 Download images or save sessions

**Pro Tips**:
- ✅ **Be specific**: "Explain neural network backpropagation" > "Tell me about AI"
- ✅ **Match level to audience**: Choose appropriate difficulty for your knowledge
- ✅ **Use documents**: Upload materials for comprehensive summaries
- ✅ **Try multiple queries**: Ask follow-up questions for deeper understanding
- ✅ **Experiment with levels**: Compare explanations across difficulty settings

**Features**:
- 💬 ChatGPT-style interface with message history
- 🗂️ Session management - save and restore conversations
- 🌓 Dark/Light mode - beautiful themes
- 📊 Difficulty selector - 5 levels from elementary to expert
- 🌍 Language selector - 8 languages supported
- 🖼️ AI-generated images - automatic educational visualizations
- ⚡ Real-time streaming - watch responses generate live
- 🛡️ Content filtering - safe, educational environment

### REST API

**Start the Server**
```powershell
cd backend
python api_server.py
```

**API Endpoints**

Upload Document:
```powershell
curl -X POST "http://localhost:8000/upload/document" -F "file=@document.pdf"
```

Query System:
```powershell
curl -X POST "http://localhost:8000/query" -H "Content-Type: application/json" -d "{\"question\": \"What is machine learning?\", \"difficulty_level\": \"undergraduate\", \"language\": \"en\", \"create_visualization\": true}"
```

Stream Response:
```powershell
curl -N "http://localhost:8000/stream/query?question=What%20is%20AI"
```

Get Statistics:
```powershell
curl "http://localhost:8000/statistics"
```

**View API Documentation**: Open browser at `http://localhost:8000/docs`

### Python API

```python
from rag_pipeline import RAGPipeline
from pathlib import Path

# Initialize
rag = RAGPipeline()

# Ingest documents
rag.ingest_document(Path("textbook.pdf"))

# Query
result = rag.query(
    question="Explain Newton's laws of motion",
    difficulty_level="high_school",
    language="en",
    create_visualization=True
)

print(result['explanation'])
print(f"Visualization: {result.get('visualization')}")
```

## � Example Queries by Difficulty Level

### Elementary (Ages 8-12)
**Query**: "What is gravity?"
**Response Length**: ~350 words
**Style**: Simple words, fun analogies (gravity like a invisible rope pulling things down)
**Examples**: Dropping a ball, moon orbiting Earth
**Tone**: Exciting and friendly

### High School (Ages 14-18)
**Query**: "How does photosynthesis work?"
**Response Length**: ~650 words
**Style**: Technical terms defined, step-by-step process
**Examples**: Light-dependent vs. light-independent reactions, real crops
**Tone**: Educational but engaging

### Undergraduate (College)
**Query**: "Explain neural network backpropagation"
**Response Length**: ~1000 words
**Style**: Detailed mechanisms, mathematical concepts, equations
**Examples**: Multi-layer perceptron, gradient descent, chain rule
**Tone**: Academic and thorough

### Graduate (Masters)
**Query**: "Analyze transformer architecture efficiency"
**Response Length**: ~1300 words
**Style**: Advanced concepts, research analysis, trade-offs
**Examples**: Attention mechanisms, computational complexity, recent papers
**Tone**: Advanced analytical

### Expert (PhD/Research)
**Query**: "Discuss quantum error correction methods"
**Response Length**: ~1700 words
**Style**: Cutting-edge research, competing theories, unsolved problems
**Examples**: Surface codes, topological qubits, decoherence challenges
**Tone**: Research-level, critical

**📖 See `EXAMPLE_DIFFICULTY_COMPARISON.md` for detailed side-by-side comparisons!**

---

## �📁 Project Structure

```
visual-learning-assistant/
├── START_SERVERS.bat               # One-click server launcher
├── README.md                       # This comprehensive guide
├── QUICK_START.md                  # Quick 5-minute setup
├── DIFFICULTY_LEVELS_GUIDE.md      # ⭐ NEW: Complete difficulty specs
├── EXAMPLE_DIFFICULTY_COMPARISON.md # ⭐ NEW: Side-by-side examples
├── CONTENT_FILTERING.md            # ⭐ NEW: Content moderation details
├── backend/
│   ├── api_server.py              # FastAPI REST API with filtering
│   ├── rag_pipeline.py            # Complete RAG pipeline
│   ├── llm_generator.py           # ⭐ ENHANCED: 5-level system
│   ├── content_filter.py          # ⭐ NEW: Content moderation
│   ├── ai_image_generator.py      # ⭐ ENHANCED: Multi-model fallback
│   ├── data_ingestion.py          # Enhanced document processing
│   ├── embedding_storage.py       # Vector DB (ChromaDB)
│   ├── visualization_generator.py # Chart/diagram generation
│   ├── diagram_generator.py       # Flowchart/mindmap tools
│   ├── web_search.py              # Web search for context
│   ├── config.py                  # ⭐ UPDATED: MAX_TOKENS = 8192
│   ├── requirements.txt           # Python dependencies
│   ├── .env.example               # Environment template
│   ├── .env                       # Your API keys (gitignored)
│   ├── API_KEYS_SETUP.md          # API key setup guide
│   ├── FREE_SETUP_GUIDE.md        # Free tier setup guide
│   ├── DOCUMENT_EXTRACTION_ENHANCEMENTS.md  # Processing details
│   ├── vector_db/                 # ChromaDB storage (auto-created)
│   ├── visualizations/            # Generated images (auto-created)
│   ├── uploads/                   # Uploaded documents (auto-created)
│   ├── blobs/                     # Ollama model cache
│   └── manifests/                 # Model manifests
└── frontend/
    ├── index_new.html             # ⭐ ENHANCED: Streaming, debug logs
    ├── serve.py                   # Frontend server
    ├── package.json               # Node dependencies (optional)
    └── src/                       # Source assets

⭐ = New or significantly enhanced in v2.0
```

## 🎨 AI Image Generation (Enhanced)

The system features a **4-model fallback system** for reliable image generation:

### Multi-Model Architecture
1. **SDXL** (Stable Diffusion XL) - Highest quality
2. **SD 2.1** (Stable Diffusion 2.1) - High quality fallback
3. **SD 1.5** (Stable Diffusion 1.5) - Reliable standard
4. **Pollinations.ai** (Flux model) - Always-available backup

If one model fails or hits rate limits, automatically tries the next!

### Features
- **🎯 Educational Prompts**: Optimized for learning materials
- **✨ Clean Labels**: Professional text overlays showing topic names
- **🛡️ Content Filtering**: Blocks inappropriate image generation
- **🔄 Smart Retry**: Automatic fallback to next model
- **📊 High Quality**: 1024x1024 publication-ready images
- **🌐 Web-Enhanced**: Uses web search for better visual concepts

### Example
```
Question: "What is photosynthesis?"
→ Tries SDXL first (best quality)
→ If fails, tries SD 2.1
→ If fails, tries SD 1.5  
→ If fails, uses Pollinations.ai (always works)
→ Adds clean "Photosynthesis" label overlay
→ Returns professional educational infographic
```

## 📄 Enhanced Document Processing

The system features **advanced document extraction** capabilities:

### PDF Processing
- **Layout-Aware Extraction**: Preserves document structure (headers, paragraphs, sections)
- **Font Analysis**: Automatically detects headers based on font size and styling
- **Table Extraction**: Extracts and formats tables with proper alignment
- **Multi-Strategy Approach**:
  1. PyMuPDF (best quality with layout preservation)
  2. pdfplumber (excellent for tables and structured data)
  3. PyPDF2 (reliable fallback)

### Smart Text Cleaning
- **Hyphenation Fixing**: Repairs words split across lines
- **Ligature Correction**: Fixes fi, fl and other ligatures
- **Page Number Removal**: Automatically removes headers and footers
- **Punctuation Normalization**: Standardizes quotes, dashes, etc.
- **Whitespace Optimization**: Removes excess spacing while preserving structure

### Topic-Aware Chunking
- **Section Detection**: Identifies markdown headers, numbered sections, and titles
- **Boundary Respect**: Avoids splitting text mid-topic
- **Context Preservation**: Maintains overlap between chunks for continuity
- **Semantic Splitting**: Uses LangChain text splitters for intelligent chunking

### Metadata Extraction
- **PDF Metadata**: Title, author, subject, keywords, pages
- **DOCX Metadata**: Core properties and document statistics
- **Quality Metrics**: Extraction quality scores and text extractability
- **Chunk Metadata**: Length, word count, table presence indicators

### Supported Formats
| Format | Extraction Quality | Table Support | Metadata |
|--------|-------------------|---------------|----------|
| PDF | ⭐⭐⭐⭐⭐ (Layout-aware) | ✅ Yes | ✅ Full |
| DOCX | ⭐⭐⭐⭐⭐ (Full formatting) | ✅ Yes | ✅ Full |
| TXT | ⭐⭐⭐ (Basic) | ❌ No | ⚠️ Limited |
| Markdown | ⭐⭐⭐⭐ (Structure preserved) | ⚠️ Partial | ⚠️ Limited |
| HTML | ⭐⭐⭐ (Text only) | ❌ No | ⚠️ Limited |

**📖 For technical details, see `backend/DOCUMENT_EXTRACTION_ENHANCEMENTS.md`**

## 🌍 Supported Languages

- English (en)
- Spanish (es)
- French (fr)
- German (de)
- Chinese (zh)
- Hindi (hi)
- Arabic (ar)

## 📊 Difficulty Levels

- **Elementary**: Ages 8-12, simple analogies
- **High School**: Ages 14-18, basic technical terms
- **Undergraduate**: University level, technical depth
- **Graduate**: Masters level, advanced concepts
- **Expert**: Research level, specialized terminology

## 🔧 Configuration

Edit `backend/config.py` to customize:

```python
# LLM Settings (Default: TinyLlama via Ollama)
LLM_PROVIDER = os.getenv("LLM_PROVIDER", "ollama")  # ollama, huggingface, mistralai, gemini
LLM_MODEL = os.getenv("LLM_MODEL", "tinyllama")     # Model depends on provider
MAX_TOKENS = 8192                                    # Increased for detailed responses
TEMPERATURE = 0.7                                    # Creativity level (0.0-1.0)

# Embedding Settings (Local SentenceTransformers)
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
COLLECTION_NAME = "educational_docs"
TOP_K_RESULTS = 10                                   # Number of relevant chunks to retrieve

# Document Processing Settings
CHUNK_SIZE = 500                                     # Size of text chunks
CHUNK_OVERLAP = 50                                   # Overlap between chunks
SUPPORTED_FILE_TYPES = [".pdf", ".txt", ".md", ".docx", ".html"]

# Vector Database (ChromaDB with SQLite)
VECTOR_DB_DIR = Path("vector_db")                   # Local storage directory

# Visualization Settings
VISUALIZATIONS_DIR = Path("visualizations")         # Generated images directory
DPI = 100
IMAGE_WIDTH = 800
IMAGE_HEIGHT = 600

# Educational Settings
DIFFICULTY_LEVELS = ["elementary", "high_school", "undergraduate", "graduate", "expert"]
SUPPORTED_LANGUAGES = ["en", "es", "fr", "de", "zh", "hi", "ar", "ja"]
```

### Document Processing Options

The enhanced document processor can be configured in code:

```python
from data_ingestion import DocumentProcessor

# Initialize with options
processor = DocumentProcessor(
    extract_tables=True,  # Enable table extraction with pdfplumber
    use_ocr=True         # Enable OCR for image-based PDFs with Tesseract
)

# Process with smart chunking
chunks = processor.process_and_chunk(
    file_path=Path("document.pdf"),
    smart_chunking=True  # Use LangChain RecursiveCharacterTextSplitter
)

# Available extraction methods (automatic fallback):
# 1. PyMuPDF (fitz) - Best quality, layout-aware
# 2. pdfplumber - Excellent for tables
# 3. pytesseract - OCR for scanned/image PDFs
# 4. PyPDF2 - Reliable fallback
```

## 📚 Examples

### Example 1: Biology Concept with Enhanced Extraction
```
1. Upload biology textbook PDF (tables and structure preserved)
2. System extracts text with layout analysis
3. Ask: "What is photosynthesis?"
4. Select difficulty: "High School"
5. Get: Detailed explanation + AI-generated image with clean "Photosynthesis" label
```

### Example 2: Computer Science with Table Data
```
1. Upload CS notes with algorithm complexity tables
2. System extracts tables with proper formatting
3. Ask: "Explain binary search algorithm"
4. Select difficulty: "Undergraduate"
5. Get: Step-by-step explanation including table data
```

### Example 3: Multi-Page Document with Smart Chunking
```
1. Upload research paper with sections and headers
2. System detects sections and chunks intelligently
3. Ask: "Summarize the methodology section"
4. Get: Context-aware response respecting document structure
```

### Example 4: History with Preserved Formatting
```
1. Upload history document with timelines
2. System preserves formatting and structure
3. Ask: "Timeline of World War 2"
4. Select language: "Spanish"
5. Get: Chronological explanation in Spanish
```

## 🧪 Testing

```powershell
# Test document ingestion
python -c "from rag_pipeline import RAGPipeline; from pathlib import Path; rag = RAGPipeline(); result = rag.ingest_document(Path('test.pdf')); print(result)"

# Test query
python -c "from rag_pipeline import RAGPipeline; rag = RAGPipeline(); result = rag.query('Test question'); print(result['explanation'])"
```

## 🐛 Troubleshooting

### Common Issues

**1. Servers won't start**
```powershell
# Kill any running Python processes
Get-Process python -ErrorAction SilentlyContinue | Stop-Process -Force

# Try again
.\START_SERVERS.bat
```

**2. Ollama model not available**
```powershell
# Install Ollama first: https://ollama.ai/download
# Then pull your desired model
ollama pull tinyllama  # Default model (637MB)
# OR
ollama pull llama2     # Better quality (3.8GB)
# OR
ollama pull phi3       # Microsoft optimized (2.2GB)

# Verify it's installed
ollama list

# Update your .env file to match:
# LLM_MODEL=tinyllama  (or llama2, or phi3)
```

**3. Image generation fails**
- Check your HuggingFace API key in `.env`
- System automatically tries 4 models in order (SDXL → SD 2.1 → SD 1.5 → Pollinations)
- Pollinations.ai should always work as final fallback (no API key needed)
- Check `backend/visualizations/` folder permissions
- Review console logs for specific error messages

**4. ChromaDB Issues**
```powershell
# Clear and reinitialize database
cd backend
python -c "from embedding_storage import EmbeddingManager; em = EmbeddingManager(); em.delete_collection()"
```

**5. Frontend not loading**
- Make sure you're opening `http://localhost:3000/index_new.html` (not index.html)
- Check browser console for errors
- Clear browser cache

## 📈 Performance Tips

- **Choose Right Model**: 
  - TinyLlama: Fastest, good for quick queries (637MB)
  - Llama2: Best quality, slightly slower (3.8GB)
  - Phi-3: Good balance of speed and quality (2.2GB)
- **Enable Fallback**: Configure fallback provider for reliability
- **Batch Upload**: Upload multiple documents at once
- **Smart Chunking**: LangChain's RecursiveCharacterTextSplitter provides better context
- **Table Extraction**: pdfplumber automatically detects and formats tables
- **OCR Support**: Use pytesseract for scanned/image-based PDFs
- **Layout Preservation**: PyMuPDF maintains document structure
- **Image Generation**: 4-model fallback ensures images always generate
- **Cache Models**: Ollama caches models locally (stored in `blobs/` directory)
- **Vector Storage**: ChromaDB uses SQLite for efficient local storage
- **Async Operations**: FastAPI + Uvicorn enable concurrent request handling
- **Document Processing**: 
  - PyMuPDF: Fast, high-quality, layout-aware
  - pdfplumber: Best for tables and structured data
  - pytesseract: OCR for image-based content
  - LangChain: Semantic chunking improves retrieval accuracy

## 🎯 Features Showcase

### Enhanced Document Processing
- **Layout-aware PDF extraction** preserves structure and formatting
- **Automatic table detection** with proper alignment
- **Smart semantic chunking** respects topic boundaries
- **Quality metrics** for each document and chunk
- **Multi-format support** with optimized extraction methods

### Modern Chat UI
- **ChatGPT-style interface** with message bubbles
- **Sidebar** for session management
- **Dark/Light mode** with smooth transitions
- **Streaming responses** for real-time feedback
- **Session persistence** using localStorage

### AI-Powered Learning
- **Smart image generation** with clean topic labels (not full prompts)
- **Web search integration** for better visual concepts
- **Adaptive difficulty** from elementary to expert
- **Multi-language support** for global accessibility

### Developer-Friendly
- **REST API** with FastAPI
- **Streaming endpoints** for real-time updates
- **CORS enabled** for easy integration
- **Comprehensive docs** at `/docs` endpoint
- **Modular architecture** for easy customization

## 🤝 Contributing

Contributions welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## 📄 License

MIT License - see LICENSE file for details

## 🙏 Acknowledgments

### Core Technologies
- **Ollama**: Easy local LLM deployment and management (TinyLlama, Llama2, Phi-3, etc.)
- **Meta AI**: TinyLlama (1.1B) and Llama2 (7B) - High-quality open-source LLMs
- **Microsoft**: Phi-3 Mini (3.8B) - Optimized language model
- **FastAPI**: Modern async web framework (0.104.1)
- **Uvicorn**: Lightning-fast ASGI server (0.24.0)

### AI & ML Libraries
- **HuggingFace**: Transformers library, model hosting, and Inference API
- **Sentence Transformers**: Local embeddings with all-MiniLM-L6-v2 (2.2.2)
- **ChromaDB**: Fast vector database with SQLite backend (0.4.18)
- **LangChain**: Advanced text splitting and chunking (RecursiveCharacterTextSplitter)

### Document Processing
- **PyMuPDF (fitz)**: Advanced PDF extraction with layout preservation
- **pdfplumber**: Table extraction and structured data parsing
- **Tesseract OCR**: Image-based PDF text extraction (via pytesseract)
- **python-docx**: Microsoft Word document processing
- **BeautifulSoup4**: HTML parsing and cleaning

### Image Generation
- **Stability AI**: SDXL, SD 2.1, SD 1.5 models
- **Pollinations.ai**: Flux model - Reliable fallback service

### Utilities
- **Pillow (PIL)**: Image processing and manipulation
- **matplotlib**: Chart and diagram generation
- **Pydantic**: Data validation and settings management
- **python-dotenv**: Environment variable management

## 📧 Support

For questions or issues:
- Check `QUICK_START.md` for setup help
- See `backend/API_KEYS_SETUP.md` for API configuration
- Review `backend/FREE_SETUP_GUIDE.md` for free tier details

## 🗺️ Roadmap

### Completed ✅ (v2.0)
- [x] Modern chat UI with sidebar and session management
- [x] Dark/Light mode toggle
- [x] Real-time streaming responses
- [x] Enhanced document processing (layout-aware, tables)
- [x] **5-level difficulty system** (Elementary to Expert)
- [x] **Content filtering and moderation**
- [x] **Multi-model image generation** (4-model fallback)
- [x] **Comprehensive explanations** (300-2000 words)
- [x] **Enhanced prompts** (300+ words per level)
- [x] **Document summaries** (1000-1500 words, exhaustive)
- [x] Clean image labels
- [x] Better error handling
- [x] Debug logging for troubleshooting
- [x] **Advanced PDF extraction** with layout analysis
- [x] **Table extraction** with formatting
- [x] **Smart semantic chunking** with topic awareness
- [x] **Enhanced text cleaning** and normalization
- [x] **Quality metrics** for documents

### Upcoming 🔮 (v2.1)
- [ ] Voice input (speech-to-text)
- [ ] Export to PDF/Word
- [ ] Multi-document Q&A
- [ ] Diagram annotations
- [ ] Video transcript analysis
- [ ] Collaborative sessions
- [ ] Mobile app

---

## 📊 Version History

### v2.3 - Multi-Provider & OCR Edition (October 2025)
**New Features**:
- 🚀 **Multi-Provider LLM Support**: Ollama, HuggingFace, Mistral AI, Google Gemini
- 🔄 **Automatic Fallback**: Primary + fallback provider configuration
- 🖼️ **OCR Support**: Tesseract integration for image-based PDFs (pytesseract + pdf2image)
- 📦 **Model Options**: TinyLlama (default), Llama2, Phi-3, and more
- 🎨 **Enhanced Image Generation**: 4-model fallback (SDXL → SD 2.1 → SD 1.5 → Pollinations)

**Technical Stack**:
- FastAPI 0.104.1 + Uvicorn 0.24.0 (async REST API)
- ChromaDB 0.4.18 with SQLite backend
- sentence-transformers 2.2.2 (all-MiniLM-L6-v2)
- PyMuPDF + pdfplumber + pytesseract (advanced document processing)
- LangChain RecursiveCharacterTextSplitter (semantic chunking)
- Vanilla JavaScript frontend with async streaming

### v2.0 - Enhanced Learning Edition (October 2025)
**Major Features**:
- 🎓 **5-Level Difficulty System**: Elementary to Expert with detailed specifications
- 🛡️ **Content Moderation**: Automatic filtering of inappropriate content
- 🎨 **Multi-Model Images**: 4-model fallback for reliable generation
- 📚 **Comprehensive Explanations**: 3-4x longer, more detailed responses
- 📖 **Enhanced Document Summaries**: 1000-1500 word exhaustive analysis

**Technical Improvements**:
- Increased MAX_TOKENS: 4096 → 8192
- Enhanced prompts: 300+ words per difficulty level
- Better error handling for empty documents
- Async streaming in frontend
- Debug logging throughout system

**New Documentation**:
- DIFFICULTY_LEVELS_GUIDE.md
- EXAMPLE_DIFFICULTY_COMPARISON.md
- CONTENT_FILTERING.md

### v1.0 - Foundation (Initial Release)
- Basic RAG pipeline
- Document processing
- LLM integration
- Simple UI
- Image generation

---

## 🎓 Academic Use

This system is ideal for:
- **Students**: Get explanations tailored to your level
- **Educators**: Generate teaching materials at different difficulty levels
- **Researchers**: Analyze documents and extract key information
- **Content Creators**: Produce educational content with AI assistance

**Citation**:
```bibtex
@software{visual_learning_assistant_2025,
  title = {Visual Learning Assistant: Multi-Level RAG System},
  author = {Your Name},
  year = {2025},
  version = {2.0},
  url = {https://github.com/yourusername/visual-learning-assistant}
}
```

---

**Built with ❤️ for Education**  
**Version**: 2.3 - Multi-Provider & OCR Edition  
**Last Updated**: October 23, 2025

---

## 🛠️ Technology Stack Summary

### Backend
- **Framework**: FastAPI 0.104.1, Uvicorn 0.24.0, Pydantic 2.5.2
- **LLM**: Ollama (TinyLlama/Llama2/Phi-3), HuggingFace, Mistral AI, Google Gemini
- **Embeddings**: sentence-transformers 2.2.2 (all-MiniLM-L6-v2)
- **Vector DB**: ChromaDB 0.4.18 (SQLite backend)
- **Document Processing**: PyMuPDF, pdfplumber, pytesseract, pdf2image, PyPDF2, python-docx
- **Text Splitting**: LangChain RecursiveCharacterTextSplitter
- **Image Generation**: HuggingFace SDXL/SD 2.1/SD 1.5, Pollinations.ai
- **Utilities**: Pillow 10.1.0, matplotlib 3.8.2, requests 2.31.0

### Frontend
- **Core**: Vanilla HTML5, CSS3 (Custom Properties), JavaScript (ES6+)
- **Features**: Async fetch API, Server-Sent Events, localStorage
- **UI**: ChatGPT-style interface, dark/light themes, responsive flexbox/grid
- **No Build Required**: No npm, webpack, or bundler needed

### Infrastructure
- **Storage**: Local filesystem, SQLite (ChromaDB)
- **Model Cache**: Ollama blobs directory (SHA256-based)
- **API Server**: ASGI with CORS middleware
- **Content Safety**: Custom regex-based filter (privacy-preserving)

### Upcoming 🚀
- [ ] Mobile-responsive design
- [ ] Quiz generation from content
- [ ] Progress tracking
- [ ] Multi-user support
- [ ] Advanced diagram types
- [ ] Integration with LMS platforms
- [ ] Multi-language document support
- [ ] Mathematical formula extraction

