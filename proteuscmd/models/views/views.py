from pydantic import BaseModel, Field
from ipaddress import IPv4Address, IPv6Address

class View(BaseModel):
    id: int = Field(..., description="The resource identifier.")
    name: str = Field(..., description="The name of the view.")
    deviceRegistrationEnabled: bool = Field(..., description="Indicates whether DNS redirection has been enabled for use with the BlueCat Device Registration Portal.")
    deviceRegistrationPortalAddress: IPv4Address | None = Field(default=None, description="The IPv4 address of the BlueCat Device Registration Portal.")

class GetViewsListResponse(BaseModel):
    views: list[View] = Field(..., description="The list of view resources.", alias="data")