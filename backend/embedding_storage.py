# Fix Python 3.13 compatibility issues
import os
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '3'
os.environ['TF_ENABLE_ONEDNN_OPTS'] = '0'
os.environ['TRANSFORMERS_NO_TF'] = '1'

from typing import List, Dict, Any, Optional
from sentence_transformers import SentenceTransformer
import chromadb
from chromadb.config import Settings
from config import EMBEDDING_MODEL, VECTOR_DB_DIR, COLLECTION_NAME, TOP_K_RESULTS
import uuid
import numpy as np
import sys
from pathlib import Path


class EmbeddingManager:
    """Handles embedding generation and vector database operations"""
    
    def __init__(self):
        self.model = SentenceTransformer(EMBEDDING_MODEL)
        self.client = chromadb.PersistentClient(
            path=str(VECTOR_DB_DIR),
            settings=Settings(anonymized_telemetry=False)
        )
        self.collection = self._get_or_create_collection()
    
    def _get_or_create_collection(self):
        """Get existing collection or create new one"""
        try:
            collection = self.client.get_collection(name=COLLECTION_NAME)
        except:
            collection = self.client.create_collection(
                name=COLLECTION_NAME,
                metadata={"hnsw:space": "cosine"}
            )
        return collection
    
    def generate_embeddings(self, texts: List[str]) -> List[List[float]]:
        """Generate embeddings for a list of texts"""
        embeddings = self.model.encode(
            texts,
            show_progress_bar=False,
            convert_to_numpy=True
        )
        return embeddings.tolist()
    
    def add_documents(self, documents: List[Dict[str, any]]) -> List[str]:
        """Add documents to the vector database"""
        texts = [doc["text"] for doc in documents]
        embeddings = self.generate_embeddings(texts)
        
        # Generate unique IDs
        ids = [str(uuid.uuid4()) for _ in documents]
        
        # Prepare metadata
        metadatas = [doc["metadata"] for doc in documents]
        
        # Add to collection
        self.collection.add(
            embeddings=embeddings,
            documents=texts,
            metadatas=metadatas,
            ids=ids
        )
        
        return ids
    
    def search(self, query: str, n_results: int = None) -> Dict[str, any]:
        """Search for similar documents"""
        n_results = n_results or TOP_K_RESULTS
        
        # Generate query embedding
        query_embedding = self.generate_embeddings([query])[0]
        
        # Search in collection
        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=n_results
        )
        
        return {
            "documents": results["documents"][0],
            "metadatas": results["metadatas"][0],
            "distances": results["distances"][0],
            "ids": results["ids"][0]
        }
    
    def delete_collection(self):
        """Delete the entire collection"""
        self.client.delete_collection(name=COLLECTION_NAME)
        self.collection = self._get_or_create_collection()
    
    def clear_collection(self):
        """Clear all documents from collection without deleting it"""
        try:
            # Get all document IDs
            all_results = self.collection.get()
            if all_results and all_results.get('ids'):
                doc_ids = all_results['ids']
                if doc_ids:
                    self.collection.delete(ids=doc_ids)
                    print(f"✅ Cleared {len(doc_ids)} documents from collection")
                else:
                    print("✅ Collection already empty")
            else:
                print("✅ Collection already empty")
        except Exception as e:
            print(f"⚠️  Error clearing collection: {e}")
            # If clearing fails, delete and recreate collection
            self.delete_collection()
    
    def get_collection_count(self) -> int:
        """Get number of documents in collection"""
        return self.collection.count()
    
    def update_document(self, doc_id: str, text: str, metadata: Dict):
        """Update an existing document"""
        embedding = self.generate_embeddings([text])[0]
        
        self.collection.update(
            ids=[doc_id],
            embeddings=[embedding],
            documents=[text],
            metadatas=[metadata]
        )
    
    def delete_documents(self, doc_ids: List[str]):
        """Delete specific documents by ID"""
        self.collection.delete(ids=doc_ids)
    
    def search_with_filter(self, query: str, metadata_filter: Dict, n_results: int = None) -> Dict[str, any]:
        """Search with metadata filtering"""
        n_results = n_results or TOP_K_RESULTS
        query_embedding = self.generate_embeddings([query])[0]
        
        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=n_results,
            where=metadata_filter
        )
        
        return {
            "documents": results["documents"][0],
            "metadatas": results["metadatas"][0],
            "distances": results["distances"][0],
            "ids": results["ids"][0]
        }
