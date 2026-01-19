# Visual Learning Assistant - Modern React Frontend

A futuristic AI-powered learning assistant with animated UI components and real-time visualizations.

## Features

- 🎨 **React Bits Animations**: Dynamic Squares background and DecryptedText header
- 🌓 **Dark Mode Support**: Glassmorphic design with theme toggle
- 💬 **Chat Interface**: Session management with history sidebar
- 📊 **Visual Learning**: AI-generated diagrams and visualizations
- 📄 **Document Upload**: PDF processing with summarization
- 🎯 **Difficulty Levels**: Elementary to Expert explanations
- ✨ **Smooth Animations**: Framer Motion powered transitions

## Tech Stack

- React 18
- Tailwind CSS
- Framer Motion
- Lucide React (Icons)
- React Markdown
- Axios

## Setup & Installation

```bash
# Install dependencies
npm install

# Start development server
npm start
```

The app will open at [http://localhost:3000](http://localhost:3000)

## Backend Requirements

Ensure the backend API server is running at `http://localhost:8000`:

```bash
cd ../backend
python api_server.py
```

## Project Structure

```
frontend/
├── public/
│   └── index.html
├── src/
│   ├── components/
│   │   ├── ui/
│   │   │   ├── Squares.jsx          # Animated grid background
│   │   │   └── DecryptedText.jsx    # Hacker-style text animation
│   │   ├── Sidebar.jsx              # Chat history & navigation
│   │   └── MessageBubble.jsx        # Message display with markdown
│   ├── App.js                       # Main application logic
│   ├── index.js                     # React entry point
│   └── index.css                    # Global styles & Tailwind
├── tailwind.config.js
├── postcss.config.js
└── package.json
```

## Key Components

### Squares (React Bits)
Animated grid background that responds to mouse movement with configurable direction and speed.

### DecryptedText (React Bits)
Scrambling text effect that "decrypts" on render, giving a futuristic feel to headings.

### Sidebar
Glassmorphic sidebar with session management, responsive design for mobile.

### MessageBubble
Renders user and AI messages with markdown support and embedded visualizations.

## Configuration

- **API Endpoint**: Change `baseURL` in App.js if backend runs elsewhere
- **Dark Mode**: Enabled by default, toggle with sun/moon icon
- **Difficulty Levels**: elementary, high_school, undergraduate, expert

## Build for Production

```bash
npm run build
```

This creates an optimized production build in the `build/` directory.

## Troubleshooting

- **CORS Errors**: Ensure backend allows `http://localhost:3000` origin
- **Missing Visualizations**: Check backend uploads and visualizations directories
- **Styling Issues**: Verify Tailwind config and PostCSS setup

---

Built with ❤️ using React Bits components and modern web technologies.
