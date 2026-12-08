"""Pydantic data shapes for the pipeline. Only models here -- no agents, no LLM calls."""
from pydantic import BaseModel, Field


class Contradiction(BaseModel):
    """Step A output: a TRIZ technical contradiction extracted from a problem statement."""

    improving_feature: str = Field(description='The parameter we want to improve')
    worsening_feature: str = Field(description='The parameter that degrades as a result')
    restated_problem: str = Field(
        description='One neutral sentence restating the problem in your own words'
    )
    confidence: float = Field(ge=0, le=1, description='How clear the contradiction is')


class ParameterPair(BaseModel):
    """Step B output: a contradiction expressed in the 39 standard TRIZ parameters."""

    reasoning: str = Field(description='Briefly, which standard parameters fit and why')
    improving_id: int = Field(ge=1, le=39, description='ID of the parameter to improve')
    worsening_id: int = Field(ge=1, le=39, description='ID of the parameter that degrades')


class ConflictingPair(BaseModel):
    """Indices of the TRIZ parameters involved in a contradiction."""

    improving_ids: list[int] = Field(
        description='IDs (1-39) of the typical TRIZ parameters that are to be improved'
    )
    preserving_ids: list[int] = Field(
        description='IDs (1-39) of the typical TRIZ parameters that are to be preserved'
    )
