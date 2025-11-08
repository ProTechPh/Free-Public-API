from fastapi import APIRouter, HTTPException, Query
from typing import Optional
from models.schemas import APIModel, APIResponse, APIListResponse
from services.data_loader import DataLoader

router = APIRouter(prefix="/apis", tags=["APIs"])

data_loader: Optional[DataLoader] = None


def set_data_loader(loader: DataLoader) -> None:
    global data_loader
    data_loader = loader


@router.get("", response_model=APIListResponse)
async def list_apis(
    skip: int = Query(0, ge=0, description="Number of records to skip"),
    limit: int = Query(10, ge=1, le=100, description="Maximum number of records to return"),
    search: Optional[str] = Query(None, description="Search term for title or description"),
    min_health: Optional[int] = Query(None, ge=0, le=100, description="Minimum health score"),
    min_popularity: Optional[int] = Query(None, ge=0, description="Minimum popularity score"),
    min_methods: Optional[int] = Query(None, ge=1, description="Minimum number of methods"),
    sort_by: Optional[str] = Query(
        None,
        description="Sort field (popularity, health, avg_latency, title). Prefix with '-' for descending"
    )
) -> APIListResponse:
    if data_loader is None:
        raise HTTPException(status_code=500, detail="Data loader not initialized")
    
    apis, total = data_loader.get_paginated(
        skip=skip,
        limit=limit,
        search_term=search,
        min_health=min_health,
        min_popularity=min_popularity,
        min_methods=min_methods,
        sort_by=sort_by
    )
    
    return APIListResponse(apis=apis, total=total, skip=skip, limit=limit)


@router.get("/{api_id}", response_model=APIResponse)
async def get_api_by_id(api_id: int) -> APIResponse:
    if data_loader is None:
        raise HTTPException(status_code=500, detail="Data loader not initialized")
    
    api = data_loader.get_by_id(api_id)
    
    if api is None:
        raise HTTPException(status_code=404, detail=f"API with ID {api_id} not found")
    
    return APIResponse(api=api)


@router.get("/search", response_model=APIListResponse)
async def search_apis(
    q: str = Query(..., description="Search query for title or description"),
    skip: int = Query(0, ge=0, description="Number of records to skip"),
    limit: int = Query(10, ge=1, le=100, description="Maximum number of records to return"),
    min_health: Optional[int] = Query(None, ge=0, le=100, description="Minimum health score"),
    min_popularity: Optional[int] = Query(None, ge=0, description="Minimum popularity score"),
    sort_by: Optional[str] = Query(
        None,
        description="Sort field (popularity, health, avg_latency, title). Prefix with '-' for descending"
    )
) -> APIListResponse:
    if data_loader is None:
        raise HTTPException(status_code=500, detail="Data loader not initialized")
    
    apis, total = data_loader.get_paginated(
        skip=skip,
        limit=limit,
        search_term=q,
        min_health=min_health,
        min_popularity=min_popularity,
        sort_by=sort_by
    )
    
    return APIListResponse(apis=apis, total=total, skip=skip, limit=limit)

