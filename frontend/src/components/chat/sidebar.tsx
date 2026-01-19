import { Plus, MessageSquare, Trash2, X, Sparkles } from "lucide-react"
import { Button } from "../ui/button"
import { cn } from "../../lib/utils"
import { useNavigate } from "react-router-dom"

interface Message {
  role: "user" | "assistant"
  content: string
  visualization?: string
}

interface Session {
  id: string
  title: string
  messages: Message[]
  updatedAt: string
}

interface SidebarProps {
  sessions: Session[]
  currentSessionId: string | null
  onNewChat: () => void
  onSwitchChat: (id: string) => void
  onDeleteChat: (id: string) => void
  onBrandClick: () => void
  isOpen: boolean
  toggleSidebar: () => void
}

export function Sidebar({
  sessions,
  currentSessionId,
  onNewChat,
  onSwitchChat,
  onDeleteChat,
  onBrandClick,
  isOpen,
  toggleSidebar,
}: SidebarProps) {
  const navigate = useNavigate();

  const handleBrandClick = () => {
    navigate('/');
  };

  return (
    <>
      {/* Mobile overlay */}
      {isOpen && (
        <div
          className="fixed inset-0 bg-foreground/20 backdrop-blur-sm z-40 md:hidden"
          onClick={toggleSidebar}
        />
      )}

      {/* Sidebar */}
      <aside
        className={cn(
          "fixed md:relative z-50 h-full w-72 bg-sidebar border-r border-sidebar-border flex flex-col transition-transform duration-300 ease-in-out",
          isOpen ? "translate-x-0" : "-translate-x-full md:translate-x-0 md:w-0 md:opacity-0 md:overflow-hidden"
        )}
      >
        <div className="flex flex-col h-full p-4">
          {/* Header */}
          <div className="flex items-center justify-between mb-6">
            <button 
              onClick={handleBrandClick}
              className="flex items-center gap-2 hover:opacity-80 transition-opacity"
            >
              <div className="w-8 h-8 rounded-lg bg-accent flex items-center justify-center">
                <Sparkles className="w-4 h-4 text-accent-foreground" />
              </div>
              <span className="font-semibold text-sidebar-foreground text-sm tracking-tight">
                Learn AI
              </span>
            </button>
            <Button
              variant="ghost"
              size="icon"
              className="md:hidden text-sidebar-foreground hover:bg-sidebar-accent"
              onClick={toggleSidebar}
            >
              <X className="w-5 h-5" />
            </Button>
          </div>

          {/* New Chat Button */}
          <Button
            onClick={onNewChat}
            className="w-full justify-start gap-2 mb-4 bg-primary text-primary-foreground hover:bg-primary/90 rounded-xl h-11 font-medium"
          >
            <Plus className="w-4 h-4" />
            New conversation
          </Button>

          {/* History Label */}
          <div className="text-xs font-medium text-muted-foreground uppercase tracking-wider mb-3 px-1">
            History
          </div>

          {/* Sessions List */}
          <div className="flex-1 overflow-y-auto custom-scrollbar space-y-1 -mx-2 px-2">
            {sessions.length === 0 ? (
              <div className="text-sm text-muted-foreground text-center py-8 px-4">
                No conversations yet. Start a new chat to begin learning!
              </div>
            ) : (
              sessions.map((session) => (
                <div
                  key={session.id}
                  onClick={() => onSwitchChat(session.id)}
                  className={cn(
                    "group flex items-center justify-between p-3 rounded-xl cursor-pointer transition-all duration-200",
                    session.id === currentSessionId
                      ? "bg-sidebar-accent text-sidebar-accent-foreground"
                      : "hover:bg-sidebar-accent/50 text-sidebar-foreground/70"
                  )}
                >
                  <div className="flex items-center gap-3 overflow-hidden min-w-0">
                    <MessageSquare
                      className={cn(
                        "w-4 h-4 flex-shrink-0",
                        session.id === currentSessionId
                          ? "text-accent"
                          : "text-muted-foreground"
                      )}
                    />
                    <span className="truncate text-sm">
                      {session.title || "New Conversation"}
                    </span>
                  </div>
                  <button
                    onClick={(e) => {
                      e.stopPropagation()
                      onDeleteChat(session.id)
                    }}
                    className="opacity-0 group-hover:opacity-100 p-1.5 hover:bg-destructive/10 hover:text-destructive rounded-lg transition-all flex-shrink-0"
                  >
                    <Trash2 className="w-3.5 h-3.5" />
                  </button>
                </div>
              ))
            )}
          </div>

          {/* Footer */}
          <div className="pt-4 mt-auto border-t border-sidebar-border">
            <div className="text-xs text-muted-foreground text-center">
              Visual Learning Assistant
            </div>
          </div>
        </div>
      </aside>
    </>
  )
}
