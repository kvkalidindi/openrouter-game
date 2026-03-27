# Tic-Tac-Toe Multi-Agent System

This project implements a multi-agent system to manage a Tic-Tac-Toe tournament where two players compete against each other during multiple rounds. Built with [Google ADK](https://google.github.io/adk-docs/) (Agent Development Kit) and [LiteLLM](https://docs.litellm.ai/), with all LLM calls routed through [OpenRouter](https://openrouter.ai/).

## Architecture

The system uses a hierarchical agent structure:

```
Tournament Agent (root)
└── Game Agent
    ├── Player 1 Agent (GPT-5.2)
    ├── Player 2 Agent (Qwen 3.5-9B)
    └── Commentator Agent (DeepSeek R1)
```

- **Tournament Agent** — Orchestrates a series of games, tracks results, and provides standings.
- **Game Agent** — A custom `BaseAgent` that manages the board, alternates turns between players, checks for wins/draws, and triggers commentary after each move. Supports `LIVE` and `MOCK` modes.
- **Player Agents** — Each player uses a different LLM and can play using one of three strategies:
  - `MODEL` — The LLM picks its own move (default).
  - `MINIMAX` — Uses a minimax algorithm tool for optimal play.
  - `RANDOM` — Picks a random valid move.
- **Commentator Agent** — Provides play-by-play commentary after each move.

## Prerequisites

- Python 3.12+
- [uv](https://docs.astral.sh/uv/)

## Setup

1. Install dependencies:

   ```bash
   uv sync
   ```

2. Set your OpenRouter API key:

   ```bash
   export OPENROUTER_API_KEY=...
   ```

## Running

Interactive mode (terminal):

```bash
adk run src/tic_tac_toe
```

Web UI:

```bash
adk web src/tic_tac_toe
```

Once running, ask the tournament agent to start a game or check the standings.
