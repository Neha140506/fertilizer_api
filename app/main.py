from fastapi import FastAPI
from .routers import recommend

app = FastAPI(
    title="🌱 Smart Fertilizer Recommendation API",
    description="Provides dynamic fertilizer suggestions based on soil, crop, and live weather data.",
    version="1.0.0"
)

app.include_router(recommend.router)

@app.get("/")
def root():
    return {"message": "Welcome to the Smart Fertilizer Recommendation API!"}
