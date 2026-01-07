# FAQ Chatbot — Setup

Quick steps to fix the "Import 'streamlit' could not be resolved" error and run the app locally.

- **Create a virtual environment** (recommended):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

- **Install dependencies**:

```powershell
pip install -r requirements.txt
```

- **Run the app**:

```powershell
streamlit run app.py
```

Notes:
- The workspace includes `.vscode/settings.json` which points VS Code to a typical Windows virtualenv path and adds the workspace to `python.analysis.extraPaths` to help the language server resolve imports. If you use a different interpreter, select it in VS Code (`Python: Select Interpreter`).
