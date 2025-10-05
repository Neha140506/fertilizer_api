from fastapi import APIRouter
from ..schemas.recommend_schema import RecommendRequest, RecommendResponse
from ..core.model_utils import train_fertilizer_model
from ..core.recommend_utils import recommend_fertilizer

router = APIRouter(prefix="/recommend", tags=["Fertilizer Recommendation"])

model, preprocessor = train_fertilizer_model()

@router.post("/", response_model=RecommendResponse)
def get_recommendation(req: RecommendRequest):
    result = recommend_fertilizer(req.soil_type, req.crop_type, req.growth_stage, req.location, model, preprocessor)
    if "error" in result:
        return {"location": "Unknown", "forecast": "", "fertilizer": "Error", "pattern": result["error"], "duration": ""}
    return result
