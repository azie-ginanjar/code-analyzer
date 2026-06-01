# AI GitHub Commit Analyzer

Welcome to the **AI GitHub Commit Analyzer**! 

This tool is designed to be your automated, intelligent engineering assistant. It automatically looks at the work (code commits) you've pushed to GitHub over the last 7 days and uses Google's powerful Gemini AI to write a comprehensive review. 

The AI acts like a Senior Software Engineer, giving you:
- A deep architectural review of what was built.
- A score from 1 to 10 on the code's quality (Security, Maintainability, Testability, etc.).
- An intelligent, mathematical guess of how many **hours** it likely took a developer to build that code, broken down task by task.

---

## 🛠️ What You Need Before Starting

You only need two things to run this tool:
1. **GitHub Personal Access Token**: So the tool can read your recent GitHub commits.
2. **Google Gemini API Key**: So the AI can process and analyze the code.

## 🚀 Setup Instructions (Step-by-Step)

Even if you aren't super technical, you can run this by following these simple steps:

### 1. Set Up Your Secrets File
Create a new file in this folder and name it EXACTLY `.env` (don't forget the dot at the beginning). 
Open that file in any text editor and paste your keys inside like this:
```text
GITHUB_TOKEN=your_github_token_here
GEMINI_API_KEY=your_gemini_api_key_here
```
*(Save and close the file).*

### 2. Install the Required Software
Open your computer's terminal (or command prompt), navigate to this folder, and run these commands to prepare the Python environment:

**Create a virtual environment:**
```bash
python -m venv .venv
```

**Activate the virtual environment:**
- On **Windows**:
  ```bash
  .\.venv\Scripts\activate
  ```
- On **Mac/Linux**:
  ```bash
  source .venv/bin/activate
  ```

**Install the tool's dependencies:**
```bash
pip install -r requirements.txt
```

### 3. Run the Analyzer
Now that everything is set up, you simply run the script:
```bash
python github_analyzer.py
```

## 📄 Where is my report?
Once the script finishes running, it will automatically create a brand new file in this folder called `analysis_report.md`. 

You can open `analysis_report.md` in any text editor or Markdown viewer to read your fully formatted AI engineering report!
