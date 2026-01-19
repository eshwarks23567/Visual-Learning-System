"""
Content Moderation and Filtering
Blocks inappropriate, abusive, and harmful content
"""

import re
from typing import Tuple, Optional


class ContentFilter:
    """Filter inappropriate content and profanity"""
    
    def __init__(self):
        # Common profanity and inappropriate terms (expandable list)
        self.profanity_patterns = [
            r'\bf+u+c+k+\b',
            r'\bs+h+i+t+\b',
            r'\bb+i+t+c+h+\b',
            r'\ba+s+s+h+o+l+e+\b',
            r'\bd+a+m+n+\b',
            r'\bh+e+l+l+\b',
            r'\bc+r+a+p+\b',
            r'\bp+i+s+s+\b',
            r'\bc+u+n+t+\b',
            r'\bd+i+c+k+\b',
            r'\bc+o+c+k+\b',
            r'\bp+u+s+s+y+\b',
            r'\bs+l+u+t+\b',
            r'\bw+h+o+r+e+\b',
            r'\bn+i+g+g+e+r+\b',
            r'\bf+a+g+g+o+t+\b',
            r'\br+e+t+a+r+d+\b',
        ]
        
        # Harmful/inappropriate request patterns
        self.harmful_patterns = [
            r'how to (kill|murder|harm|hurt)',
            r'make (a )?bomb',
            r'(illegal|ilegal) drugs',
            r'hack(ing)? (into|a)',
            r'steal(ing)?',
            r'(child|kid) (porn|pornography)',
            r'suicide',
            r'self[- ]harm',
        ]
        
    def is_inappropriate(self, text: str) -> Tuple[bool, Optional[str]]:
        """
        Check if text contains inappropriate content
        
        Returns:
            (is_inappropriate, reason)
        """
        if not text or len(text.strip()) == 0:
            return False, None
        
        text_lower = text.lower()
        
        # Check for profanity
        for pattern in self.profanity_patterns:
            if re.search(pattern, text_lower, re.IGNORECASE):
                return True, "inappropriate_language"
        
        # Check for harmful content
        for pattern in self.harmful_patterns:
            if re.search(pattern, text_lower, re.IGNORECASE):
                return True, "harmful_content"
        
        # Check for spam or nonsense (very short or repetitive)
        if len(text.strip()) < 2:
            return True, "invalid_input"
        
        return False, None
    
    def get_rejection_message(self, reason: str) -> str:
        """Get appropriate rejection message based on reason"""
        messages = {
            "inappropriate_language": (
                "❌ **Inappropriate Content Detected**\n\n"
                "This learning assistant is designed for educational purposes only. "
                "Please use respectful language and ask educational questions.\n\n"
                "**Examples of good questions:**\n"
                "- What are black holes?\n"
                "- Explain photosynthesis\n"
                "- How does machine learning work?"
            ),
            "harmful_content": (
                "❌ **Harmful Content Detected**\n\n"
                "This request appears to involve potentially harmful or illegal activities. "
                "This learning assistant cannot provide assistance with such topics.\n\n"
                "If you're experiencing a crisis, please contact:\n"
                "- Emergency Services: 911\n"
                "- National Suicide Prevention Lifeline: 988\n"
                "- Crisis Text Line: Text HOME to 741741"
            ),
            "invalid_input": (
                "❌ **Invalid Input**\n\n"
                "Please provide a valid educational question or topic.\n\n"
                "**Examples:**\n"
                "- Explain quantum mechanics\n"
                "- What is artificial intelligence?\n"
                "- How does the human brain work?"
            )
        }
        
        return messages.get(reason, messages["invalid_input"])
    
    def sanitize_filename(self, text: str) -> str:
        """Remove inappropriate words from filename"""
        sanitized = text
        for pattern in self.profanity_patterns:
            sanitized = re.sub(pattern, '***', sanitized, flags=re.IGNORECASE)
        return sanitized
