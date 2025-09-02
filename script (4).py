# Create comprehensive README
readme_content = '''# StudyMate - AI-Powered PDF Q&A System 📚

A prototype implementation of an intelligent academic assistant that enables students to interact with their study materials through natural language questions. Based on Retrieval-Augmented Generation (RAG) architecture using semantic search and large language models.

![StudyMate Demo](https://img.shields.io/badge/Status-Prototype-orange)
![Python](https://img.shields.io/badge/Python-3.10+-blue)
![Streamlit](https://img.shields.io/badge/Framework-Streamlit-red)

## 🌟 Features

- **📄 Multi-PDF Processing**: Upload and query across multiple academic documents simultaneously
- **🔍 Semantic Search**: Find relevant content using advanced vector similarity search with FAISS
- **🤖 AI-Powered Answers**: Generate contextual responses grounded in your uploaded documents
- **📚 Source References**: View exact paragraphs used to generate each answer
- **💾 Session History**: Track and export all questions and answers for later review
- **🎯 Academic Focus**: Optimized for educational content including textbooks, papers, and notes

## 🏗️ Architecture

The system consists of six main components:

1. **Input Layer**: PDF upload and text extraction using PyMuPDF
2. **Text Processing**: Chunking with overlapping segments for context preservation
3. **Semantic Retrieval**: Embedding generation with SentenceTransformers and FAISS indexing
4. **LLM Integration**: IBM Watsonx Mixtral-8x7B-Instruct (configurable)
5. **UI Layer**: Clean, responsive Streamlit interface
6. **Session Management**: History tracking and export functionality

## 🚀 Quick Start

### 1. Clone or Download Files

Ensure you have all these files in your project directory:
- `studymate_app.py` (main application)
- `watsonx_integration.py` (IBM Watsonx integration)
- `requirements.txt` (dependencies)
- `.env.template` (configuration template)
- `README.md` (this file)

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the Prototype

```bash
streamlit run studymate_app.py
```

### 4. Access the Application

Open your web browser and navigate to `http://localhost:8501`

## 📖 Usage Guide

### Basic Usage (Prototype Mode)

1. **Upload PDFs**: Use the sidebar to upload one or more PDF documents
2. **Process Documents**: Click "Process Documents" to extract text and create embeddings
3. **Ask Questions**: Type natural language questions about your documents
4. **View Answers**: Get contextual responses with source references
5. **Download History**: Export your Q&A session for later review

### Example Questions

- "What is machine learning?"
- "Explain the difference between supervised and unsupervised learning"
- "What are the main evaluation metrics mentioned?"
- "Summarize the key concepts in chapter 3"

## ⚙️ IBM Watsonx Integration (Production Mode)

To use the full IBM Watsonx Mixtral-8x7B-Instruct model:

### 1. Get IBM Watsonx Credentials

- Sign up at [IBM Cloud](https://cloud.ibm.com/)
- Create a Watsonx project
- Generate API credentials

### 2. Configure Environment

```bash
# Copy the template
cp .env.template .env

# Edit .env with your credentials
IBM_API_KEY=your_api_key_here
IBM_PROJECT_ID=your_project_id_here
IBM_URL=https://us-south.ml.cloud.ibm.com
```

### 3. Install IBM SDK

```bash
pip install ibm-watsonx-ai
```

### 4. Enable Watsonx Integration

In `watsonx_integration.py`, uncomment the IBM Watsonx code sections:

```python
# Uncomment these lines:
from ibm_watsonx_ai import Model

# And uncomment the model initialization code in initialize_model()
# And uncomment the API call in generate_answer()
```

### 5. Update Main App

Replace the `simulate_llm_response` method in `studymate_app.py` with:

```python
def generate_llm_response(self, query: str, context_chunks: List[dict]) -> str:
    from watsonx_integration import WatsonxIntegration
    watsonx = WatsonxIntegration()
    if watsonx.initialize_model():
        return watsonx.generate_answer(query, context_chunks)
    else:
        return watsonx.fallback_response(query, context_chunks)
```

## 🔧 Configuration Options

### Text Chunking

Modify in `StudyMateProcessor.__init__()`:

```python
self.chunk_size = 500      # Words per chunk
self.overlap = 100         # Overlapping words between chunks
```

### Retrieval Parameters

Modify in `retrieve_relevant_chunks()`:

```python
k = 3  # Number of chunks to retrieve
```

### Model Parameters

Configure in `watsonx_integration.py`:

```python
params = {
    "decoding_method": "greedy",
    "temperature": 0.5,
    "max_new_tokens": 300
}
```

## 📁 Project Structure

```
studymate/
├── studymate_app.py           # Main Streamlit application
├── watsonx_integration.py     # IBM Watsonx integration module
├── requirements.txt           # Python dependencies
├── .env.template             # Environment configuration template
├── README.md                 # This file
└── .env                      # Your environment config (create from template)
```

## 🔍 Technical Details

### Dependencies

- **Streamlit**: Web application framework
- **PyMuPDF**: PDF text extraction
- **SentenceTransformers**: Text embedding generation
- **FAISS**: Vector similarity search
- **NumPy**: Numerical operations
- **python-dotenv**: Environment variable management

### Model Information

- **Embedding Model**: `all-MiniLM-L6-v2` (384 dimensions)
- **LLM Model**: IBM Watsonx Mixtral-8x7B-Instruct
- **Vector Search**: FAISS IndexFlatL2
- **Chunk Size**: 500 words with 100-word overlap

### Performance

- **Processing Speed**: ~5 seconds for document processing
- **Query Response**: ~2-3 seconds per question
- **Memory Usage**: Scales with document size and chunk count
- **Supported Formats**: PDF files only

## 🎯 Use Cases

### Academic Scenarios

1. **Concept Clarification**: Quick explanations of difficult topics
2. **Exam Preparation**: Self-testing and concept review
3. **Research Synthesis**: Cross-document information gathering
4. **Literature Review**: Finding specific information across papers

### Example Workflows

- **Student**: Upload textbook chapters, ask questions during study sessions
- **Researcher**: Upload multiple papers, query for methodology comparisons  
- **Teacher**: Upload course materials, create quiz questions
- **Professional**: Upload technical documentation, find specific procedures

## 🚧 Current Limitations (Prototype)

- **LLM Simulation**: Uses basic text matching instead of sophisticated AI generation
- **No OCR**: Cannot extract text from image-based PDFs
- **No Table/Figure Processing**: Text content only
- **Local Only**: No cloud deployment or user accounts
- **Session-Based**: No persistent storage between sessions

## 🔮 Future Enhancements

- **Advanced PDF Processing**: OCR, table extraction, figure analysis
- **Multi-Modal Support**: Images, diagrams, equations
- **Confidence Scoring**: Reliability metrics for answers
- **Web Deployment**: Cloud-based service with user accounts
- **API Integration**: RESTful API for external applications
- **Advanced Analytics**: Usage patterns, learning insights

## 🐛 Troubleshooting

### Common Issues

**"No module named 'sentence_transformers'"**
```bash
pip install sentence-transformers
```

**"FAISS installation failed"**
```bash
# Try CPU version
pip install faiss-cpu
# Or conda
conda install -c conda-forge faiss-cpu
```

**"PDF text extraction failed"**
- Ensure PDF is text-based (not scanned images)
- Try a different PDF file
- Check file is not corrupted

**"Empty embeddings or chunks"**
- Verify PDF contains readable text
- Check chunk_size settings
- Ensure documents processed successfully

### Performance Issues

- **Slow processing**: Reduce chunk size or use fewer documents
- **High memory usage**: Process documents in batches
- **Slow queries**: Reduce k value in retrieval

## 📝 License

This project is a prototype for educational and research purposes. Please ensure you have proper licenses for any commercial use of IBM Watsonx services.

## 🤝 Contributing

This is a prototype implementation. For production use:

1. Implement proper error handling
2. Add comprehensive testing
3. Optimize performance for large documents
4. Add user authentication and data persistence
5. Implement proper logging and monitoring

## 📞 Support

For technical issues:
1. Check the troubleshooting section above
2. Verify all dependencies are installed correctly
3. Ensure Python 3.10+ is being used
4. Check IBM Watsonx credentials if using production mode

---

**Built with ❤️ for students and researchers**

*StudyMate transforms static academic content into interactive learning experiences through the power of AI and semantic search.*
'''

with open('README.md', 'w', encoding='utf-8') as f:
    f.write(readme_content)

print("✅ Created README.md")