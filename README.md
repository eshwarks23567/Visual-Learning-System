# Visual Learning Assistant 🎓✨

A modern AI-powered educational platform that transforms complex concepts into intuitive visual explanations. Built with React, TypeScript, Python FastAPI, and local LLM support.

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Python](https://img.shields.io/badge/python-3.11+-blue.svg)
![React](https://img.shields.io/badge/react-18.2-blue.svg)
![TypeScript](https://img.shields.io/badge/typescript-5.9-blue.svg)

## ✨ Features

### 🎨 Modern UI/UX
- **Professional Landing Page**: Animated hero section with scroll-triggered reveals
- **Dark/Light Mode**: Persistent theme switching with smooth transitions
- **Responsive Design**: Works seamlessly on desktop, tablet, and mobile
- **Split Text Animation**: Eye-catching word-by-word animations
- **Smooth Scrolling**: Beautiful transitions between sections

### 🧠 AI-Powered Learning
- **Local LLM Support**: Runs 100% offline using Ollama with TinyLlama
- **Visual Explanations**: AI-generated diagrams via Pollinations API
- **Adaptive Difficulty**: Choose from elementary to expert levels
- **RAG Pipeline**: Document upload and intelligent Q&A
- **Conversation History**: Session management with localStorage

### 🔒 Privacy & Security
- **Local Processing**: All LLM queries run on your machine
- **Content Filtering**: Built-in moderation for safe learning
- **No Data Collection**: Your conversations stay private

## 🚀 Quick Start

### Prerequisites
- **Node.js** 16+ and npm
- **Python** 3.11+
- **Ollama** ([Download here](https://ollama.ai))
- **Git**

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/eshwarks23567/Visual-Learning-System.git
cd Visual-Learning-System
```

2. **Install Ollama and TinyLlama**
```bash
# Download and install Ollama from https://ollama.ai
# Then pull TinyLlama model
ollama pull tinyllama
```

3. **Backend Setup**
```bash
cd backend
pip install -r requirements.txt

# Copy environment template and configure
cp .env.example .env
# Edit .env file with your API keys (optional for advanced features)
```

4. **Frontend Setup**
```bash
cd ../frontend
npm install
```

### Running the Application

**Option 1: Use the batch script (Windows)**
```bash
# From project root
START_SERVERS.bat
```

**Option 2: Manual start**

```bash
# Terminal 1 - Backend
cd backend
python api_server.py

# Terminal 2 - Frontend
cd frontend
npm start
```

**Access the application:**
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs

## 📁 Project Structure

```
Visual-Learning-System/
├── frontend/                 # React TypeScript application
│   ├── src/
│   │   ├── components/      # Reusable UI components
│   │   │   ├── chat/        # Chat interface components
│   │   │   └── ui/          # shadcn-ui components
│   │   ├── pages/           # Route pages
│   │   │   ├── HomePage.tsx # Landing page
│   │   │   └── ChatPage.tsx # Chat interface
│   │   ├── lib/             # Utilities
│   │   └── index.css        # Tailwind CSS
│   └── package.json
├── backend/                  # Python FastAPI server
│   ├── api_server.py        # Main API endpoints
│   ├── llm_generator.py     # LLM integration
│   ├── ai_image_generator.py # Image generation
│   ├── rag_pipeline.py      # RAG implementation
│   ├── embedding_storage.py # Vector database
│   └── requirements.txt
├── .gitignore
└── README.md
```

## 🛠️ Technology Stack

### Frontend
- **React 18.2** - UI framework
- **TypeScript 5.9** - Type safety
- **Tailwind CSS v4** - Styling with OKLCH colors
- **shadcn-ui** - Component library
- **Framer Motion** - Animations
- **React Router** - Navigation
- **Lucide React** - Icons

### Backend
- **Python 3.11+** - Runtime
- **FastAPI** - Web framework
- **Ollama** - Local LLM runtime
- **ChromaDB** - Vector database
- **Sentence Transformers** - Embeddings
- **Pollinations AI** - Image generation
- **PyPDF2, python-docx** - Document processing

## 🎯 Key Features Explained

### 1. Local LLM with Ollama
Runs completely offline using TinyLlama (637MB). Optional models:
- **gemma3:1b** (815MB) - Better quality
- **phi3:mini** (2.2GB) - Microsoft optimized
- **llama2** (3.8GB) - Most capable

### 2. Visual Generation
Integrated with Pollinations AI for educational diagrams:
- Concept maps
- Process flows
- Scientific visualizations

### 3. RAG Pipeline
Upload documents and ask questions:
- PDF, DOCX, TXT, MD support
- Automatic text extraction
- Vector search with ChromaDB
- Context-aware answers

### 4. Adaptive Learning
Five difficulty levels:
- **Elementary** - Simple analogies
- **High School** - Real-world examples
- **Undergraduate** - Technical depth
- **Graduate** - Advanced concepts
- **Expert** - Research-level detail

## 🔧 Configuration

### Environment Variables (.env)

```env
# LLM Provider (ollama, gemini, huggingface)
LLM_PROVIDER=ollama
LLM_MODEL=tinyllama
OLLAMA_BASE_URL=http://localhost:11434

# Optional: Alternative providers
GEMINI_API_KEY=your_gemini_key_here
HUGGINGFACE_API_KEY=your_hf_key_here
```

### Ollama Models

```bash
# List installed models
ollama list

# Install additional models
ollama pull gemma3:1b
ollama pull phi3:mini
ollama pull llama2
```

## 🎨 Customization

### Theme Colors
Edit `frontend/src/index.css` to customize OKLCH color values:

```css
:root {
  --background: oklch(0.98 0.005 250);
  --foreground: oklch(0.15 0 0);
  --accent: oklch(0.65 0.12 160);
  /* ... more colors */
}
```

### Landing Page Content
Modify `frontend/src/pages/HomePage.tsx` to update:
- Hero text
- Features section
- How it works steps

## 📝 API Documentation

Once the backend is running, visit http://localhost:8000/docs for interactive API documentation.

### Key Endpoints

- `POST /query` - Ask questions with conversation context
- `POST /summarize/document` - Upload and summarize documents
- `POST /upload/document` - Add documents to knowledge base
- `GET /visualization/{filename}` - Retrieve generated images

## 🐛 Troubleshooting

### Port Already in Use
```bash
# Kill process on port 8000 (backend)
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Kill process on port 3000 (frontend)
netstat -ano | findstr :3000
taskkill /PID <PID> /F
```

### Ollama Not Running
```bash
# Start Ollama service
ollama serve

# In another terminal, verify
ollama list
```

### ChromaDB Errors
```bash
# Delete corrupted database
cd backend
rm -r vector_db/
# Will be recreated on next API call
```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- [Ollama](https://ollama.ai) - Local LLM runtime
- [Pollinations AI](https://pollinations.ai) - Image generation
- [shadcn-ui](https://ui.shadcn.com) - UI components
- [Tailwind CSS](https://tailwindcss.com) - Styling
- [FastAPI](https://fastapi.tiangolo.com) - Backend framework
- [ChromaDB](https://www.trychroma.com) - Vector database

## 📧 Contact

For questions or suggestions, please open an issue on GitHub.

---

**Built with ❤️ for learners everywhere**

