import { Bot, User } from 'lucide-react';
import ReactMarkdown from 'react-markdown';

interface MessageBubbleProps {
  role: 'user' | 'assistant';
  content: string;
  visualization?: string;
}

export function MessageBubble({ role, content, visualization }: MessageBubbleProps) {
  const isUser = role === 'user';

  return (
    <div className={`flex gap-3 md:gap-4 mb-6 ${isUser ? 'justify-end' : ''}`}>
      {!isUser && (
        <div className="flex-shrink-0 w-8 h-8 rounded-full bg-accent flex items-center justify-center">
          <Bot className="w-5 h-5 text-accent-foreground" />
        </div>
      )}
      
      <div className={`flex-1 max-w-[85%] md:max-w-[75%] ${isUser ? 'flex flex-col items-end' : ''}`}>
        <div
          className={`rounded-2xl px-4 py-3 ${
            isUser
              ? 'bg-accent text-accent-foreground'
              : 'bg-muted text-foreground'
          }`}
        >
          {isUser ? (
            <p className="text-sm md:text-base whitespace-pre-wrap">{content}</p>
          ) : (
            <div className="prose prose-sm md:prose-base dark:prose-invert max-w-none">
              <ReactMarkdown>{content}</ReactMarkdown>
            </div>
          )}
        </div>
        
        {visualization && (
          <div className="mt-3 rounded-xl overflow-hidden border border-border">
            <img 
              src={visualization.startsWith('data:') || visualization.startsWith('http') 
                ? visualization 
                : `http://localhost:8000/${visualization}`}
              alt="Visualization"
              className="w-full"
              onError={(e) => {
                console.error('Image failed to load:', visualization);
                e.currentTarget.style.display = 'none';
              }}
            />
          </div>
        )}
      </div>

      {isUser && (
        <div className="flex-shrink-0 w-8 h-8 rounded-full bg-primary flex items-center justify-center">
          <User className="w-5 h-5 text-primary-foreground" />
        </div>
      )}
    </div>
  );
}

export function TypingIndicator() {
  return (
    <div className="flex gap-3 md:gap-4 mb-6">
      <div className="flex-shrink-0 w-8 h-8 rounded-full bg-accent flex items-center justify-center">
        <Bot className="w-5 h-5 text-accent-foreground" />
      </div>
      <div className="flex-1 max-w-[85%] md:max-w-[75%]">
        <div className="bg-muted rounded-2xl px-4 py-3">
          <div className="flex gap-1">
            <div className="w-2 h-2 rounded-full bg-foreground/40 animate-typing-dot" style={{ animationDelay: '0ms' }}></div>
            <div className="w-2 h-2 rounded-full bg-foreground/40 animate-typing-dot" style={{ animationDelay: '150ms' }}></div>
            <div className="w-2 h-2 rounded-full bg-foreground/40 animate-typing-dot" style={{ animationDelay: '300ms' }}></div>
          </div>
        </div>
      </div>
    </div>
  );
}
