# Mini Research Agent

This project implements a simple AI agent that uses the ReAct (Reasoning and Acting) pattern to interact with a local dataset of research papers. The agent can understand natural language queries, search the dataset, and provide relevant findings.

## How It Works

The agent operates on a "Thought, Action, Observation" loop, which is a core concept of the ReAct pattern.

1.  **Thought**: The agent analyzes the user's query and decides what to do next. It determines if it needs to use a tool to answer the request.
2.  **Action**: If a tool is needed, the agent calls it. In this case, the only tool available is `search_dataset`, which queries a hard-coded list of research papers.
3.  **Observation**: The agent receives the result from the tool (e.g., a list of matching papers) and uses this new information to formulate its final response.

This entire process is orchestrated by the `ReactAgent` class, which communicates with an LLM (Large Language Model) via the Groq API to generate the thoughts and final responses.

## Codebase Structure

*   `mini_research_agent.py`: This is the main entry point of the application. It defines the research data, creates the `search_dataset` tool, and starts the interactive session with the `ReactAgent`.
*   `react.py`: This file contains the core logic for the `ReactAgent`. It includes the system prompt, the ReAct loop, and the code for handling tool calls and interacting with the LLM.
*   `.env`: This file should contain your Groq API key.

## Setup and Installation

1.  **Create and activate a virtual environment:**
    ```bash
    # For Windows
    python -m venv planner
    .\planner\Scripts\activate
    ```

2.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Set up environment variables:**
    Create a `.env` file in the `planning-research` directory and add your Groq API key:
    ```
    GROQ_API_KEY="your-api-key-here"
    ```

## How to Run

To start the agent, run the following command in your terminal:

```bash
python mini_research_agent.py
```

You can then ask the agent questions about the research data, for example:

*   "Find papers about AI in education in Uganda"
*   "What are the ethical implications of AI?"
*   "Tell me about mobile learning in Africa"
