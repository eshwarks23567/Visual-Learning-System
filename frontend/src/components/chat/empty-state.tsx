import { Lightbulb, BookOpen, Code, FlaskConical } from 'lucide-react';

interface EmptyStateProps {
  onSuggestionClick: (text: string) => void;
}

const suggestions = [
  {
    icon: Lightbulb,
    text: 'Explain quantum entanglement in simple terms',
    color: 'text-yellow-500',
  },
  {
    icon: BookOpen,
    text: 'How does photosynthesis work?',
    color: 'text-green-500',
  },
  {
    icon: Code,
    text: 'What is recursion in programming?',
    color: 'text-blue-500',
  },
  {
    icon: FlaskConical,
    text: 'Explain the water cycle',
    color: 'text-cyan-500',
  },
];

export function EmptyState({ onSuggestionClick }: EmptyStateProps) {
  return (
    <div className="flex-1 flex items-center justify-center p-4">
      <div className="max-w-2xl w-full text-center space-y-8">
        <div>
          <h2 className="text-3xl md:text-4xl font-bold text-foreground mb-3">
            What can I help you learn today?
          </h2>
          <p className="text-muted-foreground text-sm md:text-base">
            Ask any question and I'll provide clear explanations with visualizations
          </p>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 gap-3 mt-8">
          {suggestions.map((suggestion, idx) => {
            const Icon = suggestion.icon;
            return (
              <button
                key={idx}
                onClick={() => onSuggestionClick(suggestion.text)}
                className="flex items-start gap-3 p-4 bg-card hover:bg-muted border border-border rounded-xl text-left transition-colors group"
              >
                <Icon className={`w-5 h-5 mt-0.5 ${suggestion.color} flex-shrink-0`} />
                <span className="text-sm text-foreground group-hover:text-accent-foreground">
                  {suggestion.text}
                </span>
              </button>
            );
          })}
        </div>
      </div>
    </div>
  );
}
