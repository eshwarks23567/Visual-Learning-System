from typing import Dict, List, Any, Optional
import os
import sys
import json
from pathlib import Path
import requests
import google.generativeai as genai

from config import LLM_PROVIDER, LLM_MODEL, OPENAI_API_KEY, ANTHROPIC_API_KEY, MAX_TOKENS, TEMPERATURE


class LLMGenerator:
    """Handles natural language explanation generation using LLMs (FREE and Paid options) with fallback support"""
    
    def __init__(self, provider: str = None):
        self.provider = provider or LLM_PROVIDER
        self.model = LLM_MODEL
        
        # Setup fallback provider
        self.fallback_provider = os.getenv("FALLBACK_LLM_PROVIDER", "ollama")
        self.fallback_model = os.getenv("FALLBACK_LLM_MODEL", "tinyllama")
        
        if self.provider == "ollama":
            # FREE: Local Ollama - No API key needed!
            self.base_url = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
            print(f"✅ Primary: FREE Ollama local model: {self.model}")
            
        elif self.provider == "huggingface":
            # FREE TIER: HuggingFace Inference API
            self.hf_token = os.getenv("HUGGINGFACE_API_KEY", "")
            if not self.hf_token:
                print("⚠️  No HUGGINGFACE_API_KEY found. Using public endpoint (may be rate-limited)")
            self.api_url = f"https://api-inference.huggingface.co/models/{self.model}"
            print(f"✅ Primary: FREE HuggingFace model: {self.model}")
            print(f"🔄 Fallback: {self.fallback_provider}/{self.fallback_model}")
        
        elif self.provider == "gemini":
            # Google Gemini API
            self.gemini_api_key = os.getenv("GEMINI_API_KEY", "")
            if not self.gemini_api_key:
                raise ValueError("GEMINI_API_KEY not found in environment variables")
            genai.configure(api_key=self.gemini_api_key)
            self.gemini_model = genai.GenerativeModel(self.model)
            print(f"✅ Primary: Google Gemini model: {self.model}")
            
        else:
            raise ValueError(
                f"Unsupported LLM provider: {self.provider}\n"
                f"Supported options:\n"
                f"  - 'ollama' (local, completely free, private)\n"
                f"  - 'huggingface' (cloud, free tier available)\n"
                f"  - 'gemini' (Google Gemini, requires API key)\n"
                f"\nSet LLM_PROVIDER in your .env file"
            )
        
        # Setup Ollama for fallback (if not already primary)
        if self.provider != "ollama" and self.fallback_provider == "ollama":
            self.fallback_base_url = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
    
    def generate_explanation(
        self,
        query: str,
        context: List[str],
        difficulty_level: str = "undergraduate",
        language: str = "en",
        conversation_history: List[dict] = None
    ) -> Dict[str, any]:
        """Generate educational explanation based on query and context with conversation awareness and fallback support"""
        
        system_prompt = self._create_system_prompt(difficulty_level, language)
        user_prompt = self._create_user_prompt(query, context, conversation_history)
        
        response = None
        used_fallback = False
        
        # Try primary provider
        try:
            if self.provider == "ollama":
                response = self._generate_ollama(system_prompt, user_prompt)
            elif self.provider == "huggingface":
                response = self._generate_huggingface(system_prompt, user_prompt)
            elif self.provider == "gemini":
                response = self._generate_gemini(system_prompt, user_prompt)
            else:
                response = "Error: Unsupported provider. Use 'ollama', 'huggingface', or 'gemini'"
            
            # Check if response indicates a real error (more specific detection)
            # Only trigger fallback for actual API errors, not content containing these words
            if response and len(response) < 100:  # Short responses might be errors
                response_lower = response.lower()
                error_indicators = [
                    "❌ error:",
                    "api error",
                    "connection error",
                    "authentication error",
                    "rate limit",
                    "model is loading"
                ]
                if any(indicator in response_lower for indicator in error_indicators):
                    print(f"⚠️  Primary provider issue detected, trying fallback...")
                    raise Exception("Primary provider returned error")
                
        except Exception as e:
            print(f"⚠️  Primary provider ({self.provider}) failed: {str(e)}")
            
            # Try fallback
            if self.fallback_provider and self.fallback_provider != self.provider:
                print(f"🔄 Switching to fallback: {self.fallback_provider}/{self.fallback_model}")
                try:
                    if self.fallback_provider == "ollama":
                        response = self._generate_ollama_fallback(system_prompt, user_prompt)
                        used_fallback = True
                    else:
                        response = f"Error: Fallback to {self.fallback_provider} not implemented"
                except Exception as fallback_error:
                    print(f"❌ Fallback also failed: {str(fallback_error)}")
                    response = "Error: Both primary and fallback providers failed. Please check your configuration."
            else:
                response = f"Error: {str(e)}"
        
        # Clean the response - remove echoed system prompt if present
        if response:
            response = self._clean_response(response, system_prompt, difficulty_level)
        
        # Debug: Show cleaned response length
        print(f"📝 Response cleaned: {len(response)} characters")
        if used_fallback:
            print(f"🔄 Used fallback provider: {self.fallback_provider}")
        
        return {
            "explanation": response,
            "difficulty_level": difficulty_level,
            "language": language,
            "sources_used": len(context)
        }
    
    def _create_system_prompt(self, difficulty_level: str, language: str) -> str:
        """Create system prompt based on difficulty and language"""
        
        difficulty_descriptions = {
            "elementary": "Explain simply using easy words. Organize with section headings like: **Introduction**, **Main Points**, **Examples**, **Conclusion**. Write 3-4 paragraphs.",

            "high_school": "Explain clearly with examples. Define technical terms. Use section headings: **Introduction**, **How It Works**, **Key Concepts**, **Examples**, **Conclusion**. Write 4-5 paragraphs.",

            "undergraduate": "College level explanation. Use technical terms and explain them clearly. Structure with clear headings: **Introduction**, **Core Principles**, **Mechanism/Process**, **Key Concepts**, **Applications**, **Conclusion**. Write 5-6 detailed paragraphs.",

            "graduate": "Advanced technical explanation with detailed theory. Include mathematical/scientific principles. Use headings: **Introduction**, **Theoretical Framework**, **Detailed Mechanism**, **Mathematical Formulation** (if applicable), **Advanced Concepts**, **Research Applications**, **Conclusion**. Write 6-8 comprehensive paragraphs.",

            "expert": "Expert-level precision with full technical depth. Include cutting-edge research and complex details. Use headings: **Introduction**, **Theoretical Foundation**, **Detailed Analysis**, **Mathematical Framework**, **Current Research**, **Future Directions**, **Conclusion**. Write 8-10 thorough paragraphs."
        }
        
        # Map language codes to full names
        language_names = {
            "en": "English",
            "es": "Spanish",
            "fr": "French",
            "de": "German",
            "zh": "Chinese",
            "ja": "Japanese",
            "hi": "Hindi",
            "ar": "Arabic"
        }
        
        language_name = language_names.get(language, "English")
        
        # Enhanced prompt with section heading requirements
        prompt = f"""You are a helpful teacher. {difficulty_descriptions.get(difficulty_level, 'Explain clearly.')}

IMPORTANT: Always organize your response with clear section headings using **bold** formatting. Answer directly with facts. Do NOT invent conversations or dialogues."""
        
        return prompt
    
    def _clean_response(self, response: str, system_prompt: str, difficulty_level: str) -> str:
        """Remove echoed system prompt and instructions from LLM response"""
        
        # Debug: Show what we're cleaning
        print(f"🧹 Cleaning response ({len(response)} chars)")
        print(f"📄 First 500 chars before cleaning: {response[:500]}")
        
        # CRITICAL: If the response starts with the system prompt phrases, it's echoing - remove them
        echo_phrases = [
            "you are a helpful teacher",
            "college level",
            "explain clearly",
            "explain simply",
            "advanced concepts",
            "expert level",
            "provide a clear explanation",
            "provide a focused summary",
            "question:",
            "document content:",
            "summarize the key information",
            # DETECT FAKE CONVERSATIONS
            "a: hi there, how are you",
            "q: great! so, what do you know",
            "previous conversation:",
            "a: i'm pretty sure",
            "q: okay, so how exactly",
        ]
        
        response_lower = response.lower()
        is_echo = False
        
        for phrase in echo_phrases:
            if phrase in response_lower[:200]:  # Check first 200 chars
                is_echo = True
                print(f"🚨 Detected echo pattern: '{phrase}'")
                break
        
        if is_echo:
            print(f"🔍 Attempting to extract actual answer from echoed response...")
            
            # Strategy 1: Look for answer markers (common phrases that indicate actual answer starts)
            answer_markers = [
                "explainable artificial intelligence",
                "xai",
                "healthcare",
                "black box",
                "algorithms",
                "transparency",
                "machine learning",
                "deep learning",
                "neural networks",
                "diagnostic",
                "clinical"
            ]
            
            # Try to find where actual content starts (after the echoed question)
            response_lower = response.lower()
            best_start = -1
            
            # Look for sentences that contain actual content keywords
            sentences = response.split('.')
            for i, sentence in enumerate(sentences):
                sentence_lower = sentence.lower()
                # If sentence contains answer keywords and is substantial
                if any(marker in sentence_lower for marker in answer_markers) and len(sentence.strip()) > 30:
                    # Find this sentence in the original response
                    best_start = response.lower().find(sentence_lower)
                    if best_start != -1:
                        # Extract from here to the end
                        extracted = response[best_start:].strip()
                        if len(extracted) > 100:
                            print(f"✅ Extracted content starting from answer keywords: {len(extracted)} chars")
                            response = extracted
                            break
            
            # Strategy 2: If strategy 1 failed, try line-by-line extraction
            if best_start == -1:
                lines = response.split('\n')
                content_lines = []
                skip_until_content = True
                
                for line in lines:
                    line_stripped = line.strip()
                    # Look for actual content (answers, not prompts)
                    if skip_until_content:
                        # Skip lines that look like prompts/instructions
                        if any(p in line.lower() for p in echo_phrases):
                            continue
                        # Start collecting when we see actual content
                        if (line_stripped and 
                            not line_stripped.endswith(':') and 
                            len(line_stripped) > 20):
                            skip_until_content = False
                            content_lines.append(line)
                    else:
                        content_lines.append(line)
                
                if content_lines and len('\n'.join(content_lines).strip()) > 50:
                    response = '\n'.join(content_lines)
                    print(f"✅ Extracted content using line-by-line method")
                else:
                    # No content found - return error message (don't make up content)
                    print(f"❌ Could not extract valid content after echo removal")
                    return "I apologize, but I'm having trouble generating a proper response. Please try rephrasing your question or ask about specific aspects of the topic."
        
        # Remove the exact system prompt if it appears
        if system_prompt in response:
            response = response.replace(system_prompt, "")
            print(f"🗑️ Removed exact system prompt")
        
        # Split into lines for line-by-line cleaning
        lines = response.split('\n')
        cleaned_lines = []
        content_started = False
        
        # MUCH MORE CONSERVATIVE - Only skip obvious system instructions
        skip_patterns = [
            'you are an educational expert',
            'you must respond',
            'do not include',
            'remember to',
            'be sure to',
            'make sure to',
            'your response should',
            'your task is',
            'as an ai',
            'as an assistant',
            'i am an ai',
            'format your response',
            'structure your answer',
        ]
        
        for line in lines:
            line_lower = line.lower().strip()
            
            # Check if this line contains instruction patterns
            is_instruction = any(pattern in line_lower for pattern in skip_patterns)
            
            # If line has real content markers (headings or substantial text), start keeping content
            if (line.strip().startswith('#') or 
                line.strip().startswith('##') or
                line.strip().startswith('-') or
                line.strip().startswith('*') or
                line.strip().startswith('1.') or
                line.strip().startswith('2.') or
                (len(line.strip()) > 30 and not is_instruction)):
                content_started = True
            
            # Only skip instruction lines before content starts
            if is_instruction and not content_started:
                print(f"🗑️ Skipping instruction: {line[:60]}...")
                continue
            
            # Keep this line
            if content_started or not is_instruction:
                cleaned_lines.append(line)
        
        cleaned = '\n'.join(cleaned_lines).strip()
        
        # Additional cleanup: Remove any remaining instruction fragments at the start (more conservative)
        max_iterations = 3  # Prevent infinite loop
        iteration = 0
        while cleaned and len(cleaned) > 0 and iteration < max_iterations:
            first_line = cleaned.split('\n')[0].lower()
            is_instruction = any(pattern in first_line for pattern in skip_patterns)
            
            if is_instruction:
                # Remove first line
                lines = cleaned.split('\n')
                cleaned = '\n'.join(lines[1:]).strip()
                print(f"🗑️ Removed leading instruction line")
            else:
                break
            iteration += 1
        
        # Remove multiple consecutive blank lines
        while '\n\n\n' in cleaned:
            cleaned = cleaned.replace('\n\n\n', '\n\n')
        
        # SAFEGUARD: If cleaning removed too much, return original
        if len(cleaned) < 100 and len(response) > 100:
            print(f"⚠️ Warning: Cleaning removed too much! Returning original.")
            return response.strip()
        
        # Format mathematical equations for proper display
        cleaned = self._format_math_equations(cleaned)
        
        print(f"✅ Cleaned: {len(cleaned)} chars (was {len(response)})")
        print(f"📄 First 200 chars after cleaning: {cleaned[:200]}")
        
        return cleaned
    
    def _format_math_equations(self, text: str) -> str:
        """Convert LaTeX math notation to proper markdown display format"""
        import re
        
        # Convert inline math: \( ... \) to $ ... $
        text = re.sub(r'\\?\\\((.+?)\\?\\\)', r'$\1$', text)
        
        # Convert display math: \[ ... \] to $$ ... $$
        text = re.sub(r'\\?\\\[(.+?)\\?\\\]', r'$$\1$$', text)
        
        # Fix common LaTeX commands that need escaping in markdown
        replacements = {
            '\\frac': r'\frac',
            '\\sqrt': r'\sqrt',
            '\\sum': r'\sum',
            '\\int': r'\int',
            '\\partial': r'\partial',
            '\\infty': r'\infty',
            '\\pi': r'\pi',
            '\\theta': r'\theta',
            '\\alpha': r'\alpha',
            '\\beta': r'\beta',
            '\\gamma': r'\gamma',
            '\\Delta': r'\Delta',
            '\\nabla': r'\nabla',
        }
        
        # Ensure proper spacing around equations
        text = re.sub(r'([a-zA-Z])\$', r'\1 $', text)  # Add space before $
        text = re.sub(r'\$([a-zA-Z])', r'$ \1', text)  # Add space after $
        
        print(f"📐 Formatted mathematical equations for proper display")
        return text
    
    def _create_user_prompt(self, query: str, context: List[str], conversation_history: List[dict] = None) -> str:
        """Create simple user prompt optimized for TinyLlama"""
        
        # Build conversation context if available (keep it short for TinyLlama)
        # IMPORTANT: Only include if there's ACTUAL prior conversation
        conversation_context = ""
        if conversation_history and len(conversation_history) > 0:
            # Filter out empty or invalid messages
            valid_history = [msg for msg in conversation_history[-4:] if msg.get("content", "").strip()]
            
            if valid_history:  # Only add if there's real content
                conversation_context = "Earlier you asked about:\n"
                for msg in valid_history:
                    if msg.get("role") == "user":
                        content = msg.get("content", "")[:80].strip()
                        if content:
                            conversation_context += f"- {content}\n"
                conversation_context += "\nNow answering:\n"
        
        # If no context (direct query), simple explanation request
        if not context or len(context) == 0:
            if conversation_history:
                prompt = f"""{conversation_context}Question: {query}

Answer thoroughly with detailed explanation. Be specific and comprehensive."""
            else:
                prompt = f"""Question: {query}

Provide a thorough explanation covering:
1. Definition and core concepts
2. How it works or key principles
3. Important properties or characteristics
4. Real-world examples and applications
5. Significance or why it matters

Give a complete, detailed answer with multiple paragraphs."""
            return prompt
        
        # If context exists (document-based query), simple summary request
        # Limit context to avoid overwhelming TinyLlama
        context_text = "\n\n".join([f"Source {i+1}: {ctx[:300]}" for i, ctx in enumerate(context[:5])])  # Only first 5 sources, 300 chars each
        
        prompt = f"""Question: {query}

Document content:
{context_text}

Summarize the key information:
1. Main topic
2. Important points
3. Key details

Be direct and clear."""
        
        return prompt
    
    def _generate_ollama(self, system_prompt: str, user_prompt: str) -> str:
        """Generate response using FREE local Ollama"""
        try:
            response = requests.post(
                f"{self.base_url}/api/generate",
                json={
                    "model": self.model,
                    "prompt": f"{system_prompt}\n\n{user_prompt}",
                    "stream": False,
                    "options": {
                        "temperature": TEMPERATURE,
                        "num_predict": MAX_TOKENS
                    }
                },
                timeout=300  # Increased to 5 minutes for slower systems
            )
            response.raise_for_status()
            return response.json()["response"]
        except requests.exceptions.ConnectionError:
            raise Exception("Cannot connect to Ollama")
        except Exception as e:
            raise Exception(f"Ollama Error: {str(e)}")
    
    def _generate_ollama_fallback(self, system_prompt: str, user_prompt: str) -> str:
        """Generate response using fallback Ollama (TinyLlama)"""
        try:
            response = requests.post(
                f"{self.fallback_base_url}/api/generate",
                json={
                    "model": self.fallback_model,
                    "prompt": f"{system_prompt}\n\n{user_prompt}",
                    "stream": False,
                    "options": {
                        "temperature": TEMPERATURE,
                        "num_predict": MAX_TOKENS
                    }
                },
                timeout=300
            )
            response.raise_for_status()
            return response.json()["response"]
        except requests.exceptions.ConnectionError:
            raise Exception(
                "Cannot connect to Ollama fallback. Please install Ollama:\n"
                "1. Download from: https://ollama.ai\n"
                "2. Run: ollama pull tinyllama"
            )
        except Exception as e:
            raise Exception(f"Ollama fallback error: {str(e)}")
    
    def _generate_huggingface(self, system_prompt: str, user_prompt: str) -> str:
        """Generate response using FREE HuggingFace Inference API"""
        try:
            headers = {}
            if self.hf_token:
                headers["Authorization"] = f"Bearer {self.hf_token}"
            
            # Combine prompts for instruction-tuned models
            full_prompt = f"### System:\n{system_prompt}\n\n### User:\n{user_prompt}\n\n### Assistant:"
            
            payload = {
                "inputs": full_prompt,
                "parameters": {
                    "max_new_tokens": MAX_TOKENS,
                    "temperature": TEMPERATURE,
                    "return_full_text": False
                }
            }
            
            response = requests.post(
                self.api_url,
                headers=headers,
                json=payload,
                timeout=180  # Increased to 3 minutes
            )
            
            if response.status_code == 503:
                raise Exception("Model is loading (503). Will try fallback.")
            
            response.raise_for_status()
            result = response.json()
            
            if isinstance(result, list) and len(result) > 0:
                generated = result[0].get("generated_text", str(result))
                # Check if response is too short or error-like
                if len(generated.strip()) < 50:
                    raise Exception(f"HuggingFace response too short: {generated}")
                return generated
            
            # If result format is unexpected
            if isinstance(result, dict) and "error" in result:
                raise Exception(f"HuggingFace API error: {result.get('error')}")
                
            return str(result)
            
        except requests.exceptions.Timeout:
            raise Exception("HuggingFace API timeout. Model may be loading.")
        except requests.exceptions.RequestException as e:
            raise Exception(f"HuggingFace request failed: {str(e)}")
        except Exception as e:
            raise Exception(f"HuggingFace error: {str(e)}")
    
    def _generate_mistralai(self, system_prompt: str, user_prompt: str) -> str:
        """Generate response using Mistral AI API"""
        try:
            headers = {
                "Authorization": f"Bearer {self.mistral_api_key}",
                "Content-Type": "application/json"
            }
            
            payload = {
                "model": self.model,
                "messages": [
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                "temperature": TEMPERATURE,
                "max_tokens": MAX_TOKENS
            }
            
            response = requests.post(
                self.mistral_base_url,
                headers=headers,
                json=payload,
                timeout=120
            )
            
            response.raise_for_status()
            result = response.json()
            
            return result["choices"][0]["message"]["content"]
            
        except requests.exceptions.HTTPError as e:
            if e.response.status_code == 401:
                raise Exception("Mistral AI authentication failed. Check your API key.")
            elif e.response.status_code == 429:
                raise Exception("Mistral AI rate limit reached. Trying fallback.")
            else:
                raise Exception(f"Mistral AI HTTP error: {e.response.status_code}")
        except requests.exceptions.Timeout:
            raise Exception("Mistral AI API timeout.")
        except Exception as e:
            raise Exception(f"Mistral AI error: {str(e)}")
    
    def _generate_gemini(self, system_prompt: str, user_prompt: str) -> str:
        """Generate response using Google Gemini API"""
        try:
            # Combine system and user prompts
            full_prompt = f"{system_prompt}\n\n{user_prompt}"
            
            # Generate content
            response = self.gemini_model.generate_content(full_prompt)
            
            return response.text
            
        except Exception as e:
            return (
                f"❌ Gemini Error: {str(e)}\n\n"
                "Solutions:\n"
                "1. Check your GEMINI_API_KEY in .env file\n"
                "2. Verify API key at: https://makersuite.google.com/app/apikey\n"
                "3. Ensure you have API quota remaining"
            )
    
    def generate_visualization_code(
        self,
        explanation: str,
        visualization_type: str
    ) -> str:
        """Generate code for specific visualization type"""
        
        prompt = f"""Based on this explanation:

{explanation}

Generate {visualization_type} code to visualize the concept. 
Provide complete, runnable code with all necessary imports.
Make it educational, clear, and visually appealing."""

        # Use same routing as main generation
        if self.provider == "ollama":
            return self._generate_ollama(
                "You are an expert in creating educational visualizations.",
                prompt
            )
        elif self.provider == "huggingface":
            return self._generate_huggingface(
                "You are an expert in creating educational visualizations.",
                prompt
            )
        else:
            return "Error: Unsupported provider. Use 'ollama' or 'huggingface'"
