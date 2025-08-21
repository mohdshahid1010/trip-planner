from pydantic import BaseModel


class SearchCriteria:
    startDate: str
    endDate: str
    destination: str


class ItineraryRequest(BaseModel):
    searchCriteria: SearchCriteria