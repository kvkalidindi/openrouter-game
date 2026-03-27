# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

A multi-agent Tic-Tac-Toe tournament system built with Google ADK (Agent Development Kit) and LiteLLM, where LLM-powered players compete against each other across multiple rounds. All LLM calls route through OpenRouter.

## Commands

- **Install dependencies:** `uv sync`
- **Run the agent:** `adk run src/tic_tac_toe` (interactive mode)
- **Run with web UI:** `adk web src/tic_tac_toe`
- **Python version:** 3.12 (managed via `.python-version`)

## Environment Variables

- `OPENROUTER_API_KEY` — required for all LLM calls via OpenRouter

## Architecture

The system uses a hierarchical multi-agent architecture with Google ADK:

**Tournament Agent** (`src/tic_tac_toe/agent.py`) — The `root_agent`. An `LlmAgent` that orchestrates the tournament, delegates individual games to the game sub-agent, and tracks results via `after_agent_callback`. Uses the `tally` tool for standings.

**Game Agent** (`src/tic_tac_toe/sub_agents/game/agent.py`) — A custom `BaseAgent` subclass (`Game`) that manages game flow. Overrides `_run_async_impl` to alternate between player agents and the commentator each turn. Supports `LIVE` mode (actual play) and `MOCK` mode (random outcomes). Board state, positions, and candidates are shared via session state.

**Player Agents** (`src/tic_tac_toe/sub_agents/player/agent.py`) — Two `LlmAgent` instances created via `create_player_agent()` factory. Players output structured JSON (`Turn` schema) with `output_key="turn"`. Three strategies available: MINIMAX (optimal via minimax tool), RANDOM (random move tool), MODEL (LLM decides on its own).

**Commentator Agent** (`src/tic_tac_toe/sub_agents/commentator/agent.py`) — An `LlmAgent` that provides play-by-play commentary after each move. Prints the board via `before_agent_callback` and logs commentary via `after_agent_callback`.

### Key Patterns

- **State sharing:** Agents communicate through `ctx.session.state` / `tool_context.state` — board state, moves, results all flow through session state dictionaries.
- **Prompts live in separate `prompt.py` files** alongside each agent, using string templates with `{state_key}` for ADK state injection and `{{placeholder}}` for Python `.replace()` substitution.
- **Tools** in `src/tic_tac_toe/tools.py` include game logic (`get_winner`) and tournament utilities (`tally`). Player-specific tools (minimax, random move) are in `src/tic_tac_toe/sub_agents/player/tools.py`.
