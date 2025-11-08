from typing import List, Optional
import httpx
from models.schemas import APIModel


class DataLoader:
    def __init__(self, api_url: str = "https://www.freepublicapis.com/api/apis/"):
        self.api_url = api_url
        self._data: List[APIModel] = []
    
    async def load_data(self) -> None:
        async with httpx.AsyncClient(timeout=30.0) as client:
            response = await client.get(self.api_url)
            response.raise_for_status()
            raw_data = response.json()
        
        self._data = [APIModel(**item) for item in raw_data]
    
    def get_all(self) -> List[APIModel]:
        return self._data
    
    def get_by_id(self, api_id: int) -> Optional[APIModel]:
        for api in self._data:
            if api.id == api_id:
                return api
        return None
    
    def search(
        self,
        search_term: Optional[str] = None,
        min_health: Optional[int] = None,
        min_popularity: Optional[int] = None,
        min_methods: Optional[int] = None,
        sort_by: Optional[str] = None
    ) -> List[APIModel]:
        results = self._data.copy()
        
        if search_term:
            search_lower = search_term.lower()
            results = [
                api for api in results
                if search_lower in api.title.lower() or search_lower in api.description.lower()
            ]
        
        if min_health is not None:
            results = [api for api in results if api.health >= min_health]
        
        if min_popularity is not None:
            results = [api for api in results if api.popularity >= min_popularity]
        
        if min_methods is not None:
            results = [api for api in results if api.methods >= min_methods]
        
        if sort_by:
            reverse = sort_by.startswith("-")
            sort_field = sort_by.lstrip("-")
            
            if sort_field == "popularity":
                results.sort(key=lambda x: x.popularity, reverse=reverse)
            elif sort_field == "health":
                results.sort(key=lambda x: x.health, reverse=reverse)
            elif sort_field == "avg_latency":
                results.sort(key=lambda x: x.avg_latency, reverse=reverse)
            elif sort_field == "title":
                results.sort(key=lambda x: x.title.lower(), reverse=reverse)
        
        return results
    
    def get_paginated(
        self,
        skip: int = 0,
        limit: int = 10,
        search_term: Optional[str] = None,
        min_health: Optional[int] = None,
        min_popularity: Optional[int] = None,
        min_methods: Optional[int] = None,
        sort_by: Optional[str] = None
    ) -> tuple[List[APIModel], int]:
        results = self.search(
            search_term=search_term,
            min_health=min_health,
            min_popularity=min_popularity,
            min_methods=min_methods,
            sort_by=sort_by
        )
        
        total = len(results)
        paginated_results = results[skip:skip + limit]
        
        return paginated_results, total

