from pydantic import BaseModel, Field
from enum import Enum

class ResourceType(str, Enum):
    CONFIGURATION = "Configuration"
    VIEW = "View"
    ZONE = "Zone"
    ADDRESS = "Address"
    RANGE = "Range"
    DEVICE = "Device"
    IPv4DHCPRange = "IPv4DHCPRange"
    IPv6DHCPRange = "IPv6DHCPRange"

class BaseResource(BaseModel):
    id: int = Field(..., description="The resource identifier.")
    name: str = Field(..., description="The name of the resource.")
    type: ResourceType = Field(..., description="The type of the resource.")

class GetResourceListResponse(BaseModel):
    resources: list[BaseResource] = Field(..., description="The list of resources.", alias="data")