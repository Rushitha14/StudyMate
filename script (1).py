# Create requirements.txt file
requirements = '''streamlit>=1.28.0
PyMuPDF>=1.23.0
sentence-transformers>=2.2.0
faiss-cpu>=1.7.0
numpy>=1.24.0
python-dotenv>=1.0.0
'''

with open('requirements.txt', 'w') as f:
    f.write(requirements)

print("✅ Created requirements.txt")