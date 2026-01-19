from pathlib import Path
from typing import Dict, List, Optional
import re
from data_ingestion import DocumentProcessor
from embedding_storage import EmbeddingManager
from llm_generator import LLMGenerator
from visualization_generator import VisualizationGenerator
from web_search import WebSearcher
from ai_image_generator import AIImageGenerator
from diagram_generator import DiagramGenerator
from config import EMBEDDING_MODEL, LLM_PROVIDER, LLM_MODEL, SUPPORTED_LANGUAGES, DIFFICULTY_LEVELS


class RAGPipeline:
    """Complete RAG pipeline integrating all stages"""
    
    def __init__(self):
        self.doc_processor = DocumentProcessor()
        self.embedding_manager = EmbeddingManager()
        self.llm_generator = LLMGenerator()
        self.viz_generator = VisualizationGenerator()
        self.web_searcher = WebSearcher()
        self.ai_image_generator = AIImageGenerator()
        self.diagram_generator = DiagramGenerator()  # NEW: For flowcharts/mindmaps
    
    def ingest_document(self, file_path: Path) -> Dict[str, any]:
        """Stage 1 & 2: Ingest document and store in vector DB"""
        
        print(f"Processing document: {file_path.name}")
        
        # Process and chunk document
        chunked_docs = self.doc_processor.process_and_chunk(file_path)
        print(f"Created {len(chunked_docs)} chunks")
        
        # Check if we have any content to add
        if not chunked_docs or len(chunked_docs) == 0:
            print("⚠️ WARNING: No content extracted from document!")
            return {
                "filename": file_path.name,
                "chunks": 0,
                "document_ids": [],
                "status": "error",
                "error": "No text content could be extracted from the document. The document may be empty, contain only images, or be corrupted."
            }
        
        # Add to vector database
        doc_ids = self.embedding_manager.add_documents(chunked_docs)
        print(f"Stored {len(doc_ids)} chunks in vector database")
        
        return {
            "filename": file_path.name,
            "chunks": len(chunked_docs),
            "document_ids": doc_ids,
            "status": "success"
        }
    
    def ingest_multiple_documents(self, file_paths: List[Path]) -> List[Dict[str, any]]:
        """Ingest multiple documents"""
        results = []
        for file_path in file_paths:
            try:
                result = self.ingest_document(file_path)
                results.append(result)
            except Exception as e:
                results.append({
                    "filename": file_path.name,
                    "status": "error",
                    "error": str(e)
                })
        return results
    
    def query(
        self,
        question: str,
        difficulty_level: str = "undergraduate",
        language: str = "en",
        n_results: int = None,
        create_visualization: bool = True
    ) -> Dict[str, any]:
        """Complete query pipeline: search, generate, visualize"""
        
        print(f"\nProcessing query: {question}")
        
        # Stage 3: Semantic Search
        print("Performing semantic search...")
        search_results = self.embedding_manager.search(
            query=question,
            n_results=n_results
        )
        
        retrieved_docs = search_results["documents"]
        print(f"Retrieved {len(retrieved_docs)} relevant passages")
        
        # NEW: If no documents found in vector DB, use web search as fallback
        if not retrieved_docs:
            print("⚠️  No documents in knowledge base. Searching the web...")
            web_summary = self.web_searcher.get_topic_summary(question)
            
            if web_summary:
                print(f"✅ Found web information ({len(web_summary)} chars)")
                retrieved_docs = [web_summary]
                search_results = {
                    "documents": retrieved_docs,
                    "metadatas": [{"source": "web_search", "type": "web"}],
                    "distances": [0.0]
                }
            else:
                return {
                    "query": question,
                    "status": "no_results",
                    "message": "No relevant content found in the knowledge base or web"
                }
        
        # Stage 4: Generate Explanation
        print("Generating explanation...")
        explanation_result = self.llm_generator.generate_explanation(
            query=question,
            context=retrieved_docs,
            difficulty_level=difficulty_level,
            language=language
        )
        
        response = {
            "query": question,
            "explanation": explanation_result["explanation"],
            "difficulty_level": difficulty_level,
            "language": language,
            "sources": [
                {
                    "text": doc[:200] + "..." if len(doc) > 200 else doc,
                    "metadata": meta,
                    "relevance_score": 1 - dist
                }
                for doc, meta, dist in zip(
                    search_results["documents"],
                    search_results["metadatas"],
                    search_results["distances"]
                )
            ],
            "status": "success"
        }
        
        # Stage 5: Create Visualization (AI image only)
        if create_visualization:
            print("Creating visualization...")
            visualizations = self._create_appropriate_visualization(
                question,
                explanation_result["explanation"]
            )
            
            # Add AI image to response (clean path string)
            if visualizations.get('ai_image'):
                ai_image_str = str(visualizations['ai_image'])
                # Extract just the filename from the path
                filename = ai_image_str.replace('\\', '/').split('/')[-1]
                response["visualization"] = f"visualization/{filename}"  # Matches endpoint /visualization/
                print(f"✅ Visualization: {filename}")
        
        return response
    
    def _create_appropriate_visualization(
        self,
        question: str,
        explanation: str
    ) -> Dict[str, Optional[Path]]:
        """
        Create AI-generated educational image with enhanced readability.
        Focus on clear visual concepts with readable text overlays.
        """
        
        visualizations = {
            'ai_image': None
        }
        
        try:
            # Step 1: Search web for better visual context
            print(f"🔍 Searching web for visual concepts: {question}")
            viz_info = self.web_searcher.search_for_visualization(question)
            
            key_concepts = viz_info.get('key_terms', [])[:8]  # Top 8 concepts
            
            if key_concepts:
                print(f"✅ Found key concepts: {', '.join(key_concepts[:5])}")
            
            # Generate AI image with enhanced prompts for better readability
            print(f"🎨 Generating enhanced AI educational image...")
            ai_image_path = self.ai_image_generator.generate_educational_image(
                topic=question,
                key_concepts=key_concepts,
                style="ultra-clear educational infographic"
            )
            
            if ai_image_path:
                print(f"✅ High-quality AI image generated with readable text overlay!")
                visualizations['ai_image'] = Path(ai_image_path)
            else:
                print(f"⚠️ AI image generation failed")
            
            return visualizations
            
        except Exception as e:
            print(f"❌ Error in visualization pipeline: {e}")
            return visualizations
    
    def _extract_steps(self, text: str) -> List[str]:
        """Extract steps from text"""
        steps = []
        lines = text.split('\n')
        for line in lines:
            line = line.strip()
            if line and (line[0].isdigit() or line.startswith('-') or line.startswith('•')):
                clean_step = line.lstrip('0123456789.-•) ').strip()
                if clean_step and len(clean_step) < 100:
                    steps.append(clean_step)
        return steps[:6]  # Limit to 6 steps
    
    def _extract_timeline_events(self, text: str) -> List[Dict[str, str]]:
        """Extract timeline events from text"""
        # Simplified extraction - in practice, use more sophisticated NLP
        events = []
        
        # Look for year patterns
        year_pattern = r'\b(1[0-9]{3}|20[0-2][0-9])\b'
        matches = re.finditer(year_pattern, text)
        
        for match in matches:
            year = match.group()
            start = max(0, match.start() - 50)
            end = min(len(text), match.end() + 50)
            context = text[start:end].strip()
            
            events.append({
                "date": year,
                "event": context[:50] + "..."
            })
            
            if len(events) >= 5:
                break
        
        return events
    
    def _extract_related_concepts(self, text: str) -> List[str]:
        """Extract related concepts from text"""
        # Simplified extraction - look for capitalized phrases or key terms
        
        # Find capitalized words/phrases
        pattern = r'\b[A-Z][a-z]+(?:\s+[A-Z][a-z]+)*\b'
        matches = re.findall(pattern, text)
        
        # Get unique concepts
        concepts = list(set(matches))[:6]
        return concepts if concepts else ["Concept 1", "Concept 2", "Concept 3"]
    
    def _extract_function(self, text: str) -> Optional[str]:
        """Extract mathematical function from text"""
        
        # Look for common function patterns
        patterns = [
            r'y\s*=\s*([^,\n]+)',
            r'f\(x\)\s*=\s*([^,\n]+)',
        ]
        
        for pattern in patterns:
            match = re.search(pattern, text)
            if match:
                func = match.group(1).strip()
                # Convert to Python-compatible format
                func = func.replace('^', '**').replace('sin', 'np.sin').replace('cos', 'np.cos')
                return func
        
        return None
    
    def get_statistics(self) -> Dict[str, any]:
        """Get system statistics"""
        return {
            "total_documents": self.embedding_manager.get_collection_count(),
            "embedding_model": EMBEDDING_MODEL,
            "llm_provider": LLM_PROVIDER,
            "llm_model": LLM_MODEL,
            "supported_languages": SUPPORTED_LANGUAGES,
            "difficulty_levels": DIFFICULTY_LEVELS
        }
    
    def clear_database(self):
        """Clear all documents from vector database"""
        self.embedding_manager.delete_collection()
        print("Vector database cleared")
