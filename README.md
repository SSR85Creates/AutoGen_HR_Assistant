
# AutoGen HR Assistant

## Project Overview
The AutoGen HR Assistant is a simple AI-powered HR assistant built using Python and Microsoft's AutoGen framework.

The agent uses OpenAI's GPT-4o-mini model to generate a job description for a Junior Python Developer.

## Project Objective
To understand how to:
- Create an AI assistant using AutoGen.
- Connect an AI agent to an OpenAI language model.
- Assign tasks using system messages and prompts.
- Execute an agent asynchronously using Python's asyncio.
- Display agent responses using AutoGen Console.

## Technologies Used
- Python
- Microsoft AutoGen
- OpenAI GPT-4o-mini
- python-dotenv
- VS Code

## Project Structure

```text
AutoGen_HR_Assistant/
│
├── hr_agent.py
├── requirements.txt
├── .gitignore
├── README.md
└── HR_Agent_Output.png
```

## Setup Instructions

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd AutoGen_HR_Assistant
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Configure the OpenAI API key

Create a `.env` file in the project folder:

```text
OPENAI_API_KEY=your_openai_api_key
```

Replace the placeholder with your own API key.

**Important:** Never upload the `.env` file or expose your API key publicly.

### 6. Run the application

```bash
python hr_agent.py
```

## Expected Output

The HR assistant generates exactly five bullet points describing the role of a Junior Python Developer.

The output is displayed in the terminal using AutoGen's Console interface.

Refer to `HR_Agent_Output.png` for the execution screenshot.

## Key Learning Outcomes

- Understanding the fundamentals of AI agents.
- Working with AutoGen's AssistantAgent.
- Integrating OpenAI models with AutoGen.
- Using asynchronous Python execution.
- Managing API keys through environment variables.
- Running and documenting an AI agent project.

## Assignment
Week 5 – Day 1: Build an AutoGen HR Assistant Agent.

**Project Status:** Successfully executed.
