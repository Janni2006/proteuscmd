# This File defines IPAdress models which are used for example in:
# -  /api/v2/addresses

from pydantic import BaseModel, Field
from enum import Enum
from ..common.configuration.configuration import ConfigurationReference

class IpAddressType(str, Enum):
    IPV4 = "IPv4Address"
    IPV6 = "IPv6Address"

class IPAddressState(str, Enum):
    UNASSIGNED = "UNASSIGNED"
    DHCP_ABANDONED = "DHCP_ABANDONED"
    DHCP_ALLOCATED = "DHCP_ALLOCATED"
    DHCP_EXCLUDED = "DHCP_EXCLUDED"
    DHCP_FREE = "DHCP_FREE"
    DHCP_LEASED = "DHCP_LEASED"
    DHCP_RESERVED = "DHCP_RESERVED"
    DHCP_UNASSIGNED = "DHCP_UNASSIGNED"
    GATEWAY = "GATEWAY"
    RESERVED = "RESERVED"
    RESTRICTED = "RESTRICTED"
    STATIC = "STATIC"

class MacAddress(BaseModel):
    

class IPAddress(BaseModel):
    id: int = Field(..., description="The resource identifier.")
    name: str = Field(..., description="The name of the IP address.")
    configuration: ConfigurationReference = Field(..., description="The configuration reference for the IP address.")
    state: IPAddressState = Field(..., description="The state of the IP address.")
    macAdress: