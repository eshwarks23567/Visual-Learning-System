# Fix TensorFlow compatibility with Python 3.13
import os
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '3'  # Suppress TF warnings
os.environ['TF_ENABLE_ONEDNN_OPTS'] = '0'  # Disable OneDNN
os.environ['TRANSFORMERS_NO_TF'] = '1'  # Force transformers to skip TensorFlow

from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.responses import JSONResponse, FileResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
from pathlib import Path
import shutil
import sys
import asyncio
from rag_pipeline import RAGPipeline
from config import SUPPORTED_FILE_TYPES, VISUALIZATIONS_DIR, UPLOADS_DIR
from content_filter import ContentFilter

# Fix Windows asyncio socket shutdown error
if sys.platform == 'win32':
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())

app = FastAPI(
    title="Visual Learning Assistant API",
    description="RAG-based educational system with multimodal visualization",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize RAG pipeline
rag_pipeline = RAGPipeline()

# Initialize content filter
content_filter = ContentFilter()

# In-memory conversation storage (session_id -> conversation history)
conversation_storage = {}


# Request/Response Models
class QueryRequest(BaseModel):
    question: str
    difficulty_level: str = "undergraduate"
    language: str = "en"
    n_results: Optional[int] = None
    create_visualization: bool = True
    session_id: Optional[str] = None  # NEW: For conversation context
    conversation_history: Optional[List[dict]] = None  # NEW: Previous messages


class QueryResponse(BaseModel):
    query: str
    explanation: str
    difficulty_level: str
    language: str
    sources: List[dict]
    visualization: Optional[str] = None
    status: str


# API Endpoints

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Visual Learning Assistant API",
        "version": "1.0.0",
        "docs": "/docs"
    }


@app.post("/upload/document")
async def upload_document(file: UploadFile = File(...)):
    """Upload and ingest a single document"""
    
    # Validate file type
    file_ext = Path(file.filename).suffix.lower()
    if file_ext not in SUPPORTED_FILE_TYPES:
        raise HTTPException(
            status_code=400,
            detail=f"Unsupported file type. Supported: {SUPPORTED_FILE_TYPES}"
        )
    
    # Save uploaded file
    file_path = UPLOADS_DIR / file.filename
    try:
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        
        print(f"Processing document: {file.filename}")
        # Ingest document (extracts text, chunks, embeds, stores)
        result = rag_pipeline.ingest_document(file_path)
        
        return JSONResponse(
            status_code=200,
            content={
                "message": f"Document '{file.filename}' uploaded and processed successfully!",
                "filename": result.get("filename"),
                "chunks_created": result.get("chunks", 0),
                "status": result.get("status"),
                "details": f"Extracted and stored {result.get('chunks', 0)} text chunks in vector database"
            }
        )
    
    except Exception as e:
        print(f"Error processing document: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Processing error: {str(e)}")
    
    finally:
        await file.close()


@app.post("/summarize/document")
async def summarize_document(file: UploadFile = File(...)):
    """Upload document and get immediate summary with visualization"""
    
    # Validate file type
    file_ext = Path(file.filename).suffix.lower()
    if file_ext not in SUPPORTED_FILE_TYPES:
        raise HTTPException(
            status_code=400,
            detail=f"Unsupported file type. Supported: {SUPPORTED_FILE_TYPES}"
        )
    
    # Save uploaded file
    file_path = UPLOADS_DIR / file.filename
    try:
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        
        print(f"Processing and summarizing document: {file.filename}")
        
        # CLEAR OLD DOCUMENTS FIRST to prevent contamination
        print("🗑️  Clearing old documents from database...")
        rag_pipeline.embedding_manager.clear_collection()
        print("✅ Database cleared - ready for new document")
        
        # Ingest NEW document
        ingest_result = rag_pipeline.ingest_document(file_path)
        
        # Check if document was successfully ingested
        if ingest_result.get("status") == "error" or ingest_result.get("chunks", 0) == 0:
            error_msg = ingest_result.get("error", "Failed to extract content from document")
            print(f"❌ Document processing error: {error_msg}")
            raise HTTPException(
                status_code=400,
                detail=f"Could not process document: {error_msg}"
            )
        
        # Create a structured summary prompt for concise, point-wise output
        summary_question = f"""Summarize the document '{file.filename}' in a concise, structured format:

**Introduction:** (1-2 sentences about what the document is)

**Main Topics:**
• First key topic with brief description
• Second key topic with brief description
• Third key topic with brief description
(Add more as needed)

**Key Concepts:**
• Concept 1: Brief explanation
• Concept 2: Brief explanation
• Concept 3: Brief explanation

**Conclusion:** (1-2 sentences summarizing the significance)

Keep it clear, concise, and well-organized with bullet points."""
        
        # Generate automatic summary with higher retrieval count to ensure we get content from this doc
        summary_result = rag_pipeline.query(
            question=summary_question,
            difficulty_level="undergraduate",
            language="en",
            n_results=10,  # Get more chunks to ensure we capture this document's content
            create_visualization=True
        )
        
        # Debug: Print what we're returning
        explanation_text = summary_result.get("explanation", "")
        print(f"📝 Generated explanation length: {len(explanation_text)} characters")
        print(f"📝 First 200 chars of explanation: {explanation_text[:200]}...")
        
        response_data = {
            "message": f"Document '{file.filename}' processed and summarized!",
            "filename": ingest_result.get("filename"),
            "chunks_created": ingest_result.get("chunks", 0),
            "summary": explanation_text,
            "visualization": summary_result.get("visualization"),
            "sources": summary_result.get("sources", []),
            "status": "success"
        }
        
        print(f"✅ Returning response with summary: {len(response_data['summary'])} chars")
        
        return JSONResponse(
            status_code=200,
            content=response_data
        )
    
    except Exception as e:
        print(f"Error summarizing document: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Summarization error: {str(e)}")
        print(f"Error processing document: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Processing error: {str(e)}")
    
    finally:
        await file.close()


@app.post("/upload/documents")
async def upload_multiple_documents(files: List[UploadFile] = File(...)):
    """Upload and ingest multiple documents"""
    
    results = []
    file_paths = []
    
    for file in files:
        file_ext = Path(file.filename).suffix.lower()
        if file_ext not in SUPPORTED_FILE_TYPES:
            results.append({
                "filename": file.filename,
                "status": "error",
                "error": f"Unsupported file type: {file_ext}"
            })
            continue
        
        file_path = UPLOADS_DIR / file.filename
        try:
            with open(file_path, "wb") as buffer:
                shutil.copyfileobj(file.file, buffer)
            file_paths.append(file_path)
        except Exception as e:
            results.append({
                "filename": file.filename,
                "status": "error",
                "error": str(e)
            })
        finally:
            file.file.close()
    
    # Ingest all successfully uploaded files
    if file_paths:
        ingest_results = rag_pipeline.ingest_multiple_documents(file_paths)
        results.extend(ingest_results)
    
    return JSONResponse(
        status_code=200,
        content={
            "message": f"Processed {len(files)} files",
            "results": results
        }
    )


@app.post("/query", response_model=QueryResponse)
async def query_system(request: QueryRequest):
    """Query the system - generates explanation with conversation context"""
    
    try:
        # ✅ CONTENT MODERATION - Check for inappropriate content
        is_inappropriate, reason = content_filter.is_inappropriate(request.question)
        if is_inappropriate:
            rejection_message = content_filter.get_rejection_message(reason)
            print(f"🚫 Blocked inappropriate query: {reason}")
            return JSONResponse(
                status_code=200,  # Return 200 but with rejection message
                content={
                    "query": request.question,
                    "explanation": rejection_message,
                    "difficulty_level": request.difficulty_level,
                    "language": request.language,
                    "sources": [],
                    "visualization": None,
                    "status": "blocked"
                }
            )
        
        # 🆕 BUILD CONVERSATION CONTEXT
        conversation_context = []
        
        # Get conversation history from session storage or request
        if request.session_id and request.session_id in conversation_storage:
            conversation_context = conversation_storage[request.session_id][-5:]  # Last 5 exchanges
            print(f"💬 Using stored conversation: {len(conversation_context)} previous exchanges")
            for i, msg in enumerate(conversation_context):
                print(f"  [{i}] {msg.get('role')}: {msg.get('content', '')[:50]}...")
        elif request.conversation_history:
            conversation_context = request.conversation_history[-5:]  # Last 5 from client
            print(f"💬 Using client conversation: {len(conversation_context)} previous exchanges")
            for i, msg in enumerate(conversation_context):
                print(f"  [{i}] {msg.get('role')}: {msg.get('content', '')[:50]}...")
        else:
            print(f"💬 No conversation history - fresh query")
        
        # Generate explanation with conversation context
        print(f"\n💬 Generating contextualized explanation for: {request.question}")
        if conversation_context:
            print(f"📜 Context: {len(conversation_context)} previous messages")
        
        explanation_result = rag_pipeline.llm_generator.generate_explanation(
            query=request.question,
            context=[],  # Empty document context
            difficulty_level=request.difficulty_level,
            language=request.language,
            conversation_history=conversation_context  # NEW: Pass conversation
        )
        
        result = {
            "query": request.question,
            "explanation": explanation_result["explanation"],
            "difficulty_level": request.difficulty_level,
            "language": request.language,
            "sources": [],  # No sources since we're not searching documents
            "status": "success"
        }
        
        # 🆕 STORE CONVERSATION
        if request.session_id:
            if request.session_id not in conversation_storage:
                conversation_storage[request.session_id] = []
            
            # Add this exchange to history
            conversation_storage[request.session_id].append({
                "role": "user",
                "content": request.question
            })
            conversation_storage[request.session_id].append({
                "role": "assistant",
                "content": explanation_result["explanation"]
            })
            
            # Keep only last 10 exchanges (20 messages)
            if len(conversation_storage[request.session_id]) > 20:
                conversation_storage[request.session_id] = conversation_storage[request.session_id][-20:]
            
            print(f"💾 Stored conversation: {len(conversation_storage[request.session_id])} total messages")
        
        # Create visualization
        if request.create_visualization:
            print("Creating visualization...")
            viz_result = rag_pipeline._create_appropriate_visualization(
                request.question,
                explanation_result["explanation"]
            )
            # Extract the filename from the visualization result
            if viz_result and viz_result.get('ai_image'):
                ai_image_path = str(viz_result['ai_image'])
                # Get just the filename (last part of the path)
                filename = ai_image_path.replace('\\', '/').split('/')[-1]
                # Return path that matches the endpoint route
                result["visualization"] = f"visualization/{filename}"
                print(f"✅ Visualization ready: visualization/{filename}")
        
        return JSONResponse(status_code=200, content=result)
    
    except Exception as e:
        print(f"Error in query: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/query/simple")
async def simple_query(
    question: str,
    difficulty_level: str = "undergraduate",
    language: str = "en"
):
    """Simple query endpoint (GET request)"""
    
    try:
        result = rag_pipeline.query(
            question=question,
            difficulty_level=difficulty_level,
            language=language,
            create_visualization=True
        )
        
        return JSONResponse(status_code=200, content=result)
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/visualization/{filename}")
async def get_visualization(filename: str):
    """Retrieve a generated visualization"""
    
    file_path = VISUALIZATIONS_DIR / filename
    
    if not file_path.exists():
        raise HTTPException(status_code=404, detail="Visualization not found")
    
    return FileResponse(file_path)


@app.get("/statistics")
async def get_statistics():
    """Get system statistics"""
    
    try:
        stats = rag_pipeline.get_statistics()
        return JSONResponse(status_code=200, content=stats)
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.delete("/database/clear")
async def clear_database():
    """Clear the entire vector database"""
    
    try:
        rag_pipeline.clear_database()
        return JSONResponse(
            status_code=200,
            content={"message": "Database cleared successfully"}
        )
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    
    return {
        "status": "healthy",
        "documents_count": rag_pipeline.embedding_manager.get_collection_count()
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
