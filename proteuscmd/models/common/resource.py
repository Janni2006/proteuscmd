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
    IPv4Address = "IPv4Address"
    IPv6Address = "IPv6Address"

    # Zones
    ENUMNumberZone = "ENUMNumberZone"
    ENUMZone = "ENUMZone"
    ExternalHostsZone = "ExternalHostsZone"
    InternalRootZone = "InternalRootZone"
    ResponsePolicyZone = "ResponsePolicyZone"
    Zone = "Zone"

    # Resource Records
    ResourceRecord = "ResourceRecord"
    AliasRecord = "AliasRecord"
    ExternalHostRecord = "ExternalHostRecord"
    GenericRecord = "GenericRecord"
    HINFORecord = "HINFORecord"
    HostRecord = "HostRecord"
    HTTPSRecord = "HTTPSRecord"
    MXRecord = "MXRecord"
    NAPTRRecord = "NAPTRRecord"
    SRVRecord = "SRVRecord"
    SVCBRecord = "SVCBRecord"
    TXTRecord = "TXTRecord"
    URIRecord = "URIRecord"


class BaseResource(BaseModel):
    id: int = Field(..., description="The resource identifier.")
    name: str = Field(..., description="The name of the resource.")
    type: ResourceType = Field(..., description="The type of the resource.")

class GetResourceListResponse(BaseModel):
    resources: list[BaseResource] = Field(..., description="The list of resources.", alias="data")