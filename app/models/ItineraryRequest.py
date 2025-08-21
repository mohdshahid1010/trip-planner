from pydantic import BaseModel


class SearchCriteria:
    pass


class ItineraryRequest(BaseModel):
    searchCriteria: SearchCriteria 