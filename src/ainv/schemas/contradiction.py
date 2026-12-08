from pydantic import BaseModel, Field


class ConflictingPair(BaseModel):
    """Indices of the TRIZ parameters involved in a contradiction."""

    improving_ids: list[int] = Field(
        description='IDs (1-39) of the typical TRIZ parameters that are to be improved'
    )
    preserving_ids: list[int] = Field(
        description='IDs (1-39) of the typical TRIZ parameters that are to be preserved'
    )
