# Create IBM Watsonx integration module
watsonx_integration = '''
import os
from dotenv import load_dotenv
from typing import List
import streamlit as st

# Load environment variables
load_dotenv()

class WatsonxIntegration:
    """
    IBM Watsonx integration for StudyMate
    Replace the simulate_llm_response method with this for production use
    """
    
    def __init__(self):
        self.api_key = os.getenv('IBM_API_KEY')
        self.project_id = os.getenv('IBM_PROJECT_ID')
        self.url = os.getenv('IBM_URL')
        self.model = None
        
        if not all([self.api_key, self.project_id, self.url]):
            st.warning("""
            🔑 IBM Watsonx credentials not found!
            
            Please create a .env file with:
            IBM_API_KEY=your_api_key
            IBM_PROJECT_ID=your_project_id  
            IBM_URL=your_watsonx_url
            """)
    
    def initialize_model(self):
        """Initialize IBM Watsonx model"""
        try:
            # Uncomment and configure when you have IBM credentials
            # from ibm_watsonx_ai import Model
            # 
            # credentials = {
            #     "apikey": self.api_key,
            #     "url": self.url
            # }
            # 
            # self.model = Model(
            #     model_id="mistralai/mixtral-8x7b-instruct-v01",
            #     credentials=credentials,
            #     project_id=self.project_id,
            #     params={
            #         "decoding_method": "greedy",
            #         "temperature": 0.5,
            #         "max_new_tokens": 300
            #     }
            # )
            # 
            # return True
            
            st.info("🔧 IBM Watsonx integration ready - uncomment code when credentials available")
            return False
            
        except Exception as e:
            st.error(f"Error initializing Watsonx model: {str(e)}")
            return False
    
    def generate_answer(self, query: str, context_chunks: List[dict]) -> str:
        """Generate answer using IBM Watsonx Mixtral model"""
        
        if not self.model:
            return self.fallback_response(query, context_chunks)
        
        # Construct prompt
        context_text = "\\n\\n".join([
            f"Source {i+1} ({chunk['source']}):\\n{chunk['text']}"
            for i, chunk in enumerate(context_chunks)
        ])
        
        prompt = f"""Answer the question based strictly on the following context from academic documents.

Context:
{context_text}

Question: {query}

Instructions:
- Provide a clear, accurate answer based only on the context provided
- If the context doesn't contain enough information, say so
- Reference the sources when possible
- Keep the answer concise but comprehensive

Answer:"""

        try:
            # Generate response using Watsonx
            # Uncomment when credentials are available
            # response = self.model.generate_text(prompt)
            # return response
            
            return self.fallback_response(query, context_chunks)
            
        except Exception as e:
            st.error(f"Error generating response: {str(e)}")
            return self.fallback_response(query, context_chunks)
    
    def fallback_response(self, query: str, context_chunks: List[dict]) -> str:
        """Fallback response when Watsonx is not available"""
        if not context_chunks:
            return "I couldn't find relevant information in the uploaded documents to answer your question."
        
        # Basic response using context
        most_relevant = context_chunks[0]['text'][:400] + "..."
        
        return f"""Based on the uploaded documents, here's what I found:

**Question:** {query}

**Answer from your documents:**
{most_relevant}

**Sources:** {', '.join([chunk['source'] for chunk in context_chunks[:2]])}

---
*Note: This is using the prototype response. Enable IBM Watsonx integration for more sophisticated AI-generated answers.*"""

# Usage example for integration:
# Replace the simulate_llm_response method in StudyMateProcessor with:
#
# def generate_llm_response(self, query: str, context_chunks: List[dict]) -> str:
#     watsonx = WatsonxIntegration()
#     if watsonx.initialize_model():
#         return watsonx.generate_answer(query, context_chunks)
#     else:
#         return watsonx.fallback_response(query, context_chunks)
'''

with open('watsonx_integration.py', 'w', encoding='utf-8') as f:
    f.write(watsonx_integration)

print("✅ Created watsonx_integration.py")