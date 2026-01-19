import { useState, useEffect, useRef } from 'react';
import axios from 'axios';
import { Menu, Sun, Moon, GraduationCap } from 'lucide-react';
import { Button } from '../components/ui/button';
import { Sidebar } from '../components/chat/sidebar';
import { MessageBubble, TypingIndicator } from '../components/chat/message-bubble';
import { ChatInput } from '../components/chat/chat-input';
import { EmptyState } from '../components/chat/empty-state';
import {
  Select,
  SelectContent,
  SelectItem,
  SelectTrigger,
  SelectValue,
} from '../components/ui/select';

interface Message {
  role: 'user' | 'assistant';
  content: string;
  visualization?: string;
}

interface Session {
  id: string;
  title: string;
  messages: Message[];
  updatedAt: string;
}

const api = axios.create({ baseURL: 'http://localhost:8000' });

async function askQuestion(
  question: string,
  difficulty: string,
  sessionId: string | null,
  history: Message[]
): Promise<{ explanation: string; visualization?: string }> {
  try {
    const response = await api.post('/query', {
      question,
      difficulty_level: difficulty,
      language: 'en',
      create_visualization: true,
      session_id: sessionId,
      conversation_history: history.slice(-6).map(m => ({ role: m.role, content: m.content })),
    });
    return {
      explanation: response.data.explanation,
      visualization: response.data.visualization,
    };
  } catch (error) {
    console.error(error);
    throw error;
  }
}

export default function ChatPage() {
  const [isSidebarOpen, setIsSidebarOpen] = useState(false);
  const [darkMode, setDarkMode] = useState(false);
  const [input, setInput] = useState('');
  const [file, setFile] = useState<File | null>(null);
  const [isLoading, setIsLoading] = useState(false);
  const [sessions, setSessions] = useState<Session[]>([]);
  const [currentSessionId, setCurrentSessionId] = useState<string | null>(null);
  const [messages, setMessages] = useState<Message[]>([]);
  const [difficulty, setDifficulty] = useState('undergraduate');

  const messagesEndRef = useRef<HTMLDivElement>(null);

  const createNewSession = () => {
    const newSession: Session = {
      id: Date.now().toString(),
      title: 'New Chat',
      messages: [],
      updatedAt: new Date().toISOString(),
    };
    setSessions((prev) => [newSession, ...prev]);
    setCurrentSessionId(newSession.id);
    setMessages([]);
    if (window.innerWidth < 768) setIsSidebarOpen(false);
  };

  useEffect(() => {
    const savedDarkMode = localStorage.getItem('darkMode');
    if (savedDarkMode === 'true') {
      setDarkMode(true);
      document.documentElement.classList.add('dark');
    } else {
      document.documentElement.classList.remove('dark');
    }

    const savedSessions = localStorage.getItem('chatSessions');
    if (savedSessions) {
      const parsed = JSON.parse(savedSessions);
      setSessions(parsed);
      if (parsed.length > 0) {
        setCurrentSessionId(parsed[0].id);
        setMessages(parsed[0].messages);
      } else {
        createNewSession();
      }
    } else {
      createNewSession();
    }

    const handleResize = () => {
      setIsSidebarOpen(window.innerWidth >= 768);
    };
    handleResize();
    window.addEventListener('resize', handleResize);
    return () => window.removeEventListener('resize', handleResize);
  }, []);

  useEffect(() => {
    if (sessions.length > 0) {
      localStorage.setItem('chatSessions', JSON.stringify(sessions));
    }
  }, [sessions]);

  useEffect(() => {
    if (darkMode) {
      document.documentElement.classList.add('dark');
      localStorage.setItem('darkMode', 'true');
    } else {
      document.documentElement.classList.remove('dark');
      localStorage.setItem('darkMode', 'false');
    }
  }, [darkMode]);

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages]);

  const updateCurrentSession = (newMessages: Message[], titleUpdate?: string) => {
    setMessages(newMessages);
    setSessions((prev) =>
      prev.map((session) => {
        if (session.id === currentSessionId) {
          return {
            ...session,
            messages: newMessages,
            title: titleUpdate || session.title,
            updatedAt: new Date().toISOString(),
          };
        }
        return session;
      })
    );
  };

  const handleSwitchChat = (id: string) => {
    const session = sessions.find((s) => s.id === id);
    if (session) {
      setCurrentSessionId(id);
      setMessages(session.messages);
      if (window.innerWidth < 768) setIsSidebarOpen(false);
    }
  };

  const handleDeleteChat = (id: string) => {
    const newSessions = sessions.filter((s) => s.id !== id);
    setSessions(newSessions);
    if (currentSessionId === id) {
      if (newSessions.length > 0) {
        handleSwitchChat(newSessions[0].id);
      } else {
        createNewSession();
      }
    }
  };

  const handleSend = async () => {
    if ((!input.trim() && !file) || isLoading) return;

    setIsLoading(true);
    const userContent = input || `Uploaded: ${file?.name}`;
    const userMsg: Message = { role: 'user', content: userContent };
    const updatedMessages = [...messages, userMsg];

    let newTitle: string | undefined;
    if (messages.length === 0) {
      newTitle = input.substring(0, 40) || 'File Upload';
    }

    updateCurrentSession(updatedMessages, newTitle);
    setInput('');
    setFile(null);

    try {
      if (file) {
        const formData = new FormData();
        formData.append('file', file);
        const uploadResponse = await api.post('/summarize/document', formData);
        const botMsg: Message = {
          role: 'assistant',
          content: uploadResponse.data.summary || 'File processed successfully.',
        };
        updateCurrentSession([...updatedMessages, botMsg]);
      } else {
        const response = await askQuestion(userContent, difficulty, currentSessionId, messages);
        const botMsg: Message = {
          role: 'assistant',
          content: response.explanation,
          visualization: response.visualization,
        };
        updateCurrentSession([...updatedMessages, botMsg]);
      }
    } catch (error) {
      console.error(error);
      const errorMsg: Message = {
        role: 'assistant',
        content: 'I apologize, but I encountered an error. Please try again.',
      };
      updateCurrentSession([...updatedMessages, errorMsg]);
    } finally {
      setIsLoading(false);
    }
  };

  const handleSuggestionClick = (text: string) => {
    setInput(text);
  };

  const handleBrandClick = () => {
    createNewSession();
  };

  return (
    <div className="flex h-screen overflow-hidden bg-background">
      <Sidebar
        sessions={sessions}
        currentSessionId={currentSessionId}
        onNewChat={createNewSession}
        onSwitchChat={handleSwitchChat}
        onDeleteChat={handleDeleteChat}
        onBrandClick={handleBrandClick}
        isOpen={isSidebarOpen}
        toggleSidebar={() => setIsSidebarOpen(!isSidebarOpen)}
      />

      <div className="flex-1 flex flex-col h-full min-w-0">
        <header className="h-16 border-b border-border bg-background/80 backdrop-blur-xl flex items-center justify-between px-4 md:px-6 flex-shrink-0">
          <div className="flex items-center gap-3 min-w-0">
            <Button
              variant="ghost"
              size="icon"
              className="flex-shrink-0 rounded-xl"
              onClick={() => setIsSidebarOpen(!isSidebarOpen)}
            >
              <Menu className="w-5 h-5" />
            </Button>
            <div className="flex items-center gap-2 min-w-0">
              <GraduationCap className="w-5 h-5 text-accent flex-shrink-0" />
              <h1 className="font-semibold text-foreground truncate">
                Visual Learning Assistant
              </h1>
            </div>
          </div>

          <div className="flex items-center gap-2 md:gap-3 flex-shrink-0">
            <Select value={difficulty} onValueChange={setDifficulty}>
              <SelectTrigger className="w-[130px] md:w-[150px] h-9 rounded-xl border-border bg-card text-sm">
                <SelectValue placeholder="Difficulty" />
              </SelectTrigger>
              <SelectContent>
                <SelectItem value="elementary">Elementary</SelectItem>
                <SelectItem value="high_school">High School</SelectItem>
                <SelectItem value="undergraduate">Undergraduate</SelectItem>
                <SelectItem value="expert">Expert</SelectItem>
              </SelectContent>
            </Select>

            <Button
              variant="ghost"
              size="icon"
              className="rounded-xl"
              onClick={() => setDarkMode(!darkMode)}
            >
              {darkMode ? (
                <Sun className="w-5 h-5 text-yellow-500" />
              ) : (
                <Moon className="w-5 h-5 text-foreground" />
              )}
            </Button>
          </div>
        </header>

        <div className="flex-1 overflow-y-auto custom-scrollbar">
          {messages.length === 0 ? (
            <EmptyState onSuggestionClick={handleSuggestionClick} />
          ) : (
            <div className="max-w-3xl mx-auto p-4 md:p-6">
              {messages.map((msg, idx) => (
                <MessageBubble key={idx} {...msg} />
              ))}
              {isLoading && <TypingIndicator />}
              <div ref={messagesEndRef} />
            </div>
          )}
        </div>

        <ChatInput
          input={input}
          setInput={setInput}
          file={file}
          setFile={setFile}
          onSend={handleSend}
          isLoading={isLoading}
        />
      </div>
    </div>
  );
}
