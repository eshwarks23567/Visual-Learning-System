"""
AI Image Generator using Free APIs
Generates educational illustrations using AI models
"""

import requests
from pathlib import Path
from typing import Optional
import time
import urllib.parse
import os
from dotenv import load_dotenv
from PIL import Image, ImageDraw, ImageFont
import textwrap

# Load environment variables
load_dotenv()

try:
    from .config import VISUALIZATIONS_DIR
except:
    from config import VISUALIZATIONS_DIR

try:
    from .content_filter import ContentFilter
except:
    from content_filter import ContentFilter


class AIImageGenerator:
    """Generate educational images using Poolinations AI"""
    
    def __init__(self):
        self.output_dir = Path(VISUALIZATIONS_DIR)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.pollinations_api_key = "sk_ITofCkarZjljYtsCo28ZwzyQB71pxMPD"
        self.content_filter = ContentFilter()
    
    def generate_educational_image(
        self, 
        topic: str, 
        key_concepts: list,
        style: str = "educational diagram"
    ) -> Optional[str]:
        """
        Generate an educational image using Poolinations AI
        
        Args:
            topic: Main topic to visualize
            key_concepts: List of key concepts to include
            style: Visual style
            
        Returns:
            Path to saved image or None if failed
        """
        
        # ✅ CONTENT MODERATION - Block inappropriate image generation
        is_inappropriate, reason = self.content_filter.is_inappropriate(topic)
        if is_inappropriate:
            print(f"🚫 Blocked inappropriate image generation: {reason}")
            return None
        
        # Use Pollinations.ai with API key
        print(f"🎨 Using Pollinations.ai with API key...")
        result = self.generate_with_pollinations(topic, key_concepts, style)
        
        # Add readable text overlay if image was generated
        if result:
            return self.add_text_overlay(result, topic, key_concepts)
        return result
    
    def generate_with_hf_model(
        self,
        topic: str,
        key_concepts: list,
        model_path: str = "stabilityai/stable-diffusion-xl-base-1.0"
    ) -> Optional[str]:
        """
        Generate image using any HuggingFace Stable Diffusion model
        Supports SDXL, SD 2.1, SD 1.5, and other compatible models
        """
        try:
            # Check if API key is available
            if not self.huggingface_api_key or self.huggingface_api_key == 'your_free_huggingface_token_here':
                print("⚠️ Hugging Face API key not configured")
                return None
            
            # Create highly detailed prompt for better educational diagrams
            concepts_text = ", ".join(key_concepts[:5])
            
            # Ultra-detailed prompt for maximum visual clarity and readability
            prompt = f"""Educational infographic explaining {topic} with clear visual hierarchy.

MAIN CONCEPT: {topic} shown as large central element

KEY VISUAL ELEMENTS TO INCLUDE:
{concepts_text}

REQUIRED STYLE:
- Clean, modern educational poster design
- Large, bold, simplified icons and symbols
- Clear visual organization with distinct sections
- Bright, contrasting colors (blues, oranges, greens, purples)
- White or light background for maximum clarity
- Simple geometric shapes (circles, squares, arrows)
- Flowchart or diagram style layout
- Professional textbook quality illustration

VISUAL STRUCTURE:
- Central main concept (large, prominent)
- Supporting concepts arranged around or below
- Visual connections (arrows, lines) showing relationships
- Clear visual hierarchy - important things bigger
- Organized grid or radial layout
- Space between elements for clarity

QUALITY REQUIREMENTS:
- Ultra-sharp, crystal clear details
- High contrast colors
- Simplified, iconic representation
- Scientific illustration style
- Publication-ready quality
- Vector-style graphics

ABSOLUTELY NO: text, letters, words, labels, typography, captions, writing of any kind
ONLY: pure visual symbols, icons, diagrams, shapes, colors"""
            
            negative_prompt = "text, writing, letters, words, labels, captions, titles, annotations, typography, fonts, handwriting, blurry, low quality, distorted, messy, cluttered, dark, muddy colors, realistic photo, 3d render, complex patterns, confusing layout, overlapping elements, poor composition, amateur, sketch, rough draft"
            
            print(f"📝 Prompt: {prompt[:100]}...")
            
            # Use HuggingFace Inference API with specified model
            hf_api_url = f"https://api-inference.huggingface.co/models/{model_path}"
            
            headers = {
                "Authorization": f"Bearer {self.huggingface_api_key}",
                "Content-Type": "application/json",
            }
            
            data = {
                "inputs": prompt,
                "parameters": {
                    "negative_prompt": negative_prompt,
                    "num_inference_steps": 30,
                    "guidance_scale": 7.5,
                }
            }
            
            response = requests.post(hf_api_url, headers=headers, json=data, timeout=120)
            
            if response.status_code == 200:
                # Save the image
                safe_topic = self._sanitize_filename(topic)
                model_name = model_path.split('/')[-1].replace('-', '_')
                filename = f"{model_name}_visual_{safe_topic}_{int(time.time())}.png"
                filepath = self.output_dir / filename
                
                with open(filepath, 'wb') as f:
                    f.write(response.content)
                
                print(f"✅ Image generated: {filename}")
                return str(filepath)
            elif response.status_code == 503:
                print(f"⚠️ Model loading (503), waiting 20s and retrying...")
                time.sleep(20)
                # Retry once
                response2 = requests.post(hf_api_url, headers=headers, json=data, timeout=120)
                if response2.status_code == 200:
                    safe_topic = self._sanitize_filename(topic)
                    model_name = model_path.split('/')[-1].replace('-', '_')
                    filename = f"{model_name}_visual_{safe_topic}_{int(time.time())}.png"
                    filepath = self.output_dir / filename
                    with open(filepath, 'wb') as f:
                        f.write(response2.content)
                    print(f"✅ Image generated after retry: {filename}")
                    return str(filepath)
                else:
                    print(f"⚠️ Retry failed with status {response2.status_code}")
                    return None
            elif response.status_code == 403:
                print(f"⚠️ API key may need permissions or rate limited (403)")
                print(f"   Check: https://huggingface.co/settings/tokens")
                return None
            else:
                print(f"⚠️ SDXL API returned status {response.status_code}")
                try:
                    print(f"   Error: {response.json()}")
                except:
                    pass
                return None
                
        except Exception as e:
            print(f"⚠️ SDXL image generation failed: {e}")
            return None
    
    def generate_with_pollinations(
        self,
        topic: str,
        key_concepts: list,
        style: str = "educational diagram"
    ) -> Optional[str]:
        """
        Generate an educational image using Pollinations.ai (Free, no API key)
        
        Returns:
            Path to saved image or None if failed
        """
        try:
            # Create ultra-detailed educational prompt for maximum visual clarity
            concepts_text = ", ".join(key_concepts[:5]) if key_concepts else topic
            
            # Enhanced prompt for clear educational visuals
            prompt = f"""Educational infographic explaining {topic} with clear visual hierarchy.

MAIN SUBJECT: {topic} as large central element

VISUAL ELEMENTS: {concepts_text}

STYLE REQUIREMENTS:
- Clean modern educational poster
- Large simplified icons and symbols
- Bright contrasting colors (blue, orange, green, purple)
- White or light background
- Simple geometric shapes and arrows
- Flowchart or diagram layout
- Professional textbook illustration

VISUAL ORGANIZATION:
- Central concept prominent and large
- Supporting elements arranged clearly
- Visual connections with arrows
- Clear hierarchy - bigger = more important
- Organized grid or radial design
- Proper spacing for readability

QUALITY:
- Ultra-sharp and crystal clear
- High contrast vibrant colors
- Icon-style simplified graphics
- Scientific illustration quality
- Publication-ready appearance

STRICTLY NO: text, letters, words, labels, captions, writing
ONLY: visual symbols, icons, diagrams, shapes"""
            
            # Highly detailed prompt for better quality and clarity
            prompt = f"Ultra-high quality educational infographic poster explaining {topic}. "
            prompt += f"Main visual concepts to illustrate: {concepts_text}. "
            prompt += "Art style: Professional scientific textbook illustration, crystal clear vector graphics, pristine flat design. "
            prompt += "Layout: Organized structured poster with central main diagram and supporting elements. "
            prompt += "Colors: Bold vibrant educational palette with high contrast (bright blue, green, orange, purple), clean color separation. "
            prompt += "Quality: Publication-grade clarity, razor sharp details, textbook quality, premium illustration. "
            prompt += "Background: Pure white or very light background, clean and spacious. "
            prompt += "Elements: Large prominent central concept with clear geometric shapes, supporting smaller icons arranged logically, "
            prompt += "simple arrows showing connections, flowchart structure, visual metaphors, symbolic representations. "
            prompt += "Design: Modern university-level educational material, professional academic poster, magazine quality infographic. "
            prompt += "Composition: Balanced organized layout with strong focal point, breathing room, visual hierarchy from main to supporting details. "
            prompt += "STRICTLY NO TEXT NO LETTERS NO WORDS, pure visual icon-based diagram only, symbols and shapes communicate all concepts."
            
            # Pollinations.ai with API key
            encoded_prompt = urllib.parse.quote(prompt)
            # Use new Pollinations API with authentication
            image_url = f"https://image.pollinations.ai/prompt/{encoded_prompt}"
            image_url += "?width=1024&height=1024&nologo=true&enhance=true&model=flux"
            image_url += f"&seed={int(time.time())}"
            
            print(f"🎨 Generating AI image for: {topic}")
            print(f"📝 Using Pollinations with API key...")
            
            # Download the image with API key header
            headers = {
                "Authorization": f"Bearer {self.pollinations_api_key}"
            }
            response = requests.get(image_url, headers=headers, timeout=90)
            response.raise_for_status()
            
            # Sanitize filename - remove invalid Windows characters
            safe_topic = self._sanitize_filename(topic)
            filename = f"ai_visual_{safe_topic}_{int(time.time())}.png"
            filepath = self.output_dir / filename
            
            with open(filepath, 'wb') as f:
                f.write(response.content)
            
            print(f"✅ AI image generated: {filename}")
            print(f"📊 Size: {len(response.content) / 1024:.1f} KB")
            return str(filepath)
            
        except Exception as e:
            print(f"⚠️ AI image generation failed: {e}")
            return None
    
    def _sanitize_filename(self, text: str, max_length: int = 40) -> str:
        """Sanitize text for use in filename by removing invalid characters"""
        import re
        # Remove invalid filename characters: ? : * " < > | / \
        sanitized = re.sub(r'[?:*"<>|/\\]', '', text)
        # Replace spaces with underscaces
        sanitized = sanitized.replace(' ', '_')
        # Remove any other non-alphanumeric characters except underscore and hyphen
        sanitized = re.sub(r'[^\w\-]', '', sanitized)
        # Truncate to max length
        return sanitized[:max_length]
    
    def add_text_overlay(self, image_path: str, topic: str, key_concepts: list) -> str:
        """
        Add readable text overlay on top of AI-generated image
        Only shows the topic name, not the full prompt or detailed concepts
        """
        try:
            # Open the AI-generated image
            img = Image.open(image_path)
            draw = ImageDraw.Draw(img)
            
            # Get image dimensions
            width, height = img.size
            
            # Try to use extra bold, ultra-clear fonts
            try:
                # Try for Arial Black first (extra bold)
                title_font = ImageFont.truetype("ariblk.ttf", 56)  # Slightly smaller, cleaner look
            except:
                try:
                    title_font = ImageFont.truetype("C:\\Windows\\Fonts\\ariblk.ttf", 56)
                except:
                    try:
                        # Fallback to Arial Bold
                        title_font = ImageFont.truetype("C:\\Windows\\Fonts\\arialbd.ttf", 56)
                    except:
                        try:
                            title_font = ImageFont.truetype("C:\\Windows\\Fonts\\arial.ttf", 56)
                        except:
                            title_font = ImageFont.load_default()
            
            # Create semi-transparent overlay at top for title only
            overlay = Image.new('RGBA', img.size, (255, 255, 255, 0))
            overlay_draw = ImageDraw.Draw(overlay)
            
            # Draw title background with gradient effect (semi-transparent)
            title_height = 100  # Smaller, more minimalist
            overlay_draw.rectangle([(0, 0), (width, title_height)], 
                                 fill=(255, 255, 255, 220))  # Semi-transparent white
            
            # Draw title text with shadow for visibility
            # Extract just the core topic (first 40 chars max for cleaner look)
            title_text = topic[:40] if len(topic) > 40 else topic
            
            # Get text bounding box for centering
            bbox = overlay_draw.textbbox((0, 0), title_text, font=title_font)
            text_width = bbox[2] - bbox[0]
            title_x = (width - text_width) // 2
            
            # Draw subtle shadow for depth
            overlay_draw.text((title_x + 2, 27), title_text, 
                            fill=(0, 0, 0, 80), font=title_font)
            # Draw main text in strong dark blue
            overlay_draw.text((title_x, 25), title_text, 
                            fill=(0, 20, 120, 255), font=title_font)
            
            # No key concepts section - keep it minimal with just the topic
            
            # Composite the overlay onto the original image
            img = img.convert('RGBA')
            img = Image.alpha_composite(img, overlay)
            img = img.convert('RGB')
            
            # Save the enhanced image
            safe_topic = self._sanitize_filename(topic)
            filename = f"enhanced_visual_{safe_topic}_{int(time.time())}.png"
            filepath = self.output_dir / filename
            img.save(filepath, 'PNG', quality=95)
            
            print(f"✅ Added readable text overlay: {filename}")
            return str(filepath)
            
        except Exception as e:
            print(f"⚠️ Failed to add text overlay: {e}")
            return image_path  # Return original if overlay fails
    
    def generate_with_stability(
        self, 
        topic: str, 
        key_concepts: list,
        api_key: Optional[str] = None
    ) -> Optional[str]:
        """
        Alternative: Stable Diffusion via Hugging Face (requires free API key)
        Get free key at: https://huggingface.co/settings/tokens
        """
        if not api_key:
            print("⚠️ Stability AI requires API key")
            return None
        
        try:
            # Hugging Face Inference API for Stable Diffusion
            API_URL = "https://api-inference.huggingface.co/models/stabilityai/stable-diffusion-xl-base-1.0"
            
            concepts_text = ", ".join(key_concepts[:5])
            prompt = f"Educational diagram of {topic}, showing {concepts_text}, clean infographic style, white background, labeled, professional"
            
            headers = {"Authorization": f"Bearer {api_key}"}
            response = requests.post(
                API_URL,
                headers=headers,
                json={"inputs": prompt},
                timeout=60
            )
            
            if response.status_code == 200:
                safe_topic = self._sanitize_filename(topic)
                filename = f"sd_visual_{safe_topic}_{int(time.time())}.png"
                filepath = self.output_dir / filename
                
                with open(filepath, 'wb') as f:
                    f.write(response.content)
                
                print(f"✅ Stable Diffusion image generated: {filename}")
                return str(filepath)
            else:
                print(f"⚠️ Stable Diffusion error: {response.status_code}")
                return None
                
        except Exception as e:
            print(f"⚠️ Stable Diffusion failed: {e}")
            return None
    
    def generate_with_segmind(
        self,
        topic: str,
        key_concepts: list,
        api_key: Optional[str] = None
    ) -> Optional[str]:
        """
        Alternative: Segmind API (free tier available)
        Get free key at: https://segmind.com
        """
        if not api_key:
            print("⚠️ Segmind requires API key")
            return None
        
        try:
            url = "https://api.segmind.com/v1/sdxl1.0-txt2img"
            
            concepts_text = ", ".join(key_concepts[:5])
            prompt = f"Educational illustration of {topic}, {concepts_text}, diagram style, clean, simple, professional"
            
            data = {
                "prompt": prompt,
                "negative_prompt": "blurry, ugly, duplicate, poorly drawn, bad anatomy",
                "style": "base",
                "samples": 1,
                "scheduler": "UniPC",
                "num_inference_steps": 25,
                "guidance_scale": 8,
                "seed": int(time.time()),
                "img_width": 1024,
                "img_height": 1024,
                "base64": False
            }
            
            response = requests.post(
                url,
                json=data,
                headers={'x-api-key': api_key},
                timeout=60
            )
            
            if response.status_code == 200:
                safe_topic = self._sanitize_filename(topic)
                filename = f"segmind_visual_{safe_topic}_{int(time.time())}.png"
                filepath = self.output_dir / filename
                
                with open(filepath, 'wb') as f:
                    f.write(response.content)
                
                print(f"✅ Segmind image generated: {filename}")
                return str(filepath)
            else:
                print(f"⚠️ Segmind error: {response.status_code}")
                return None
                
        except Exception as e:
            print(f"⚠️ Segmind failed: {e}")
            return None


# Example usage
if __name__ == "__main__":
    generator = AIImageGenerator()
    
    # Test with Pollinations.ai (completely free)
    result = generator.generate_educational_image(
        topic="Neural Networks",
        key_concepts=["neurons", "layers", "activation", "backpropagation", "training"],
        style="educational diagram"
    )
    
    if result:
        print(f"Success! Image saved at: {result}")
    else:
        print("Failed to generate image")
