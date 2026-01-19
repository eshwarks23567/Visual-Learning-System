import { Send, Paperclip, X, Loader2 } from 'lucide-react';
import { Button } from '../ui/button';
import { useRef } from 'react';

interface ChatInputProps {
  input: string;
  setInput: (value: string) => void;
  file: File | null;
  setFile: (file: File | null) => void;
  onSend: () => void;
  isLoading: boolean;
}

export function ChatInput({
  input,
  setInput,
  file,
  setFile,
  onSend,
  isLoading,
}: ChatInputProps) {
  const fileInputRef = useRef<HTMLInputElement>(null);

  const handleKeyPress = (e: React.KeyboardEvent) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      onSend();
    }
  };

  const handleFileSelect = (e: React.ChangeEvent<HTMLInputElement>) => {
    const selectedFile = e.target.files?.[0];
    if (selectedFile) {
      setFile(selectedFile);
    }
  };

  return (
    <div className="border-t border-border bg-background p-4 flex-shrink-0">
      <div className="max-w-3xl mx-auto">
        {file && (
          <div className="mb-2 flex items-center gap-2 px-3 py-2 bg-muted rounded-xl text-sm">
            <Paperclip className="w-4 h-4" />
            <span className="flex-1 truncate">{file.name}</span>
            <button
              onClick={() => setFile(null)}
              className="p-1 hover:bg-background rounded transition-colors"
            >
              <X className="w-4 h-4" />
            </button>
          </div>
        )}
        
        <div className="flex items-end gap-2">
          <input
            type="file"
            ref={fileInputRef}
            onChange={handleFileSelect}
            className="hidden"
            accept=".txt,.pdf,.docx,.md"
          />
          
          <Button
            variant="ghost"
            size="icon"
            className="flex-shrink-0 rounded-xl"
            onClick={() => fileInputRef.current?.click()}
            disabled={isLoading}
          >
            <Paperclip className="w-5 h-5" />
          </Button>

          <textarea
            value={input}
            onChange={(e) => setInput(e.target.value)}
            onKeyDown={handleKeyPress}
            placeholder="Ask a question..."
            rows={1}
            className="flex-1 resize-none bg-muted border-0 rounded-xl px-4 py-3 text-sm focus:outline-none focus:ring-2 focus:ring-accent min-h-[44px] max-h-[200px]"
            disabled={isLoading}
          />

          <Button
            onClick={onSend}
            disabled={(!input.trim() && !file) || isLoading}
            className="flex-shrink-0 rounded-xl bg-accent hover:bg-accent/90 text-accent-foreground"
            size="icon"
          >
            {isLoading ? (
              <Loader2 className="w-5 h-5 animate-spin" />
            ) : (
              <Send className="w-5 h-5" />
            )}
          </Button>
        </div>
      </div>
    </div>
  );
}
