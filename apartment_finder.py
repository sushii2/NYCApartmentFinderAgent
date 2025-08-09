import json
import time
import re
import os
from pydantic import BaseModel, Field
from agno.agent import Agent
from agno.models.openai import OpenAIChat
from firecrawl import FirecrawlApp
from typing import List, Optional
from dotenv import load_dotenv

load_dotenv()

DEFAULT_FIRECRAWL_API_KEY = os.getenv("FIRECRAWL_API_KEY")

class RentalDetails(BaseModel):
    address: str = Field(description="The address of the rental property")
    borough: str = Field(description="The borough of the rental property")
    neighborhoods: List[str] = Field(default_factory=list, description="The neighborhoods in the borough of the rental property")
    price: float = Field(description="The price of the rental property")
    bedrooms: int = Field(description="The number of bedrooms in the rental property")
    bathrooms: int = Field(description="The number of bathrooms in the rental property")
    square_feet: Optional[int] = Field(None, description="The square footage of the rental property")
    amenities: List[str] = Field(default_factory=list, description="A list of amenities for the rental property")
    description: str = Field(description="A description of the rental property")
    url: str = Field(description="The URL of the rental property")
    listing_id: str = Field(description="The unique identifier for the listing")
    date_listed: Optional[str] = Field(None, description="The date the property was listed")
    pet_policy: Optional[str] = Field(None, description="The pet policy for the rental property")
    latitude: Optional[float] = Field(None, description="The latitude of the rental property")
    longitude: Optional[float] = Field(None, description="The longitude of the rental property")
    source: str = Field(description="The source of the listing (e.g., StreetEasy, Zumper)")
    



