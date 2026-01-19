import re
from pathlib import Path
from typing import List, Dict, Any, Optional
import os
import sys
import io

# Basic imports
from bs4 import BeautifulSoup
import markdown

# Enhanced PDF processing
try:
    import fitz  # PyMuPDF
    PYMUPDF_AVAILABLE = True
except ImportError:
    PYMUPDF_AVAILABLE = False
    print("⚠️ PyMuPDF not available - install for better PDF extraction")

try:
    import pdfplumber
    PDFPLUMBER_AVAILABLE = True
except ImportError:
    PDFPLUMBER_AVAILABLE = False
    print("⚠️ pdfplumber not available - install for table extraction")

# Fallback to PyPDF2
try:
    from PyPDF2 import PdfReader
    PYPDF2_AVAILABLE = True
except ImportError:
    PYPDF2_AVAILABLE = False

# OCR support for image-based PDFs
try:
    import pytesseract
    from pdf2image import convert_from_path
    from PIL import Image
    
    # Set Tesseract path for Windows
    tesseract_path = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
    if os.path.exists(tesseract_path):
        pytesseract.pytesseract.tesseract_cmd = tesseract_path
        print(f"✅ OCR support enabled (Tesseract found at {tesseract_path})")
    else:
        print("⚠️ Tesseract not found at default location - OCR may not work")
    
    OCR_AVAILABLE = True
except ImportError:
    OCR_AVAILABLE = False
    print("⚠️ OCR not available - install pytesseract and pdf2image for image-based PDFs")

# DOCX processing
try:
    from docx import Document
    DOCX_AVAILABLE = True
except ImportError:
    DOCX_AVAILABLE = False

# Advanced text splitting
try:
    from langchain_text_splitters import RecursiveCharacterTextSplitter
    LANGCHAIN_AVAILABLE = True
except ImportError:
    LANGCHAIN_AVAILABLE = False
    print("⚠️ LangChain text splitters not available - using basic chunking")

from config import SUPPORTED_FILE_TYPES, CHUNK_SIZE, CHUNK_OVERLAP


class DocumentProcessor:
    """Handles ingestion and preprocessing of educational documents with advanced extraction"""
    
    def __init__(self, extract_tables: bool = True, use_ocr: bool = True):
        """
        Initialize document processor with advanced extraction capabilities
        
        Args:
            extract_tables: Extract tables from PDFs (requires pdfplumber)
            use_ocr: Use OCR for image-based PDFs (requires pytesseract)
        """
        self.supported_types = SUPPORTED_FILE_TYPES
        self.extract_tables = extract_tables and PDFPLUMBER_AVAILABLE
        self.use_ocr = use_ocr and OCR_AVAILABLE
        
        # Initialize text splitter if available
        if LANGCHAIN_AVAILABLE:
            self.text_splitter = RecursiveCharacterTextSplitter(
                chunk_size=CHUNK_SIZE,
                chunk_overlap=CHUNK_OVERLAP,
                separators=["\n\n", "\n", ". ", " ", ""],
                length_function=len,
            )
        else:
            self.text_splitter = None
    
    def process_file(self, file_path: Path) -> Dict[str, any]:
        """Process a file and extract text content with enhanced techniques"""
        suffix = file_path.suffix.lower()
        
        if suffix not in self.supported_types:
            raise ValueError(f"Unsupported file type: {suffix}")
        
        print(f"📄 Processing {file_path.name}...")
        
        if suffix == ".pdf":
            return self._process_pdf_enhanced(file_path)
        elif suffix == ".docx":
            return self._process_docx_enhanced(file_path)
        elif suffix == ".txt":
            return self._process_txt(file_path)
        elif suffix == ".md":
            return self._process_markdown(file_path)
        elif suffix == ".html":
            return self._process_html(file_path)
    
    def _process_pdf_enhanced(self, file_path: Path) -> Dict[str, any]:
        """
        Enhanced PDF extraction with multiple advanced strategies:
        1. PyMuPDF (fitz) - Best quality, preserves layout
        2. pdfplumber - Excellent for tables and structured data
        3. PyPDF2 - Fallback
        """
        metadata = {
            "filename": file_path.name,
            "type": "pdf",
            "extraction_method": "unknown"
        }
        
        text = ""
        tables = []
        
        # Strategy 1: Try PyMuPDF first (best quality with layout analysis)
        if PYMUPDF_AVAILABLE:
            try:
                doc = fitz.open(str(file_path))
                metadata["pages"] = len(doc)
                
                for page_num, page in enumerate(doc):
                    # Extract text with layout preservation using blocks
                    blocks = page.get_text("dict")["blocks"]
                    page_text = self._extract_text_with_layout(blocks)
                    
                    # If no text found with layout, try simple extraction
                    if not page_text.strip():
                        page_text = page.get_text("text", sort=True)
                    
                    text += f"\n--- Page {page_num + 1} ---\n{page_text}"
                
                doc.close()
                metadata["extraction_method"] = "PyMuPDF+Layout"
                print(f"✅ Extracted {len(text)} chars using PyMuPDF with layout analysis")
                
            except Exception as e:
                print(f"⚠️ PyMuPDF extraction failed: {e}")
                text = ""
        
        # Strategy 2: Try pdfplumber for tables and structured content
        # ALWAYS use pdfplumber as it's more reliable for complex PDFs
        if PDFPLUMBER_AVAILABLE:
            try:
                pdfplumber_text = ""
                with pdfplumber.open(str(file_path)) as pdf:
                    metadata["pages"] = len(pdf.pages)
                    
                    for page_num, page in enumerate(pdf.pages):
                        # ALWAYS extract text from pdfplumber (more reliable)
                        page_text = page.extract_text()
                        if page_text and page_text.strip():
                            pdfplumber_text += f"\n--- Page {page_num + 1} ---\n{page_text}"
                        
                        # Extract tables with improved formatting
                        if self.extract_tables:
                            page_tables = page.extract_tables()
                            if page_tables:
                                for table_idx, table in enumerate(page_tables):
                                    if table and len(table) > 0:
                                        tables.append({
                                            "page": page_num + 1,
                                            "table_index": table_idx,
                                            "data": table
                                        })
                                        pdfplumber_text += f"\n--- Table {table_idx + 1} on Page {page_num + 1} ---\n"
                                        pdfplumber_text += self._format_table_enhanced(table)
                
                # Use pdfplumber text if it extracted more content than PyMuPDF
                if len(pdfplumber_text) > len(text):
                    print(f"✅ pdfplumber extracted more content ({len(pdfplumber_text)} vs {len(text)} chars) - using pdfplumber")
                    text = pdfplumber_text
                    metadata["extraction_method"] = "pdfplumber"
                
                if tables:
                    metadata["tables_found"] = len(tables)
                    print(f"✅ Extracted {len(tables)} tables using pdfplumber")
                
            except Exception as e:
                print(f"⚠️ pdfplumber extraction failed: {e}")
        
        # Strategy 3: Fallback to PyPDF2
        if not text.strip() and PYPDF2_AVAILABLE:
            try:
                reader = PdfReader(str(file_path))
                metadata["pages"] = len(reader.pages)
                
                for page_num, page in enumerate(reader.pages):
                    page_text = page.extract_text()
                    text += f"\n--- Page {page_num + 1} ---\n{page_text}"
                
                metadata["extraction_method"] = "PyPDF2"
                print(f"✅ Extracted {len(text)} chars using PyPDF2")
                
            except Exception as e:
                print(f"⚠️ PyPDF2 extraction failed: {e}")
        
        # Strategy 4: OCR for image-based PDFs (slides, scanned documents)
        # Only use OCR if we got very little text (< 1000 chars suggests image-based PDF)
        if self.use_ocr and len(text.strip()) < 1000:
            print(f"⚠️ Low text content ({len(text)} chars) - PDF may be image-based")
            print("🔍 Attempting OCR extraction...")
            try:
                ocr_text = self._extract_text_with_ocr(file_path)
                if len(ocr_text) > len(text):
                    print(f"✅ OCR extracted more content ({len(ocr_text)} vs {len(text)} chars) - using OCR")
                    text = ocr_text
                    metadata["extraction_method"] = "OCR (pytesseract)"
                else:
                    print(f"⚠️ OCR didn't find more text ({len(ocr_text)} chars)")
            except Exception as e:
                print(f"⚠️ OCR extraction failed: {e}")
        
        # Clean and validate
        text = self._clean_text(text)
        
        if not text.strip():
            print(f"⚠️ No text extracted from PDF!")
            text = f"[Unable to extract text from {file_path.name}]"
        
        return {
            "text": text,
            "metadata": metadata,
            "tables": tables if tables else None
        }
    
    def _format_table(self, table: List[List[str]]) -> str:
        """Format extracted table as readable text (legacy method)"""
        return self._format_table_enhanced(table)
    
    def _format_table_enhanced(self, table: List[List[str]]) -> str:
        """Enhanced table formatting with better alignment and structure"""
        if not table or len(table) == 0:
            return ""
        
        # Clean the table data
        cleaned_table = []
        for row in table:
            clean_row = [str(cell).strip() if cell else "" for cell in row]
            # Skip completely empty rows
            if any(cell for cell in clean_row):
                cleaned_table.append(clean_row)
        
        if not cleaned_table:
            return ""
        
        # Calculate column widths
        num_cols = max(len(row) for row in cleaned_table)
        col_widths = [0] * num_cols
        
        for row in cleaned_table:
            for i, cell in enumerate(row):
                if i < num_cols:
                    col_widths[i] = max(col_widths[i], len(cell))
        
        # Format table with alignment
        formatted = []
        for row_idx, row in enumerate(cleaned_table):
            # Pad row to match num_cols
            padded_row = row + [""] * (num_cols - len(row))
            # Format each cell with padding
            formatted_row = " | ".join(
                cell.ljust(col_widths[i]) for i, cell in enumerate(padded_row)
            )
            formatted.append(formatted_row)
            
            # Add separator after header (first row)
            if row_idx == 0 and len(cleaned_table) > 1:
                separator = "-+-".join("-" * width for width in col_widths)
                formatted.append(separator)
        
        return "\n".join(formatted) + "\n"
    
    def _extract_text_with_layout(self, blocks: List[Dict]) -> str:
        """
        Extract text from PyMuPDF blocks while preserving layout structure
        Identifies headers, paragraphs, and maintains proper spacing
        """
        text_parts = []
        prev_block_bottom = 0
        
        for block in blocks:
            if block.get("type") == 0:  # Text block
                # Get block position and text
                bbox = block.get("bbox", [])
                if len(bbox) < 4:
                    continue
                
                block_top = bbox[1]
                block_bottom = bbox[3]
                
                # Check for significant vertical gap (new section)
                if prev_block_bottom > 0 and block_top - prev_block_bottom > 20:
                    text_parts.append("\n")
                
                # Extract text from lines
                lines = block.get("lines", [])
                for line in lines:
                    spans = line.get("spans", [])
                    line_text = ""
                    is_header = False
                    
                    for span in spans:
                        span_text = span.get("text", "")
                        font_size = span.get("size", 0)
                        font_flags = span.get("flags", 0)
                        
                        # Detect headers (larger font or bold)
                        if font_size > 14 or (font_flags & 2**4):  # Bold flag
                            is_header = True
                        
                        line_text += span_text
                    
                    # Format headers with markdown
                    if is_header and line_text.strip():
                        text_parts.append(f"\n## {line_text.strip()}\n")
                    elif line_text.strip():
                        text_parts.append(line_text.strip())
                
                prev_block_bottom = block_bottom
        
        return "\n".join(text_parts)
    
    def _extract_text_with_ocr(self, file_path: Path) -> str:
        """
        Extract text from image-based PDF using OCR (Tesseract)
        Ideal for scanned documents, slides, and presentations
        """
        if not OCR_AVAILABLE:
            print("⚠️ OCR not available - install pytesseract and pdf2image")
            return ""
        
        try:
            # Find Poppler installation (try common locations)
            home_dir = os.path.expanduser("~")
            poppler_paths = [
                # Check Downloads folder first (common for manual installs)
                os.path.join(home_dir, r"Downloads\poppler-25.07.0\Library\bin"),
                os.path.join(home_dir, r"Downloads\Release-25.07.0-0\poppler-25.07.0\Library\bin"),
                os.path.join(home_dir, r"Downloads\poppler-25.01.0\Library\bin"),
                os.path.join(home_dir, r"Downloads\Release-24.08.0-0\poppler-24.08.0\Library\bin"),
                # Then check Program Files
                r"C:\Program Files\poppler\Library\bin",
                r"C:\Program Files\poppler-25.07.0\Library\bin",
                r"C:\Program Files\poppler-25.01.0\Library\bin",
                r"C:\Program Files\poppler-24.08.0\Library\bin",
                r"C:\poppler\Library\bin",
            ]
            
            poppler_path = None
            print("   Searching for Poppler installation...")
            for path in poppler_paths:
                if path and os.path.exists(path):
                    poppler_path = path
                    print(f"   ✅ Found Poppler at: {poppler_path}")
                    break
                elif path:
                    print(f"   ❌ Not found: {path}")
            
            if not poppler_path:
                print("   ⚠️ Poppler not found in any standard location")
            
            # Convert PDF pages to images
            print("📷 Converting PDF pages to images...")
            try:
                if poppler_path:
                    print(f"   Using Poppler at: {poppler_path}")
                    images = convert_from_path(str(file_path), dpi=300, poppler_path=poppler_path)
                else:
                    print("   Using Poppler from system PATH")
                    images = convert_from_path(str(file_path), dpi=300)
            except Exception as e:
                print(f"⚠️ pdf2image error: {e}")
                print("   Poppler may not be installed or not in PATH")
                print("   Download from: https://github.com/oschwartz10612/poppler-windows/releases/")
                return ""
            
            print(f"✅ Converted {len(images)} pages to images")
            
            text_parts = []
            for page_num, image in enumerate(images, 1):
                print(f"🔍 Running OCR on page {page_num}/{len(images)}...")
                
                # Run Tesseract OCR
                page_text = pytesseract.image_to_string(image, lang='eng')
                
                if page_text.strip():
                    text_parts.append(f"\n--- Page {page_num} (OCR) ---\n{page_text.strip()}")
                    print(f"✅ Page {page_num}: Extracted {len(page_text)} chars")
                else:
                    print(f"⚠️ Page {page_num}: No text found")
            
            full_text = "\n".join(text_parts)
            print(f"✅ OCR completed: {len(full_text)} total chars from {len(images)} pages")
            return full_text
            
        except Exception as e:
            print(f"❌ OCR failed: {e}")
            import traceback
            traceback.print_exc()
            return ""
    
    def _process_pdf(self, file_path: Path) -> Dict[str, any]:
        """Legacy PDF processing - redirects to enhanced version"""
        return self._process_pdf_enhanced(file_path)
    
    def _process_docx_enhanced(self, file_path: Path) -> Dict[str, any]:
        """Enhanced DOCX extraction with tables, headers, and formatting"""
        if not DOCX_AVAILABLE:
            print("⚠️ python-docx not available, using fallback")
            return self._process_txt(file_path)  # Fallback
        
        try:
            doc = Document(str(file_path))
            text_parts = []
            tables_data = []
            
            print(f"📝 DOCX has {len(doc.paragraphs)} paragraphs and {len(doc.tables)} tables")
            
            # Extract paragraphs with style information
            for para in doc.paragraphs:
                if para.text.strip():
                    # Preserve heading structure
                    if para.style.name.startswith('Heading'):
                        level = para.style.name.replace('Heading', '').strip()
                        text_parts.append(f"\n{'#' * int(level if level.isdigit() else 1)} {para.text}\n")
                    else:
                        text_parts.append(para.text)
            
            # Extract tables
            for table_idx, table in enumerate(doc.tables):
                table_data = []
                for row in table.rows:
                    row_data = [cell.text.strip() for cell in row.cells]
                    table_data.append(row_data)
                
                tables_data.append(table_data)
                
                # Add table to text
                text_parts.append(f"\n--- Table {table_idx + 1} ---")
                text_parts.append(self._format_table(table_data))
            
            text = "\n".join(text_parts)
            cleaned_text = self._clean_text(text)
            
            print(f"📝 Extracted {len(cleaned_text)} characters from DOCX")
            if cleaned_text:
                print(f"📝 First 200 chars: {cleaned_text[:200]}")
            
            metadata = {
                "filename": file_path.name,
                "type": "docx",
                "paragraphs": len(doc.paragraphs),
                "tables": len(doc.tables),
                "extraction_method": "python-docx"
            }
            
            # If no text was extracted, provide helpful error
            if not cleaned_text or len(cleaned_text.strip()) == 0:
                print("❌ WARNING: No text content extracted from DOCX file")
                print("   Possible causes:")
                print("   - Document is empty")
                print("   - Document contains only images")
                print("   - Document is corrupted")
                return {
                    "text": "This document appears to be empty or contains no extractable text.",
                    "metadata": metadata,
                    "tables": tables_data if tables_data else None
                }
            
            return {
                "text": cleaned_text,
                "metadata": metadata,
                "tables": tables_data if tables_data else None
            }
            
        except Exception as e:
            print(f"⚠️ Enhanced DOCX extraction failed: {e}")
            import traceback
            traceback.print_exc()
            return self._process_docx(file_path)
    
    def _process_docx(self, file_path: Path) -> Dict[str, any]:
        """Legacy DOCX processing - redirects to enhanced version"""
        return self._process_docx_enhanced(file_path)
    
    def _process_txt(self, file_path: Path) -> Dict[str, any]:
        """Extract text from TXT"""
        with open(file_path, 'r', encoding='utf-8') as f:
            text = f.read()
        
        metadata = {
            "filename": file_path.name,
            "type": "txt"
        }
        
        return {
            "text": self._clean_text(text),
            "metadata": metadata
        }
    
    def _process_markdown(self, file_path: Path) -> Dict[str, any]:
        """Extract text from Markdown"""
        with open(file_path, 'r', encoding='utf-8') as f:
            md_text = f.read()
        
        html = markdown.markdown(md_text)
        soup = BeautifulSoup(html, 'html.parser')
        text = soup.get_text()
        
        metadata = {
            "filename": file_path.name,
            "type": "markdown"
        }
        
        return {
            "text": self._clean_text(text),
            "metadata": metadata
        }
    
    def _process_html(self, file_path: Path) -> Dict[str, any]:
        """Extract text from HTML"""
        with open(file_path, 'r', encoding='utf-8') as f:
            html = f.read()
        
        soup = BeautifulSoup(html, 'html.parser')
        text = soup.get_text()
        
        metadata = {
            "filename": file_path.name,
            "type": "html"
        }
        
        return {
            "text": self._clean_text(text),
            "metadata": metadata
        }
    
    def _clean_text(self, text: str) -> str:
        """Enhanced text cleaning and normalization with better preservation"""
        if not text:
            return ""
        
        # Fix hyphenated words split across lines (common PDF issue)
        text = re.sub(r'(\w)-\s*\n\s*(\w)', r'\1\2', text)
        
        # Fix words split without hyphen (less common but happens)
        text = re.sub(r'(\w)\s*\n\s*(\w)', lambda m: m.group(1) + m.group(2) if m.group(1).islower() else m.group(0), text)
        
        # Remove page headers/footers (common patterns)
        text = re.sub(r'(?m)^\s*(?:Page\s+)?\d+(?:\s*of\s*\d+)?(?:\s*/\s*\d+)?\s*$', '', text)
        text = re.sub(r'(?m)^\s*\d+\s*$', '', text)  # Standalone page numbers
        
        # Remove excessive whitespace while preserving structure
        text = re.sub(r'\n\s*\n\s*\n+', '\n\n', text)  # Multiple newlines -> double newline
        text = re.sub(r'[ \t]+', ' ', text)  # Multiple spaces/tabs -> single space
        text = re.sub(r' \n', '\n', text)  # Remove trailing spaces before newlines
        
        # Remove control characters except newlines and tabs
        text = re.sub(r'[\x00-\x08\x0b-\x0c\x0e-\x1f\x7f-\x9f]', '', text)
        
        # Fix common OCR errors
        text = text.replace('ﬁ', 'fi').replace('ﬂ', 'fl')  # Ligature corrections
        text = text.replace('–', '-').replace('—', '-')  # Normalize dashes
        text = text.replace('"', '"').replace('"', '"')  # Normalize quotes
        text = text.replace(''', "'").replace(''', "'")
        
        # Remove excessive punctuation
        text = re.sub(r'\.{4,}', '...', text)  # Multiple dots -> ellipsis
        text = re.sub(r'-{3,}', '---', text)  # Multiple dashes
        
        # Preserve important mathematical and scientific symbols
        # Keep: letters, numbers, common punctuation, spaces, newlines, tabs
        # Keep: mathematical symbols (±×÷≠≤≥∞√∑∏∫), Greek letters (αβγδεθλμπσΩ)
        # Keep: special chars (—–•·§¶†‡©®™°)
        
        # Fix spacing around punctuation
        text = re.sub(r'\s+([.,;:!?])', r'\1', text)  # Remove space before punctuation
        text = re.sub(r'([.,;:!?])(\w)', r'\1 \2', text)  # Add space after punctuation if missing
        
        return text.strip()
    
    def chunk_text_semantic(self, text: str, chunk_size: int = None, overlap: int = None) -> List[str]:
        """
        Advanced semantic chunking that preserves meaning and topic boundaries
        Uses LangChain's RecursiveCharacterTextSplitter if available, with fallback to smart chunking
        """
        chunk_size = chunk_size or CHUNK_SIZE
        overlap = overlap or CHUNK_OVERLAP
        
        if LANGCHAIN_AVAILABLE and self.text_splitter:
            try:
                # Use semantic chunking with proper separators
                chunks = self.text_splitter.split_text(text)
                print(f"✅ Created {len(chunks)} semantic chunks using LangChain")
                return chunks
            except Exception as e:
                print(f"⚠️ LangChain chunking failed: {e}, using advanced fallback")
        
        # Fallback to topic-aware chunking
        return self._chunk_by_topics(text, chunk_size, overlap)
    
    def _chunk_by_topics(self, text: str, chunk_size: int, overlap: int) -> List[str]:
        """
        Topic-aware chunking that respects document structure
        Identifies sections, paragraphs, and sentences for intelligent splitting
        """
        # First, try to identify major sections (markdown headers, etc.)
        sections = self._split_into_sections(text)
        
        chunks = []
        current_chunk = []
        current_length = 0
        
        for section in sections:
            section_words = section.split()
            section_length = len(section_words)
            
            # If section itself is too large, split it by sentences
            if section_length > chunk_size:
                # Split large section
                section_chunks = self._chunk_by_sentences(section, chunk_size, overlap)
                
                # Add current chunk if exists
                if current_chunk:
                    chunks.append(' '.join(current_chunk))
                    current_chunk = []
                    current_length = 0
                
                # Add section chunks
                chunks.extend(section_chunks)
                
            # If adding this section exceeds chunk_size, save current chunk
            elif current_length + section_length > chunk_size and current_chunk:
                chunks.append(' '.join(current_chunk))
                
                # Keep overlap from previous chunk
                overlap_words = []
                overlap_length = 0
                for prev_section in reversed(current_chunk):
                    words = prev_section.split()
                    if overlap_length + len(words) > overlap:
                        break
                    overlap_words.insert(0, prev_section)
                    overlap_length += len(words)
                
                current_chunk = overlap_words
                current_length = overlap_length
                current_chunk.append(section)
                current_length += section_length
            else:
                # Add section to current chunk
                current_chunk.append(section)
                current_length += section_length
        
        # Add the last chunk
        if current_chunk:
            chunks.append(' '.join(current_chunk))
        
        print(f"✅ Created {len(chunks)} topic-aware chunks")
        return chunks
    
    def _split_into_sections(self, text: str) -> List[str]:
        """
        Split text into logical sections based on structure markers
        Identifies headers, paragraph breaks, and other section boundaries
        """
        sections = []
        
        # Split by markdown headers or document sections
        lines = text.split('\n')
        current_section = []
        
        for line in lines:
            # Check if line is a header or section marker
            is_header = (
                line.strip().startswith('#') or  # Markdown header
                line.strip().startswith('---') or  # Section separator
                (line.isupper() and len(line.strip()) > 5 and len(line.strip()) < 100) or  # ALL CAPS title
                re.match(r'^\d+\.', line.strip())  # Numbered section (1. Introduction)
            )
            
            if is_header and current_section:
                # Save previous section
                section_text = '\n'.join(current_section).strip()
                if section_text:
                    sections.append(section_text)
                current_section = [line]
            else:
                current_section.append(line)
        
        # Add final section
        if current_section:
            section_text = '\n'.join(current_section).strip()
            if section_text:
                sections.append(section_text)
        
        # If no sections found (no headers), split by paragraphs
        if len(sections) <= 1:
            paragraphs = text.split('\n\n')
            sections = [p.strip() for p in paragraphs if p.strip()]
        
        return sections
    
    def _chunk_by_sentences(self, text: str, chunk_size: int, overlap: int) -> List[str]:
        """
        Improved chunking that respects sentence boundaries
        Better than word-based chunking for maintaining context
        """
        # Split into sentences using regex
        sentences = re.split(r'(?<=[.!?])\s+', text)
        
        chunks = []
        current_chunk = []
        current_length = 0
        
        for sentence in sentences:
            sentence_length = len(sentence.split())
            
            # If adding this sentence exceeds chunk_size, save current chunk
            if current_length + sentence_length > chunk_size and current_chunk:
                chunks.append(' '.join(current_chunk))
                
                # Keep overlap sentences for context
                overlap_words = []
                overlap_length = 0
                for prev_sentence in reversed(current_chunk):
                    overlap_length += len(prev_sentence.split())
                    if overlap_length >= overlap:
                        break
                    overlap_words.insert(0, prev_sentence)
                
                current_chunk = overlap_words
                current_length = sum(len(s.split()) for s in current_chunk)
            
            current_chunk.append(sentence)
            current_length += sentence_length
        
        # Add the last chunk
        if current_chunk:
            chunks.append(' '.join(current_chunk))
        
        return chunks
    
    def chunk_text(self, text: str, chunk_size: int = None, overlap: int = None) -> List[str]:
        """Split text into overlapping chunks (redirects to semantic chunking)"""
        return self.chunk_text_semantic(text, chunk_size, overlap)
    
    def extract_metadata_enhanced(self, file_path: Path) -> Dict[str, Any]:
        """Extract comprehensive metadata from document with quality metrics"""
        metadata = {
            "filename": file_path.name,
            "file_size": file_path.stat().st_size,
            "file_type": file_path.suffix.lower(),
        }
        
        # PDF-specific metadata with quality assessment
        if file_path.suffix.lower() == ".pdf" and PYMUPDF_AVAILABLE:
            try:
                doc = fitz.open(str(file_path))
                pdf_meta = doc.metadata
                
                # Extract standard metadata
                metadata.update({
                    "title": pdf_meta.get("title", ""),
                    "author": pdf_meta.get("author", ""),
                    "subject": pdf_meta.get("subject", ""),
                    "keywords": pdf_meta.get("keywords", ""),
                    "creator": pdf_meta.get("creator", ""),
                    "producer": pdf_meta.get("producer", ""),
                    "pages": len(doc),
                })
                
                # Assess document quality
                quality_metrics = self._assess_pdf_quality(doc)
                metadata.update(quality_metrics)
                
                doc.close()
            except Exception as e:
                print(f"⚠️ Could not extract PDF metadata: {e}")
        
        # DOCX-specific metadata
        elif file_path.suffix.lower() == ".docx" and DOCX_AVAILABLE:
            try:
                doc = Document(str(file_path))
                core_props = doc.core_properties
                
                metadata.update({
                    "title": core_props.title or "",
                    "author": core_props.author or "",
                    "subject": core_props.subject or "",
                    "keywords": core_props.keywords or "",
                    "paragraphs": len(doc.paragraphs),
                    "tables": len(doc.tables),
                })
            except Exception as e:
                print(f"⚠️ Could not extract DOCX metadata: {e}")
        
        return metadata
    
    def _assess_pdf_quality(self, doc) -> Dict[str, Any]:
        """
        Assess the quality of PDF for text extraction
        Returns metrics about extractability, scanned content, etc.
        """
        quality = {
            "text_extractable": True,
            "likely_scanned": False,
            "has_images": False,
            "has_tables": False,
            "avg_chars_per_page": 0,
            "quality_score": 0.0  # 0-1 scale
        }
        
        try:
            total_chars = 0
            total_images = 0
            pages_checked = min(5, len(doc))  # Check first 5 pages
            
            for page_num in range(pages_checked):
                page = doc[page_num]
                
                # Count text
                text = page.get_text("text")
                total_chars += len(text)
                
                # Count images
                images = page.get_images()
                total_images += len(images)
            
            # Calculate metrics
            quality["avg_chars_per_page"] = total_chars // pages_checked if pages_checked > 0 else 0
            quality["has_images"] = total_images > 0
            
            # Determine if likely scanned
            if quality["avg_chars_per_page"] < 100 and total_images > 0:
                quality["likely_scanned"] = True
                quality["text_extractable"] = False
                quality["quality_score"] = 0.3
            elif quality["avg_chars_per_page"] < 500:
                quality["quality_score"] = 0.5
            else:
                quality["quality_score"] = 1.0
                
        except Exception as e:
            print(f"⚠️ Quality assessment error: {e}")
        
        return quality
    
    def process_and_chunk(self, file_path: Path, smart_chunking: bool = True) -> List[Dict[str, any]]:
        """
        Process file and return chunked documents with enhanced metadata
        
        Args:
            file_path: Path to document
            smart_chunking: Use topic-aware semantic chunking (recommended)
        """
        doc_data = self.process_file(file_path)
        
        # Use semantic/topic-aware chunking if enabled
        if smart_chunking:
            chunks = self.chunk_text_semantic(doc_data["text"])
        else:
            chunks = self.chunk_text(doc_data["text"])
        
        chunked_docs = []
        for idx, chunk in enumerate(chunks):
            # Add quality metrics to each chunk
            chunk_metadata = {
                **doc_data["metadata"],
                "chunk_id": idx,
                "total_chunks": len(chunks),
                "chunk_length": len(chunk),
                "chunk_word_count": len(chunk.split()),
            }
            
            # Add table reference if this chunk might contain table data
            if doc_data.get("tables") and "Table" in chunk:
                chunk_metadata["may_contain_table"] = True
            
            chunked_docs.append({
                "text": chunk,
                "metadata": chunk_metadata
            })
        
        return chunked_docs
    
    def analyze_document_structure(self, file_path: Path) -> Dict[str, Any]:
        """
        Analyze document structure without full processing
        Useful for previewing document before processing
        """
        metadata = self.extract_metadata_enhanced(file_path)
        
        # Add quick content analysis
        try:
            doc_data = self.process_file(file_path)
            text = doc_data["text"]
            
            analysis = {
                "metadata": metadata,
                "total_characters": len(text),
                "total_words": len(text.split()),
                "estimated_chunks": len(text.split()) // (CHUNK_SIZE // 2),  # Rough estimate
                "has_tables": bool(doc_data.get("tables")),
                "table_count": len(doc_data.get("tables", [])),
                "extraction_method": doc_data["metadata"].get("extraction_method", "unknown"),
            }
            
            return analysis
            
        except Exception as e:
            print(f"⚠️ Document structure analysis failed: {e}")
            return {"metadata": metadata, "error": str(e)}
