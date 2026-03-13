from graph.state import StoryState
from models.gemini_model import get_llm
from models.story_planner_schema import StoryPlan
from prompts.story_planner_system_prompt import SYSTEM_PROMPT


def story_planner_agent(state: StoryState) -> StoryState:
    """
    Story Planner Agent

    Generates a structured story plan based on extracted scene data
    and user preferences.
    """

    llm = get_llm()

    # enforce structured output using pydantic
    structured_llm = llm.with_structured_output(StoryPlan)

    structured_scenes = state["structured_scenes"]
    genre = state["genre"]
    language = state["language"]
    story_length = state["story_length"]

    prompt = f"""
{SYSTEM_PROMPT}

User Preferences:
Genre: {genre}
Language: {language}
Story Length: {story_length}

Extracted Scene Data:
{structured_scenes}

Create a structured story plan that logically connects these scenes.
"""

    story_plan = structured_llm.invoke(prompt)

    # store result in state
    state["story_outline"] = story_plan

    return state