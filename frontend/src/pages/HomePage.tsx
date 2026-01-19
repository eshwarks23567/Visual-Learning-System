import { useState, useEffect, useRef } from 'react';
import { useNavigate } from 'react-router-dom';
import { motion, useInView } from 'framer-motion';
import { 
  ArrowRight, 
  Sparkles, 
  Eye, 
  Brain, 
  BookOpen, 
  BarChart3, 
  Lightbulb,
  Sun,
  Moon,
  GraduationCap
} from 'lucide-react';
import { Button } from '../components/ui/button';

function AnimatedSection({ children, delay = 0 }: { children: React.ReactNode; delay?: number }) {
  const ref = useRef(null);
  const isInView = useInView(ref, { once: true, margin: "-100px" });

  return (
    <motion.div
      ref={ref}
      initial={{ opacity: 0, y: 50 }}
      animate={isInView ? { opacity: 1, y: 0 } : { opacity: 0, y: 50 }}
      transition={{ duration: 0.6, delay, ease: "easeOut" }}
    >
      {children}
    </motion.div>
  );
}

export default function HomePage() {
  const [darkMode, setDarkMode] = useState(false);
  const navigate = useNavigate();

  useEffect(() => {
    const savedDarkMode = localStorage.getItem('darkMode');
    if (savedDarkMode === 'true') {
      setDarkMode(true);
      document.documentElement.classList.add('dark');
    } else {
      document.documentElement.classList.remove('dark');
    }
  }, []);

  const toggleDarkMode = () => {
    const newDarkMode = !darkMode;
    setDarkMode(newDarkMode);
    if (newDarkMode) {
      document.documentElement.classList.add('dark');
      localStorage.setItem('darkMode', 'true');
    } else {
      document.documentElement.classList.remove('dark');
      localStorage.setItem('darkMode', 'false');
    }
  };

  const features = [
    {
      icon: Eye,
      title: 'Visual Explanations',
      description: 'Complex concepts transformed into intuitive diagrams and visualizations that make learning effortless.'
    },
    {
      icon: Brain,
      title: 'Adaptive Learning',
      description: 'Personalized difficulty levels from elementary to expert, adapting to your knowledge level.'
    },
    {
      icon: BookOpen,
      title: 'Multi-Subject Support',
      description: 'From mathematics to biology, physics to history - learn any subject with visual clarity.'
    },
    {
      icon: BarChart3,
      title: 'Progress Tracking',
      description: 'Keep track of your learning sessions and revisit concepts anytime you need a refresher.'
    },
  ];



  const scrollToSection = (id: string) => {
    const element = document.getElementById(id);
    if (element) {
      element.scrollIntoView({ behavior: 'smooth' });
    }
  };

  return (
    <div className="min-h-screen bg-background">
      {/* Navigation */}
      <nav className="fixed top-0 left-0 right-0 z-50 border-b border-border bg-background/80 backdrop-blur-xl">
        <div className="max-w-6xl mx-auto px-4 md:px-6">
          <div className="flex items-center justify-between h-16">
            <div className="flex items-center gap-2">
              <div className="w-8 h-8 rounded-xl bg-accent flex items-center justify-center">
                <GraduationCap className="w-5 h-5 text-accent-foreground" />
              </div>
              <span className="font-semibold text-foreground">LearnVisual</span>
            </div>

            <div className="hidden md:flex items-center gap-8">
              <button onClick={() => scrollToSection('features')} className="text-sm text-muted-foreground hover:text-foreground transition-colors">
                Features
              </button>
              <button onClick={() => scrollToSection('how-it-works')} className="text-sm text-muted-foreground hover:text-foreground transition-colors">
                How it works
              </button>
            </div>

            <div className="flex items-center gap-3">
              <Button
                variant="ghost"
                size="icon"
                className="rounded-xl"
                onClick={toggleDarkMode}
              >
                {darkMode ? (
                  <Sun className="w-5 h-5 text-yellow-500" />
                ) : (
                  <Moon className="w-5 h-5" />
                )}
              </Button>
              <Button onClick={() => navigate('/chat')} className="rounded-xl bg-primary text-primary-foreground hover:bg-primary/90">
                Start Learning
              </Button>
            </div>
          </div>
        </div>
      </nav>

      {/* Hero Section */}
      <section className="pt-32 pb-20 md:pt-40 md:pb-32 px-4 md:px-6">
        <div className="max-w-6xl mx-auto">
          <div className="flex flex-col items-center text-center">
            <AnimatedSection>
              <div className="inline-flex items-center gap-2 px-4 py-2 rounded-full bg-accent/10 text-accent mb-6">
                <Sparkles className="w-4 h-4" />
                <span className="text-sm font-medium">AI-Powered Visual Learning</span>
              </div>
            </AnimatedSection>

            <h1 className="text-4xl md:text-6xl lg:text-7xl font-bold text-foreground leading-tight text-balance max-w-4xl">
              <span className="inline-block animate-slide-up" style={{ animationDelay: '0ms' }}>Learn</span>{' '}
              <span className="inline-block animate-slide-up" style={{ animationDelay: '100ms' }}>complex</span>{' '}
              <span className="inline-block animate-slide-up" style={{ animationDelay: '200ms' }}>concepts</span>{' '}
              <span className="inline-block text-accent animate-slide-up" style={{ animationDelay: '300ms' }}>visually</span>
            </h1>

            <AnimatedSection delay={0.2}>
              <p className="mt-6 text-lg md:text-xl text-muted-foreground max-w-2xl text-pretty">
                Transform how you understand the world. Our AI assistant creates personalized 
                visual explanations that make learning intuitive and engaging.
              </p>
            </AnimatedSection>

            <AnimatedSection delay={0.3}>
              <div className="flex flex-col sm:flex-row items-center gap-4 mt-10">
              <Button onClick={() => navigate('/chat')} size="lg" className="rounded-xl h-12 px-8 bg-primary text-primary-foreground hover:bg-primary/90">
                Get Started Free
                <ArrowRight className="w-4 h-4 ml-2" />
              </Button>
              <Button onClick={() => scrollToSection('how-it-works')} size="lg" variant="outline" className="rounded-xl h-12 px-8 border-border text-foreground hover:bg-secondary bg-transparent">
                See How It Works
              </Button>
            </div>
            </AnimatedSection>
          </div>

          {/* Hero Visual */}
          <AnimatedSection delay={0.4}>
            <div className="mt-16 md:mt-20 relative">
            <div className="absolute inset-0 bg-gradient-to-t from-background via-transparent to-transparent z-10 pointer-events-none" />
            <div className="rounded-2xl border border-border bg-card p-4 md:p-6 shadow-2xl shadow-primary/5">
              <div className="flex items-center gap-2 mb-4">
                <div className="w-3 h-3 rounded-full bg-destructive/60" />
                <div className="w-3 h-3 rounded-full bg-yellow-500/60" />
                <div className="w-3 h-3 rounded-full bg-accent/60" />
              </div>
              <div className="space-y-4">
                {/* Mock chat interface */}
                <div className="flex gap-3">
                  <div className="w-8 h-8 rounded-xl bg-secondary flex items-center justify-center flex-shrink-0">
                    <span className="text-sm font-medium text-secondary-foreground">U</span>
                  </div>
                  <div className="bg-secondary rounded-2xl rounded-tl-none px-4 py-3 max-w-md">
                    <p className="text-sm text-secondary-foreground">Can you explain how photosynthesis works with a visual?</p>
                  </div>
                </div>
                <div className="flex gap-3">
                  <div className="w-8 h-8 rounded-xl bg-accent flex items-center justify-center flex-shrink-0">
                    <Lightbulb className="w-4 h-4 text-accent-foreground" />
                  </div>
                  <div className="bg-card border border-border rounded-2xl rounded-tl-none px-4 py-3 max-w-lg">
                    <p className="text-sm text-foreground mb-3">
                      Photosynthesis is the process by which plants convert light energy into chemical energy...
                    </p>
                    <div className="bg-secondary rounded-xl p-4 flex items-center justify-center min-h-[120px]">
                      <div className="flex items-center gap-4">
                        <div className="text-center">
                          <div className="w-12 h-12 rounded-full bg-yellow-500/20 flex items-center justify-center mb-2">
                            <Sun className="w-6 h-6 text-yellow-500" />
                          </div>
                          <span className="text-xs text-muted-foreground">Sunlight</span>
                        </div>
                        <ArrowRight className="w-4 h-4 text-muted-foreground" />
                        <div className="text-center">
                          <div className="w-12 h-12 rounded-full bg-accent/20 flex items-center justify-center mb-2">
                            <span className="text-lg">🌱</span>
                          </div>
                          <span className="text-xs text-muted-foreground">Plant</span>
                        </div>
                        <ArrowRight className="w-4 h-4 text-muted-foreground" />
                        <div className="text-center">
                          <div className="w-12 h-12 rounded-full bg-blue-500/20 flex items-center justify-center mb-2">
                            <span className="text-lg">O2</span>
                          </div>
                          <span className="text-xs text-muted-foreground">Oxygen</span>
                        </div>
                      </div>
                    </div>
                  </div>
                </div>
              </div>
            </div>
          </div>
          </AnimatedSection>
        </div>
      </section>



      {/* Features Section */}
      <section id="features" className="py-20 md:py-32 px-4 md:px-6">
        <div className="max-w-6xl mx-auto">
          <AnimatedSection>
            <div className="text-center mb-16">
              <h2 className="text-3xl md:text-4xl font-bold text-foreground">
                Everything you need to learn effectively
              </h2>
              <p className="mt-4 text-muted-foreground max-w-2xl mx-auto">
                Our AI-powered platform adapts to your learning style and provides 
                visual explanations that make complex concepts easy to understand.
              </p>
            </div>
          </AnimatedSection>

          <div className="grid md:grid-cols-2 gap-6">
            {features.map((feature, index) => (
              <AnimatedSection key={index} delay={index * 0.1}>
                <div 
                  className="group p-6 rounded-2xl border border-border bg-card hover:bg-secondary/50 transition-colors"
                >
                <div className="w-12 h-12 rounded-xl bg-accent/10 flex items-center justify-center mb-4 group-hover:bg-accent/20 transition-colors">
                  <feature.icon className="w-6 h-6 text-accent" />
                </div>
                <h3 className="text-lg font-semibold text-foreground mb-2">{feature.title}</h3>
                <p className="text-muted-foreground">{feature.description}</p>
              </div>              </AnimatedSection>            ))}
          </div>
        </div>
      </section>

      {/* How It Works Section */}
      <section id="how-it-works" className="py-20 md:py-32 px-4 md:px-6 bg-secondary/30 border-y border-border">
        <div className="max-w-6xl mx-auto">
          <AnimatedSection>
            <div className="text-center mb-16">
              <h2 className="text-3xl md:text-4xl font-bold text-foreground">
                How it works
              </h2>
              <p className="mt-4 text-muted-foreground max-w-2xl mx-auto">
                Start learning in three simple steps
              </p>
            </div>
          </AnimatedSection>

          <div className="grid md:grid-cols-3 gap-8">
            {[
              {
                step: '01',
                title: 'Ask a question',
                description: 'Type any concept you want to understand, from simple to complex topics.'
              },
              {
                step: '02',
                title: 'Get visual explanations',
                description: 'Our AI creates personalized diagrams and visuals tailored to your level.'
              },
              {
                step: '03',
                title: 'Learn and explore',
                description: 'Deepen your understanding with follow-up questions and related concepts.'
              }
            ].map((item, index) => (
              <AnimatedSection key={index} delay={index * 0.15}>
                <div className="relative">
                  <div className="text-7xl md:text-8xl font-bold text-accent/10 mb-4">{item.step}</div>
                  <h3 className="text-xl font-semibold text-foreground mb-3">{item.title}</h3>
                  <p className="text-muted-foreground leading-relaxed">{item.description}</p>
                </div>
              </AnimatedSection>
            ))}
          </div>
        </div>
      </section>

      {/* CTA Section */}
      <section className="py-20 md:py-32 px-4 md:px-6 bg-primary/5 border-t border-border">
        <AnimatedSection>
          <div className="max-w-3xl mx-auto text-center">
          <h2 className="text-3xl md:text-4xl font-bold text-foreground">
            Ready to transform how you learn?
          </h2>
          <p className="mt-4 text-lg text-muted-foreground">
            Join thousands of learners who are mastering complex concepts with visual explanations.
          </p>
          <Button onClick={() => navigate('/chat')} size="lg" className="mt-8 rounded-xl h-12 px-8 bg-primary text-primary-foreground hover:bg-primary/90">
            Start Learning for Free
            <ArrowRight className="w-4 h-4 ml-2" />
          </Button>
        </div>
        </AnimatedSection>
      </section>

      {/* Footer */}
      <footer className="py-8 px-4 md:px-6 border-t border-border">
        <div className="max-w-6xl mx-auto flex flex-col md:flex-row items-center justify-between gap-4">
          <div className="flex items-center gap-2">
            <div className="w-6 h-6 rounded-lg bg-accent flex items-center justify-center">
              <GraduationCap className="w-4 h-4 text-accent-foreground" />
            </div>
            <span className="text-sm text-muted-foreground">LearnVisual</span>
          </div>
          <div className="text-sm text-muted-foreground">
            Built with care for learners everywhere
          </div>
        </div>
      </footer>
    </div>
  );
}
