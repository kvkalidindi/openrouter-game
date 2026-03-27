import logging

from google.adk.agents import LlmAgent
from google.adk.models.lite_llm import LiteLlm
from pydantic import BaseModel

from tic_tac_toe.sub_agents.player.prompt import (
    PLAYER_INSTRUCTIONS,
)
from tic_tac_toe.sub_agents.player.tools import (
    get_next_best_move,
    get_random_move,
)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class Turn(BaseModel):
    """Schema representing the structured output of a player turn."""

    player: int
    position: int
    strategy: str


def create_player_agent(player_id: int, model_name: str) -> LlmAgent:
    """Create a Tic-Tac-Toe player agent."""
    return LlmAgent(
        model=LiteLlm(
            model=model_name,
            api_base="https://openrouter.ai/api/v1",
        ),
        name=f"player{player_id}",
        description=f"Tic Tac Toe Player {player_id}",
        instruction=PLAYER_INSTRUCTIONS.replace("{{player_id}}", str(player_id)),
        output_schema=Turn,
        output_key="turn",
        tools=[get_next_best_move, get_random_move],
    )


player1_agent = create_player_agent(1, "openrouter/openai/gpt-5.2")
player2_agent = create_player_agent(2, "openrouter/qwen/qwen3.5-9b")
