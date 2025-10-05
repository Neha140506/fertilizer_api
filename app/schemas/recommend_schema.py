from pydantic import BaseModel

class RecommendRequest(BaseModel):
    soil_type: str
    crop_type: str
    growth_stage: str
    location: str = ""

class RecommendResponse(BaseModel):
    location: str
    forecast: str
    fertilizer: str
    pattern: str
    duration: str
