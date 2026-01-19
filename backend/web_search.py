"""
Simple Web Search for Visual Learning Assistant
Uses DuckDuckGo search (no API key needed, free)
"""

import requests
from bs4 import BeautifulSoup
from typing import List, Dict
import re


class WebSearcher:
    """Simple web searcher using DuckDuckGo (free, no API key)"""
    
    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
    
    def search(self, query: str, max_results: int = 3) -> List[Dict[str, str]]:
        """
        Search the web for information about a topic
        Returns list of search results with title, snippet, url
        """
        try:
            # Use DuckDuckGo HTML search (no API key needed)
            search_url = f"https://html.duckduckgo.com/html/?q={query}"
            
            response = requests.get(search_url, headers=self.headers, timeout=10)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.text, 'html.parser')
            results = []
            
            # Parse DuckDuckGo results
            for result in soup.find_all('div', class_='result', limit=max_results):
                try:
                    title_elem = result.find('a', class_='result__a')
                    snippet_elem = result.find('a', class_='result__snippet')
                    
                    if title_elem and snippet_elem:
                        results.append({
                            'title': title_elem.get_text(strip=True),
                            'snippet': snippet_elem.get_text(strip=True),
                            'url': title_elem.get('href', '')
                        })
                except:
                    continue
            
            return results[:max_results]
            
        except Exception as e:
            print(f"Web search error: {e}")
            return []
    
    def get_topic_summary(self, query: str) -> str:
        """
        Get a quick summary of a topic from web search results
        """
        results = self.search(query, max_results=3)
        
        if not results:
            return ""
        
        # Combine snippets from top results
        summary_parts = []
        for i, result in enumerate(results, 1):
            snippet = result['snippet']
            # Clean up the snippet
            snippet = re.sub(r'\s+', ' ', snippet).strip()
            summary_parts.append(f"[Source {i}]: {snippet}")
        
        return "\n\n".join(summary_parts)
    
    def search_for_visualization(self, topic: str) -> Dict[str, any]:
        """
        Search for information to help create better visualizations
        Returns key terms, relationships, and visual concepts
        """
        # Search for the topic + keywords
        search_query = f"{topic} diagram explanation key concepts"
        results = self.search(search_query, max_results=5)
        
        # Extract key terms and concepts from search results
        all_text = " ".join([r['title'] + " " + r['snippet'] for r in results])
        
        # Find common important terms (capitalized words, repeated terms)
        words = re.findall(r'\b[A-Z][a-z]+(?:\s+[A-Z][a-z]+)*\b', all_text)
        
        # Count frequency
        word_freq = {}
        for word in words:
            word_freq[word] = word_freq.get(word, 0) + 1
        
        # Get top terms
        key_terms = sorted(word_freq.items(), key=lambda x: x[1], reverse=True)[:10]
        key_terms = [term for term, freq in key_terms if freq > 1]
        
        return {
            'topic': topic,
            'key_terms': key_terms,
            'search_results': results,
            'context': all_text[:500]  # First 500 chars for context
        }


# Simple test
if __name__ == "__main__":
    searcher = WebSearcher()
    
    print("Testing web search...")
    results = searcher.search("photosynthesis process", max_results=3)
    
    print(f"\nFound {len(results)} results:")
    for i, result in enumerate(results, 1):
        print(f"\n{i}. {result['title']}")
        print(f"   {result['snippet'][:100]}...")
    
    print("\n" + "="*60)
    print("Testing visualization search...")
    viz_info = searcher.search_for_visualization("photosynthesis")
    print(f"Key terms: {viz_info['key_terms']}")
