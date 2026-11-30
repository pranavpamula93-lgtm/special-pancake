from datetime import datetime
from typing import Optional
from pydantic import BaseModel


class ResourcesBase(BaseModel):
    resource_amount: int
    resource_name: str

class ResourcesCreate(ResourcesBase):
    pass

class ResourcesUpdate(BaseModel):
    resource_amount: Optional[int] = None

class Resources(ResourcesBase):
    id: int

    class ConfigDict:
        from_attributes = True
