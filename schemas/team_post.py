from pydantic import BaseModel

class TeamPostCreate(BaseModel):
    leader_id: int
    team_name: str
    idea: str
    required_position: str

class TeamPostResponse(BaseModel):
    id: int
    leader_id: int
    team_name: str
    idea: str
    required_position: str

    class Config:
        from_attributes = True