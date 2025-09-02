# Create a setup script for easy installation
setup_script = '''#!/usr/bin/env python3
"""
StudyMate Setup Script
Automated setup for the StudyMate AI PDF Q&A System
"""

import subprocess
import sys
import os
from pathlib import Path

def run_command(command, description):
    """Run a command and handle errors"""
    print(f"\\n🔧 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error during {description.lower()}:")
        print(f"Command: {command}")
        print(f"Error: {e.stderr}")
        return False

def check_python_version():
    """Check if Python version is compatible"""
    version = sys.version_info
    if version.major == 3 and version.minor >= 10:
        print(f"✅ Python {version.major}.{version.minor} detected - Compatible!")
        return True
    else:
        print(f"❌ Python {version.major}.{version.minor} detected - Requires Python 3.10+")
        return False

def main():
    print("🚀 StudyMate Setup Script")
    print("=" * 50)
    
    # Check Python version
    if not check_python_version():
        print("\\n❌ Setup aborted. Please upgrade Python to 3.10 or higher.")
        return False
    
    # Create virtual environment (optional)
    create_venv = input("\\n📦 Create virtual environment? (recommended) [y/N]: ").lower().strip()
    
    if create_venv == 'y':
        if not run_command("python -m venv studymate_env", "Creating virtual environment"):
            return False
        
        # Activate virtual environment
        if sys.platform == "win32":
            activate_cmd = "studymate_env\\\\Scripts\\\\activate"
            pip_cmd = "studymate_env\\\\Scripts\\\\pip"
        else:
            activate_cmd = "source studymate_env/bin/activate"
            pip_cmd = "studymate_env/bin/pip"
        
        print(f"\\n💡 To activate virtual environment later, run: {activate_cmd}")
    else:
        pip_cmd = "pip"
    
    # Install requirements
    if not run_command(f"{pip_cmd} install -r requirements.txt", "Installing Python packages"):
        print("\\n⚠️  Installation failed. Trying alternative installation...")
        
        # Try individual package installation
        packages = [
            "streamlit>=1.28.0",
            "PyMuPDF>=1.23.0", 
            "sentence-transformers>=2.2.0",
            "faiss-cpu>=1.7.0",
            "numpy>=1.24.0",
            "python-dotenv>=1.0.0"
        ]
        
        for package in packages:
            if not run_command(f"{pip_cmd} install {package}", f"Installing {package}"):
                print(f"❌ Failed to install {package}")
                return False
    
    # Create .env file if it doesn't exist
    if not Path('.env').exists():
        create_env = input("\\n🔑 Create .env configuration file? [y/N]: ").lower().strip()
        if create_env == 'y':
            if Path('.env.template').exists():
                import shutil
                shutil.copy('.env.template', '.env')
                print("✅ Created .env file from template")
                print("📝 Please edit .env file with your IBM Watsonx credentials")
            else:
                # Create basic .env
                with open('.env', 'w') as f:
                    f.write("# IBM Watsonx Configuration\\n")
                    f.write("IBM_API_KEY=your_api_key_here\\n")
                    f.write("IBM_PROJECT_ID=your_project_id_here\\n")
                    f.write("IBM_URL=https://us-south.ml.cloud.ibm.com\\n")
                print("✅ Created basic .env file")
    
    # Test installation
    print("\\n🧪 Testing installation...")
    test_imports = [
        "import streamlit",
        "import fitz",
        "import sentence_transformers", 
        "import faiss",
        "import numpy",
        "from dotenv import load_dotenv"
    ]
    
    all_good = True
    for test_import in test_imports:
        try:
            exec(test_import)
            package_name = test_import.split()[-1]
            print(f"✅ {package_name} imported successfully")
        except ImportError as e:
            package_name = test_import.split()[-1]
            print(f"❌ Failed to import {package_name}: {e}")
            all_good = False
    
    print("\\n" + "=" * 50)
    
    if all_good:
        print("🎉 Setup completed successfully!")
        print("\\n🚀 To start StudyMate, run:")
        print("   streamlit run studymate_app.py")
        print("\\n📚 Then open http://localhost:8501 in your browser")
        
        if create_venv == 'y':
            print(f"\\n💡 Remember to activate virtual environment first:")
            print(f"   {activate_cmd}")
        
        return True
    else:
        print("❌ Setup completed with errors.")
        print("\\n🔧 Please check the error messages above and try:")
        print("   pip install --upgrade pip")
        print("   pip install -r requirements.txt")
        return False

if __name__ == "__main__":
    try:
        success = main()
        if not success:
            input("\\nPress Enter to exit...")
    except KeyboardInterrupt:
        print("\\n\\n❌ Setup cancelled by user")
    except Exception as e:
        print(f"\\n❌ Unexpected error: {e}")
        input("Press Enter to exit...")
'''

with open('setup.py', 'w', encoding='utf-8') as f:
    f.write(setup_script)

print("✅ Created setup.py")