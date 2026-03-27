from pydantic import BaseModel, Field
from ..common.resource import BaseResource, ResourceType
from enum import Enum
from pydantic import field_validator

class IPv4RangeType(str, Enum):
    IPv4DHCPRange = "IPv4DHCPRange"

class IPRange(BaseResource):
    range: str = Field(..., description="The range in CIDR notation.")
    
class IPv4Range(IPRange):
    exclusionRanges: list[str] = Field(..., description="The exclusion ranges for the DHCP range. Addresses in each exclusion range will not be dynamically assigned.")
    lowWaterMark: int = Field(..., description="A DHCP alert is triggered when usage falls below this percentage (when too few addresses are in use).")
    highWaterMark: int = Field(..., description="A DHCP alert is triggered when usage exceeds this percentage (when too many addresses are in use).")

    @field_validator('type')
    @classmethod
    def validate_type(cls, v):
        if v != ResourceType.IPv4DHCPRange:
            raise ValueError('type must be IPv4DHCPRange')
        return v

class IPv6Range(IPRange):
    @field_validator('type')
    @classmethod
    def validate_type(cls, v):
        if v != ResourceType.IPv6DHCPRange:
            raise ValueError('type must be IPv6DHCPRange')
        return v
    
class getIPv4RangeListResponse(BaseModel):
    ranges: list[IPv4Range] = Field(..., description="The list of IPv4 range resources.", alias="data")

class getIPv6RangeListResponse(BaseModel):
    ranges: list[IPv6Range] = Field(..., description="The list of IPv6 range resources.", alias="data")

class getRangeListResponse(BaseModel):
    ranges: list[IPv4Range | IPv6Range] = Field(..., description="The list of range resources.", alias="data")