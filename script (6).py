# Create a demo guide
demo_guide = '''# StudyMate Demo Guide 🎯

This guide will help you get started with StudyMate and show you what it can do!

## 📚 Sample Questions to Try

Once you upload your PDFs, try asking questions like these:

### General Understanding
- "What is the main topic of this document?"
- "Summarize the key concepts mentioned"
- "What are the learning objectives?"

### Specific Concepts  
- "Explain [specific term or concept]"
- "What is the difference between X and Y?"
- "How does [process/method] work?"

### Detailed Exploration
- "What examples are provided for [topic]?"
- "What are the advantages and disadvantages of [method]?"
- "List the main steps in [process]"

### Academic Focus
- "What evaluation metrics are mentioned?"
- "What research methods are discussed?"
- "What are the key findings?"

## 🎬 Demo Workflow

### Step 1: Upload Documents
1. Click "Choose PDF files" in the sidebar
2. Select one or more PDF files (textbooks, papers, notes)
3. Click "Process Documents"
4. Wait for "Successfully processed X files..." message

### Step 2: Ask Questions
1. Type your question in the text input
2. Click "Get Answer"  
3. Review the AI-generated response
4. Check "Referenced Paragraphs" to see sources

### Step 3: Explore Features
- **View History**: Scroll down to see all your Q&A pairs
- **Download Session**: Click "Download Q&A History" 
- **Try Different Questions**: Test various question types

## 💡 Tips for Better Results

### Question Formatting
- **Be Specific**: "What is supervised learning?" vs "Tell me about learning"
- **Use Document Language**: Match terminology from your PDFs
- **Ask Follow-ups**: Build on previous answers

### Document Preparation
- **Text-based PDFs**: Ensure PDFs contain selectable text
- **Multiple Sources**: Upload related documents for cross-referencing
- **Quality Content**: Academic papers, textbooks work best

### Understanding Responses
- **Check Sources**: Always review referenced paragraphs
- **Context Matters**: Answers are based on your specific documents
- **Prototype Note**: Current responses are basic - full IBM Watsonx integration provides much better answers

## 🔍 Testing Different Document Types

### Textbooks
- Great for concept explanations
- Try: "Define [term]", "Explain [theory]"

### Research Papers  
- Good for methodology questions
- Try: "What methods were used?", "What are the findings?"

### Lecture Notes
- Perfect for review questions
- Try: "What are the main points?", "Explain [concept from notes]"

### Technical Documentation
- Ideal for how-to questions
- Try: "How do I [task]?", "What are the requirements?"

## 🚀 Advanced Usage

### Multi-Document Queries
Upload multiple related PDFs and ask:
- "What do these documents say about [topic]?"
- "Compare the approaches mentioned in these papers"
- "What are the common themes?"

### Session Management
- Review your Q&A history for study notes
- Download sessions before closing the app
- Use exported files for exam preparation

### Iterative Learning
1. Start with broad questions
2. Dive deeper based on initial answers  
3. Cross-reference between documents
4. Build comprehensive understanding

## 📊 Expected Performance

### Prototype Mode (Current)
- **Response Time**: 2-3 seconds
- **Accuracy**: Basic text matching
- **Sources**: Always provided
- **Limitations**: Simple responses

### Production Mode (With IBM Watsonx)
- **Response Time**: 3-5 seconds  
- **Accuracy**: High-quality AI generation
- **Context Understanding**: Advanced
- **Capabilities**: Sophisticated reasoning

## 🎯 Demo Success Criteria

After trying the demo, you should be able to:

✅ **Upload and process PDF documents**
✅ **Ask natural language questions**  
✅ **Receive contextual answers with sources**
✅ **Navigate the Q&A history**
✅ **Download session transcripts**
✅ **Understand the system's capabilities**

## 🔧 Troubleshooting Demo Issues

### No Text Extracted
- Try a different PDF file
- Ensure PDF contains selectable text
- Check file isn't corrupted

### Poor Answer Quality  
- Remember this is prototype mode
- Try more specific questions
- Check if relevant chunks were retrieved

### Slow Performance
- Reduce number of uploaded files
- Try shorter documents
- Close other applications

## 📞 Demo Support

If you encounter issues during the demo:

1. **Check Console**: Look for error messages
2. **Restart App**: `Ctrl+C` then `streamlit run studymate_app.py`
3. **Clear Session**: Refresh browser page
4. **Check Files**: Ensure all required files are present

## 🎉 Next Steps After Demo

### Immediate Use
- Try with your own academic PDFs
- Experiment with different question types
- Use for study sessions and research

### Production Setup  
- Get IBM Watsonx credentials
- Configure .env file
- Enable full AI integration
- Deploy for team/class use

---

**Ready to transform your study experience? Start by uploading your first PDF!** 📚✨
'''

with open('DEMO_GUIDE.md', 'w', encoding='utf-8') as f:
    f.write(demo_guide)

print("✅ Created DEMO_GUIDE.md")