# Create .env template
env_template = '''# IBM Watsonx Configuration
# Replace with your actual IBM Watsonx credentials

IBM_API_KEY=your_ibm_api_key_here
IBM_PROJECT_ID=your_project_id_here
IBM_URL=https://us-south.ml.cloud.ibm.com

# Instructions:
# 1. Get your IBM Watsonx credentials from https://cloud.ibm.com/
# 2. Replace the placeholder values above with your actual credentials
# 3. Remove this template and rename to .env
# 4. Uncomment the Watsonx integration code in watsonx_integration.py
'''

with open('.env.template', 'w') as f:
    f.write(env_template)

print("✅ Created .env.template")