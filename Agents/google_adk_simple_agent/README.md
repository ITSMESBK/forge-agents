# Simple Google ADK Tip Calculator Agent

A beginner-friendly agent that calculates a restaurant tip and the final bill
total. It demonstrates how an ADK agent understands a request, calls a Python
function tool for deterministic arithmetic, and explains the result.

## Project structure

```text
.
|-- simple_agent/
|   |-- __init__.py
|   |-- agent.py
|   `-- .env.example
|-- .gitignore
|-- tip_calculator_flow.html
|-- README.md
`-- requirements.txt
```

## Setup (Windows PowerShell)

Use Python 3.10 or later. From the project folder:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

This example uses Groq's `openai/gpt-oss-120b` model through LiteLLM. Create a
Groq API key, then copy `simple_agent\.env.example` to `simple_agent\.env` and
replace the placeholder with your key:

```powershell
Copy-Item simple_agent\.env.example simple_agent\.env
```

Install `google-adk[extensions]` from `requirements.txt`; the extensions extra
includes LiteLLM for provider-style model names. Keep the real key private;
`.env` is ignored by Git.

## Run the agent

Run this from the project folder:

```powershell
adk run simple_agent
```

Example request:

```text
Calculate a 15% tip on a $42.80 bill.
```

Expected calculation: tip `$6.42`; total `$49.22`.

To try ADK's development chat UI instead, run `adk web` from the project folder
and open the local address printed in the terminal.

## Flow diagram

Open [tip_calculator_flow.html](tip_calculator_flow.html) in a browser for an
interactive version. Click **Next step** or any diagram node to explore the
agent flow; change the bill and tip fields to see the example calculation.

```mermaid
flowchart TD
    A[User asks for a tip calculation] --> B[ADK sends request to the agent]
    B --> C{Bill amount and tip percentage provided?}
    C -- No --> D[Agent asks for the missing value]
    D --> A
    C -- Yes --> E[Agent calls calculate_tip]
    E --> F[Python tool calculates tip and total]
    F --> G[Tool returns the numbers to the agent]
    G --> H[Agent explains the bill, tip, and total]
    H --> I[User receives the answer]
```

## What to explore

- `root_agent` in `simple_agent/agent.py` defines the model, identity,
  instructions, and available tools.
- `calculate_tip` is a normal Python function. ADK exposes it as a tool and
  uses its type hints and docstring to describe the tool to the model.
- The model decides when to call the tool; Python performs the arithmetic.
