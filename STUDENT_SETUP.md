# Student Environment Setup Guide

**Insider Threat Chronicles - Jordan Course**

This guide will help you set up your development environment for the course. Follow the instructions for your operating system (macOS or Windows).

---

## Table of Contents

1. [Prerequisites](#prerequisites)
2. [macOS Setup](#macos-setup)
3. [Windows Setup](#windows-setup)
4. [Installing Course Requirements](#installing-course-requirements)
5. [Visual Studio Code Setup](#visual-studio-code-setup)
6. [GitHub Copilot Integration](#github-copilot-integration)
7. [Anthropic Claude Integration](#anthropic-claude-integration)
8. [Launching Jupyter Lab](#launching-jupyter-lab)
9. [Troubleshooting](#troubleshooting)

---

## Prerequisites

Before starting, ensure you have:
- A stable internet connection
- Administrator/sudo access on your computer
- Approximately 5GB of free disk space
- A GitHub account (for Copilot integration)
- An Anthropic API key (for Claude integration)

---

## macOS Setup

### Step 1: Install Homebrew (if not already installed)

Homebrew is a package manager for macOS that simplifies software installation.

1. Open **Terminal** (Applications → Utilities → Terminal)
2. Run the following command:

```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

3. Follow the on-screen instructions
4. After installation, you may need to add Homebrew to your PATH:

```bash
echo 'eval "$(/opt/homebrew/bin/brew shellenv)"' >> ~/.zprofile
eval "$(/opt/homebrew/bin/brew shellenv)"
```

### Step 2: Install Python 3.9+

1. Install Python using Homebrew:

```bash
brew install python@3.9
```

2. Verify the installation:

```bash
python3 --version
```

You should see output like: `Python 3.9.x` or higher.

3. Verify pip is installed:

```bash
pip3 --version
```

### Step 3: Navigate to Course Directory

1. Open Terminal
2. Navigate to the course directory:

```bash
cd /path/to/insider-threat-chronicles/jordan
```

Replace `/path/to/` with the actual location where you saved the course files.

### Step 4: Create Virtual Environment

A virtual environment keeps course dependencies isolated from your system Python.

```bash
python3 -m venv .
```

### Step 5: Activate Virtual Environment

```bash
source bin/activate
```

You should see `(jordan)` or similar prefix in your terminal prompt, indicating the virtual environment is active.

**Note:** You'll need to activate this environment every time you open a new terminal session to work on the course.

---

## Windows Setup

### Step 1: Install Python 3.9+

1. Download Python from [python.org](https://www.python.org/downloads/)
   - Choose Python 3.9 or later (3.10, 3.11 recommended)

2. Run the installer
   - **IMPORTANT:** Check the box "Add Python to PATH" at the bottom of the installer
   - Click "Install Now"

3. Verify installation:
   - Open **Command Prompt** or **PowerShell**
   - Run:

```cmd
python --version
```

You should see: `Python 3.9.x` or higher.

4. Verify pip:

```cmd
pip --version
```

### Step 2: Navigate to Course Directory

1. Open **Command Prompt** or **PowerShell**
2. Navigate to the course directory:

```cmd
cd C:\path\to\insider-threat-chronicles\jordan
```

Replace `C:\path\to\` with the actual location where you saved the course files.

### Step 3: Create Virtual Environment

```cmd
python -m venv .
```

### Step 4: Activate Virtual Environment

**For Command Prompt:**
```cmd
Scripts\activate.bat
```

**For PowerShell:**
```powershell
Scripts\Activate.ps1
```

**Note:** If you get an execution policy error in PowerShell, run:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

You should see `(jordan)` or similar prefix in your command prompt, indicating the virtual environment is active.

---

## Installing Course Requirements

With your virtual environment activated, install all required Python packages:

### macOS:
```bash
pip3 install -r requirements.txt
```

### Windows:
```cmd
pip install -r requirements.txt
```

This will install:
- **Jupyter Lab** (interactive notebooks)
- **Data Science libraries** (pandas, numpy, matplotlib, seaborn)
- **Machine Learning** (scikit-learn)
- **Natural Language Processing** (nltk, textblob)
- And many other dependencies

**Installation time:** Approximately 5-10 minutes depending on your internet connection.

### Verify Installation

```bash
jupyter lab --version
```

You should see a version number (e.g., `4.4.0`).

---

## Visual Studio Code Setup

Visual Studio Code (VS Code) is the recommended editor for this course.

### Step 1: Install VS Code

1. Download from [code.visualstudio.com](https://code.visualstudio.com/)
2. Install for your operating system
3. Launch VS Code

### Step 2: Install Python Extension

1. Open VS Code
2. Click the **Extensions** icon in the sidebar (or press `Ctrl+Shift+X` / `Cmd+Shift+X`)
3. Search for "Python"
4. Install the **Python** extension by Microsoft

### Step 3: Install Jupyter Extension

1. In Extensions view, search for "Jupyter"
2. Install the **Jupyter** extension by Microsoft

### Step 4: Open Course Folder

1. In VS Code, go to **File → Open Folder**
2. Select the `insider-threat-chronicles/jordan` folder
3. Click "Open"

### Step 5: Select Python Interpreter

1. Open the Command Palette:
   - macOS: `Cmd+Shift+P`
   - Windows: `Ctrl+Shift+P`

2. Type: `Python: Select Interpreter`
3. Choose the interpreter that shows the path to your virtual environment (look for one with `jordan` or `.` in the path)

### Step 6: Configure VS Code for Jupyter

1. Open any `.ipynb` file from the course (e.g., `Day_1/Module_01/...`)
2. VS Code should automatically recognize it as a Jupyter notebook
3. In the top right, click "Select Kernel" and choose your virtual environment's Python interpreter

---

## GitHub Copilot Integration

GitHub Copilot is an AI-powered code completion tool that will assist you during the course.

### Prerequisites

- Active GitHub account
- GitHub Copilot subscription (free for students, educators, and open-source maintainers)

### Step 1: Get GitHub Copilot Access

1. Visit [github.com/features/copilot](https://github.com/features/copilot)
2. Sign up for Copilot (or verify your free educational access)
3. Complete the subscription process

### Step 2: Install GitHub Copilot Extension in VS Code

1. Open VS Code
2. Go to **Extensions** (sidebar or `Ctrl+Shift+X` / `Cmd+Shift+X`)
3. Search for "GitHub Copilot"
4. Install **GitHub Copilot** extension by GitHub
5. Also install **GitHub Copilot Chat** for interactive AI assistance

### Step 3: Sign In to GitHub

1. After installing, VS Code will prompt you to sign in
2. Click "Sign in to GitHub"
3. Follow the browser authentication flow
4. Authorize GitHub Copilot for VS Code

### Step 4: Verify Copilot is Active

1. Open any Python file or Jupyter notebook
2. Start typing code (e.g., `import pandas as`)
3. You should see gray suggestions appear from Copilot
4. Press `Tab` to accept suggestions

### Using Copilot in the Course

- **Code completion:** Copilot will suggest code as you type
- **Comment-to-code:** Write a comment describing what you want, and Copilot will suggest implementation
- **Copilot Chat:** Ask questions about code, get explanations, or request refactoring

**Example:**
```python
# Load the logon.csv file and display the first 5 rows
# (Copilot will suggest: pd.read_csv('logon.csv').head())
```

---

## Anthropic Claude Integration

Claude Code provides advanced AI assistance for code understanding, debugging, and complex problem-solving.

### Step 1: Get Anthropic API Key

1. Visit [console.anthropic.com](https://console.anthropic.com/)
2. Sign up or log in
3. Navigate to **API Keys**
4. Create a new API key
5. **Copy and save** the key securely (you won't be able to see it again)

### Step 2: Install Claude Code CLI (Optional - Advanced Users)

For command-line integration:

**macOS:**
```bash
brew install anthropics/tap/claude
```

**Windows:**
Download from [GitHub Releases](https://github.com/anthropics/claude-code/releases)

### Step 3: Install Continue Extension in VS Code

Continue is a VS Code extension that integrates Claude and other LLMs.

1. Open VS Code Extensions
2. Search for "Continue"
3. Install **Continue - Codestral, Claude, and more**

### Step 4: Configure Continue with Claude

1. After installation, open Continue (sidebar icon or `Cmd+L` / `Ctrl+L`)
2. Click the gear icon (settings)
3. Add Anthropic Claude as a provider:

```json
{
  "models": [
    {
      "title": "Claude 3.5 Sonnet",
      "provider": "anthropic",
      "model": "claude-3-5-sonnet-20241022",
      "apiKey": "YOUR_API_KEY_HERE"
    }
  ]
}
```

4. Replace `YOUR_API_KEY_HERE` with your actual API key

### Step 5: Alternative - Use Anthropic API Directly in Code

You can also use Claude directly in your Python notebooks:

```python
import anthropic

client = anthropic.Anthropic(api_key="YOUR_API_KEY_HERE")

message = client.messages.create(
    model="claude-3-5-sonnet-20241022",
    max_tokens=1024,
    messages=[
        {"role": "user", "content": "Explain this log pattern: [your log data]"}
    ]
)

print(message.content)
```

### Using Claude in the Course

- **Code explanation:** Highlight complex code and ask Claude to explain it
- **Debugging assistance:** Share error messages for troubleshooting help
- **Analysis guidance:** Get suggestions for threat detection approaches
- **Learning support:** Ask questions about concepts covered in the notebooks

**Example questions:**
- "Explain how this anomaly detection algorithm works"
- "What behavioral indicators can I extract from these authentication logs?"
- "How can I visualize this timeline data effectively?"

---

## Launching Jupyter Lab

Once everything is installed and configured:

### macOS:
```bash
# Make sure you're in the course directory with virtual environment activated
source bin/activate
jupyter lab
```

### Windows:
```cmd
# Make sure you're in the course directory with virtual environment activated
Scripts\activate.bat
jupyter lab
```

This will:
1. Start the Jupyter Lab server
2. Automatically open your web browser to `http://localhost:8888`
3. Display the course file structure

### Navigating the Course

- **Day_1/** contains modules 1-4 (behavioral foundations)
- **Day_2/** contains modules 5-7 (system integration and ML)
- Each module has multiple `.ipynb` notebook files
- Start with `Day_1/Module_01/` for course introduction

---

## Troubleshooting

### Issue: "Python not found" or "pip not found"

**Solution:**
- Verify Python is in your PATH
- On Windows, reinstall Python and check "Add Python to PATH"
- On macOS, use `python3` and `pip3` instead of `python` and `pip`

### Issue: Permission errors when installing packages

**macOS Solution:**
```bash
# Never use sudo pip! Instead, ensure virtual environment is activated:
source bin/activate
pip3 install -r requirements.txt
```

**Windows Solution:**
- Run Command Prompt or PowerShell as Administrator
- Or ensure virtual environment is properly activated

### Issue: Virtual environment won't activate on Windows PowerShell

**Solution:**
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
Scripts\Activate.ps1
```

### Issue: Jupyter won't start or shows errors

**Solution:**
```bash
# Reinstall Jupyter
pip install --upgrade --force-reinstall jupyter jupyterlab
```

### Issue: VS Code doesn't recognize Jupyter notebooks

**Solution:**
1. Ensure both Python and Jupyter extensions are installed
2. Reload VS Code window: `Cmd+Shift+P` / `Ctrl+Shift+P` → "Developer: Reload Window"
3. Select the correct kernel (top-right of notebook)

### Issue: GitHub Copilot not providing suggestions

**Solution:**
1. Check Copilot status in VS Code status bar (bottom right)
2. Sign out and sign back in to GitHub
3. Verify your Copilot subscription is active at github.com/settings/copilot

### Issue: Claude API integration not working

**Solution:**
1. Verify API key is correct and has available credits
2. Check API key permissions at console.anthropic.com
3. Ensure network connectivity (some regions may require VPN)

### Issue: SSL certificate errors during pip install

**Solution:**
```bash
pip install --trusted-host pypi.org --trusted-host pypi.python.org --trusted-host files.pythonhosted.org -r requirements.txt
```

### Issue: "ModuleNotFoundError" when running notebooks

**Solution:**
1. Verify virtual environment is activated
2. Check that requirements.txt was installed successfully
3. Restart Jupyter Lab
4. In notebook, verify correct kernel is selected

---

## Quick Reference Commands

### macOS Quick Start
```bash
cd /path/to/insider-threat-chronicles/jordan
source bin/activate
jupyter lab
```

### Windows Quick Start
```cmd
cd C:\path\to\insider-threat-chronicles\jordan
Scripts\activate.bat
jupyter lab
```

### Deactivate Virtual Environment
Both platforms:
```bash
deactivate
```

---

## Getting Help During the Course

1. **Check Documentation folder:** Contains additional setup guides and troubleshooting tips
2. **Use AI assistants:** GitHub Copilot and Claude are there to help you
3. **Ask instructors:** Don't hesitate to raise your hand during the course
4. **Peer support:** Work with other students to solve issues collaboratively

---

## Course Environment Checklist

Before Day 1, verify:

- [ ] Python 3.9+ installed and accessible
- [ ] Virtual environment created and activated
- [ ] All requirements.txt packages installed
- [ ] VS Code installed with Python and Jupyter extensions
- [ ] GitHub Copilot configured and working
- [ ] Claude integration configured (Continue or API)
- [ ] Jupyter Lab launches successfully
- [ ] Can open and run a notebook from Day_1/Module_01

---

## Additional Resources

- **Python Documentation:** [docs.python.org](https://docs.python.org/3/)
- **Jupyter Documentation:** [jupyter.org/documentation](https://jupyter.org/documentation)
- **VS Code Python Tutorial:** [code.visualstudio.com/docs/python/python-tutorial](https://code.visualstudio.com/docs/python/python-tutorial)
- **GitHub Copilot Docs:** [docs.github.com/copilot](https://docs.github.com/copilot)
- **Anthropic Claude API Docs:** [docs.anthropic.com](https://docs.anthropic.com/)

---

**Ready to begin? Start with Day 1, Module 01 - Course Introduction!**

If you encounter any issues not covered here, please inform your instructor before the course begins.
