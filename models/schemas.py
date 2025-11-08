from pydantic import BaseModel, Field
from typing import Optional, List


class APIModel(BaseModel):
    id: int
    emoji: str
    title: str
    description: str
    documentation: str
    methods: int
    health: int = Field(ge=0, le=100, description="Health score from 0 to 100")
    popularity: int = Field(ge=0, description="Popularity score")
    avg_reliability: int = Field(ge=0, le=100, description="Average reliability from 0 to 100")
    avg_error: int = Field(ge=0, le=100, description="Average error rate from 0 to 100")
    avg_latency: int = Field(ge=0, description="Average latency in milliseconds")
    source: str

    class Config:
        json_schema_extra = {
            "example": {
                "id": 220,
                "emoji": "⚠️",
                "title": "404 Error Handler",
                "description": "This API is designed to help developers manage and respond to 404 errors...",
                "documentation": "http://ccdb.hemiola.com/",
                "methods": 1,
                "health": 25,
                "popularity": 937,
                "avg_reliability": 0,
                "avg_error": 100,
                "avg_latency": 0,
                "source": "https://freepublicapis.com/404-error-handler"
            }
        }


class APIResponse(BaseModel):
    api: APIModel


class APIListResponse(BaseModel):
    apis: List[APIModel]
    total: int
    skip: int
    limit: int

