#!/usr/bin/env python3
"""
Visual Learning Assistant - Command Line Interface
"""

import argparse
import sys
import asyncio
from pathlib import Path
from rag_pipeline import RAGPipeline
from config import DIFFICULTY_LEVELS, SUPPORTED_LANGUAGES

# Fix Windows asyncio socket shutdown error
if sys.platform == 'win32':
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())


def main():
    parser = argparse.ArgumentParser(
        description="Visual Learning Assistant - RAG-based Educational System"
    )
    
    subparsers = parser.add_subparsers(dest="command", help="Available commands")
    
    # Ingest command
    ingest_parser = subparsers.add_parser("ingest", help="Ingest documents into the system")
    ingest_parser.add_argument("files", nargs="+", type=str, help="Files to ingest")
    
    # Query command
    query_parser = subparsers.add_parser("query", help="Query the system")
    query_parser.add_argument("question", type=str, help="Question to ask")
    query_parser.add_argument(
        "--difficulty",
        type=str,
        default="undergraduate",
        choices=DIFFICULTY_LEVELS,
        help="Difficulty level"
    )
    query_parser.add_argument(
        "--language",
        type=str,
        default="en",
        choices=SUPPORTED_LANGUAGES,
        help="Response language"
    )
    query_parser.add_argument(
        "--no-viz",
        action="store_true",
        help="Disable visualization generation"
    )
    query_parser.add_argument(
        "--results",
        type=int,
        default=None,
        help="Number of search results to retrieve"
    )
    
    # Stats command
    subparsers.add_parser("stats", help="Show system statistics")
    
    # Clear command
    subparsers.add_parser("clear", help="Clear the vector database")
    
    # Server command
    server_parser = subparsers.add_parser("serve", help="Start the API server")
    server_parser.add_argument("--host", type=str, default="0.0.0.0", help="Host address")
    server_parser.add_argument("--port", type=int, default=8000, help="Port number")
    
    args = parser.parse_args()
    
    # Initialize pipeline
    rag = RAGPipeline()
    
    if args.command == "ingest":
        print("=" * 60)
        print("INGESTING DOCUMENTS")
        print("=" * 60)
        
        file_paths = [Path(f) for f in args.files]
        results = rag.ingest_multiple_documents(file_paths)
        
        for result in results:
            print(f"\n{result['filename']}:")
            if result['status'] == 'success':
                print(f"  ✓ Successfully ingested {result['chunks']} chunks")
            else:
                print(f"  ✗ Error: {result.get('error', 'Unknown error')}")
    
    elif args.command == "query":
        print("=" * 60)
        print("QUERYING SYSTEM")
        print("=" * 60)
        print(f"\nQuestion: {args.question}")
        print(f"Difficulty: {args.difficulty}")
        print(f"Language: {args.language}\n")
        
        result = rag.query(
            question=args.question,
            difficulty_level=args.difficulty,
            language=args.language,
            n_results=args.results,
            create_visualization=not args.no_viz
        )
        
        if result['status'] == 'success':
            print("\n" + "=" * 60)
            print("EXPLANATION")
            print("=" * 60)
            print(result['explanation'])
            
            print("\n" + "=" * 60)
            print(f"SOURCES ({len(result['sources'])})")
            print("=" * 60)
            for i, source in enumerate(result['sources'], 1):
                print(f"\n[{i}] Relevance: {source['relevance_score']:.2%}")
                print(f"    {source['text']}")
                print(f"    File: {source['metadata'].get('filename', 'Unknown')}")
            
            if result.get('visualization'):
                print("\n" + "=" * 60)
                print("VISUALIZATION")
                print("=" * 60)
                print(f"Saved at: {result['visualization']}")
        else:
            print(f"\n✗ {result.get('message', 'Query failed')}")
    
    elif args.command == "stats":
        print("=" * 60)
        print("SYSTEM STATISTICS")
        print("=" * 60)
        
        stats = rag.get_statistics()
        print(f"\nTotal Documents: {stats['total_documents']}")
        print(f"Embedding Model: {stats['embedding_model']}")
        print(f"LLM Provider: {stats['llm_provider']}")
        print(f"LLM Model: {stats['llm_model']}")
        print(f"\nSupported Languages: {', '.join(stats['supported_languages'])}")
        print(f"Difficulty Levels: {', '.join(stats['difficulty_levels'])}")
    
    elif args.command == "clear":
        print("=" * 60)
        print("CLEARING DATABASE")
        print("=" * 60)
        
        confirm = input("\nAre you sure you want to clear the database? (yes/no): ")
        if confirm.lower() == "yes":
            rag.clear_database()
            print("\n✓ Database cleared successfully")
        else:
            print("\n✗ Operation cancelled")
    
    elif args.command == "serve":
        print("=" * 60)
        print("STARTING API SERVER")
        print("=" * 60)
        print(f"\nHost: {args.host}")
        print(f"Port: {args.port}")
        print(f"\nAPI Documentation: http://{args.host}:{args.port}/docs")
        print("\nPress Ctrl+C to stop the server\n")
        
        import uvicorn
        from api_server import app
        
        uvicorn.run(app, host=args.host, port=args.port)
    
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
