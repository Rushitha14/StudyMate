# Create the main Streamlit application file
app_code = '''
import streamlit as st
import fitz  # PyMuPDF
import numpy as np
from sentence_transformers import SentenceTransformers
import faiss
import os
from datetime import datetime
import re
from typing import List, Tuple
import base64

# Configure Streamlit page
st.set_page_config(
    page_title="StudyMate - AI PDF Q&A",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better UI
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        padding: 1rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
    }
    
    .answer-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 10px;
        border-left: 4px solid #667eea;
        margin: 1rem 0;
    }
    
    .source-card {
        background-color: #e8f4f8;
        padding: 0.8rem;
        border-radius: 8px;
        margin: 0.5rem 0;
        border-left: 3px solid #17a2b8;
    }
    
    .stButton > button {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 20px;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'processed_files' not in st.session_state:
    st.session_state.processed_files = []
if 'embeddings' not in st.session_state:
    st.session_state.embeddings = None
if 'chunks' not in st.session_state:
    st.session_state.chunks = []
if 'index' not in st.session_state:
    st.session_state.index = None
if 'qa_history' not in st.session_state:
    st.session_state.qa_history = []
if 'embedding_model' not in st.session_state:
    st.session_state.embedding_model = None

class StudyMateProcessor:
    def __init__(self):
        self.chunk_size = 500
        self.overlap = 100
        self.embedding_model = None
        
    def load_embedding_model(self):
        """Load the sentence transformer model"""
        if st.session_state.embedding_model is None:
            with st.spinner("Loading embedding model..."):
                st.session_state.embedding_model = SentenceTransformers('all-MiniLM-L6-v2')
        return st.session_state.embedding_model
    
    def extract_text_from_pdf(self, pdf_file) -> str:
        """Extract text from uploaded PDF file"""
        try:
            # Read the PDF file
            pdf_document = fitz.open(stream=pdf_file.read(), filetype="pdf")
            text = ""
            
            for page_num in range(pdf_document.page_count):
                page = pdf_document[page_num]
                text += page.get_text()
            
            pdf_document.close()
            return text
        except Exception as e:
            st.error(f"Error extracting text from PDF: {str(e)}")
            return ""
    
    def create_chunks(self, text: str, filename: str) -> List[dict]:
        """Split text into overlapping chunks"""
        words = text.split()
        chunks = []
        
        for i in range(0, len(words), self.chunk_size - self.overlap):
            chunk_words = words[i:i + self.chunk_size]
            chunk_text = ' '.join(chunk_words)
            
            chunks.append({
                'text': chunk_text,
                'source': filename,
                'chunk_id': len(chunks)
            })
            
            if i + self.chunk_size >= len(words):
                break
                
        return chunks
    
    def create_embeddings(self, chunks: List[dict]) -> Tuple[np.ndarray, faiss.IndexFlatL2]:
        """Create embeddings and FAISS index"""
        model = self.load_embedding_model()
        
        # Create embeddings for all chunks
        chunk_texts = [chunk['text'] for chunk in chunks]
        embeddings = model.encode(chunk_texts)
        
        # Create FAISS index
        dimension = embeddings.shape[1]
        index = faiss.IndexFlatL2(dimension)
        index.add(embeddings.astype('float32'))
        
        return embeddings, index
    
    def retrieve_relevant_chunks(self, query: str, k: int = 3) -> List[dict]:
        """Retrieve top-k relevant chunks for a query"""
        if st.session_state.index is None or not st.session_state.chunks:
            return []
        
        model = self.load_embedding_model()
        query_embedding = model.encode([query])
        
        # Search in FAISS index
        scores, indices = st.session_state.index.search(query_embedding.astype('float32'), k)
        
        relevant_chunks = []
        for i, idx in enumerate(indices[0]):
            if idx < len(st.session_state.chunks):
                chunk = st.session_state.chunks[idx].copy()
                chunk['score'] = scores[0][i]
                relevant_chunks.append(chunk)
        
        return relevant_chunks
    
    def simulate_llm_response(self, query: str, context_chunks: List[dict]) -> str:
        """Simulate LLM response (placeholder for IBM Watsonx integration)"""
        # This is where you would integrate IBM Watsonx Mixtral-8x7B-Instruct
        # For now, we'll provide a basic response based on context
        
        if not context_chunks:
            return "I couldn't find relevant information in the uploaded documents to answer your question."
        
        # Create a basic response using the most relevant chunk
        most_relevant = context_chunks[0]['text'][:500] + "..."
        
        response = f"""Based on the uploaded documents, here's what I found regarding your question:

"{query}"

The most relevant information from your documents suggests: {most_relevant}

Note: This is a prototype response. In the full implementation, this would be generated by IBM Watsonx Mixtral-8x7B-Instruct model for more sophisticated and contextual answers."""
        
        return response

# Initialize processor
processor = StudyMateProcessor()

# Main UI
st.markdown("""
<div class="main-header">
    <h1>📚 StudyMate</h1>
    <p>AI-Powered PDF Question & Answer System</p>
</div>
""", unsafe_allow_html=True)

# Sidebar for file upload
with st.sidebar:
    st.header("📁 Upload Documents")
    uploaded_files = st.file_uploader(
        "Choose PDF files",
        type="pdf",
        accept_multiple_files=True,
        help="Upload one or more PDF files to create your knowledge base"
    )
    
    if uploaded_files:
        if st.button("Process Documents", key="process_btn"):
            with st.spinner("Processing documents..."):
                all_chunks = []
                processed_files = []
                
                for file in uploaded_files:
                    # Extract text
                    text = processor.extract_text_from_pdf(file)
                    if text:
                        # Create chunks
                        chunks = processor.create_chunks(text, file.name)
                        all_chunks.extend(chunks)
                        processed_files.append(file.name)
                
                if all_chunks:
                    # Create embeddings and index
                    embeddings, index = processor.create_embeddings(all_chunks)
                    
                    # Store in session state
                    st.session_state.chunks = all_chunks
                    st.session_state.embeddings = embeddings
                    st.session_state.index = index
                    st.session_state.processed_files = processed_files
                    
                    st.success(f"Successfully processed {len(processed_files)} files with {len(all_chunks)} text chunks!")
                else:
                    st.error("No text could be extracted from the uploaded files.")
    
    # Show processed files
    if st.session_state.processed_files:
        st.header("✅ Processed Files")
        for file in st.session_state.processed_files:
            st.write(f"📄 {file}")
        st.write(f"Total chunks: {len(st.session_state.chunks)}")

# Main content area
if st.session_state.chunks:
    st.header("❓ Ask Questions About Your Documents")
    
    # Query input
    query = st.text_input(
        "Enter your question:",
        placeholder="e.g., What is machine learning? Explain the main concepts...",
        help="Ask any question about the content in your uploaded PDFs"
    )
    
    if st.button("Get Answer", key="answer_btn") and query:
        with st.spinner("Searching for relevant information..."):
            # Retrieve relevant chunks
            relevant_chunks = processor.retrieve_relevant_chunks(query, k=3)
            
            if relevant_chunks:
                # Generate answer (simulated)
                answer = processor.simulate_llm_response(query, relevant_chunks)
                
                # Display answer
                st.markdown(f"""
                <div class="answer-card">
                    <h4>💡 Answer:</h4>
                    <p>{answer}</p>
                </div>
                """, unsafe_allow_html=True)
                
                # Show source chunks
                with st.expander("📖 Referenced Paragraphs", expanded=False):
                    for i, chunk in enumerate(relevant_chunks):
                        st.markdown(f"""
                        <div class="source-card">
                            <strong>Source {i+1}:</strong> {chunk['source']}<br>
                            <strong>Relevance Score:</strong> {chunk['score']:.4f}<br>
                            <em>{chunk['text'][:300]}...</em>
                        </div>
                        """, unsafe_allow_html=True)
                
                # Add to history
                st.session_state.qa_history.append({
                    'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    'question': query,
                    'answer': answer,
                    'sources': [chunk['source'] for chunk in relevant_chunks]
                })
            else:
                st.warning("No relevant information found for your query. Try rephrasing your question.")

# Q&A History
if st.session_state.qa_history:
    st.header("📋 Q&A History")
    
    # Download history button
    history_text = ""
    for i, qa in enumerate(st.session_state.qa_history, 1):
        history_text += f"""
Q{i}: {qa['question']}
A{i}: {qa['answer']}
Sources: {', '.join(qa['sources'])}
Timestamp: {qa['timestamp']}
{'='*50}

"""
    
    st.download_button(
        label="📥 Download Q&A History",
        data=history_text,
        file_name=f"studymate_history_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
        mime="text/plain"
    )
    
    # Display recent Q&A
    for qa in reversed(st.session_state.qa_history[-5:]):  # Show last 5
        with st.expander(f"Q: {qa['question'][:100]}..." if len(qa['question']) > 100 else f"Q: {qa['question']}", expanded=False):
            st.write(f"**Asked:** {qa['timestamp']}")
            st.write(f"**Answer:** {qa['answer']}")
            st.write(f"**Sources:** {', '.join(qa['sources'])}")

else:
    # Welcome screen
    st.markdown("""
    ## 🚀 Welcome to StudyMate!
    
    StudyMate is an AI-powered academic assistant that helps you interact with your study materials through natural language questions.
    
    ### How to use:
    1. **Upload PDFs** - Use the sidebar to upload your academic documents (textbooks, notes, papers)
    2. **Process Documents** - Click "Process Documents" to analyze and index your content
    3. **Ask Questions** - Type any question about your documents in natural language
    4. **Get Answers** - Receive contextual answers with source references
    5. **Download History** - Save your Q&A session for later review
    
    ### Features:
    - 📄 **Multi-PDF Support** - Upload and query across multiple documents
    - 🔍 **Semantic Search** - Find relevant content even with different wording
    - 📚 **Source References** - See exactly where answers come from
    - 💾 **Session History** - Track and export all your questions and answers
    - 🎯 **Academic Focus** - Optimized for educational content and learning
    
    **Note:** This is a prototype version. The full implementation would use IBM Watsonx Mixtral-8x7B-Instruct for more sophisticated answer generation.
    """)

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #666;">
    <p>StudyMate Prototype - AI-Powered PDF Q&A System</p>
    <p>Built with Streamlit, SentenceTransformers, FAISS, and PyMuPDF</p>
</div>
""", unsafe_allow_html=True)
'''

# Write the main application file
with open('studymate_app.py', 'w', encoding='utf-8') as f:
    f.write(app_code)

print("✅ Created studymate_app.py")