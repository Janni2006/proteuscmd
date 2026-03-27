# This File defines IPAdress models which are used for example in:
# -  /api/v2/addresses

from pydantic import BaseModel, Field, field_validator
from enum import Enum
from ..common.resource import BaseResource, ResourceType
from datetime import datetime
from ipaddress import IPv4Address , IPv6Address, ip_address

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

class MacAddress(BaseResource):
    macAddress: str = Field(..., description="The MAC address associated with the IP address.", alias="address")

class Device(BaseResource):
    pass

class Location(BaseResource):
    pass

class IPAddressModel(BaseResource):
    state: IPAddressState = Field(..., description="The state of the IP address.")
    macAdress: MacAddress = Field(..., description="The MAC address associated with the IP address.", alias="macAddress")
    device: Device = Field(..., description="The device associated with the IP address.")
    location: Location = Field(..., description="The location associated with the IP address.")
    leaseDateTime: datetime = Field(..., description="The lease date and time of the IP address.", alias="leaseDateTime")
    leaseExpirationDateTime: datetime = Field(..., description="The lease expiration date and time of the IP address.", alias="leaseExpirationDateTime")
    remoteId: str = Field(..., description="The remote ID associated with the IP address.")
    ipAddress: str = Field(..., description="The IP address in string format.", alias="ipAddress")


class IPv4AddressModel(IPAddressModel):
    ipv4Address: IPv4Address = Field(..., description="The IPv4 address in dotted-decimal notation.", alias="ipAddress")

class IPv6AddressModel(IPAddressModel):
    ipv6Address: IPv6Address = Field(..., description="The IPv6 address in standard notation.", alias="ipAddress")

class GetIPAddressesResponse(BaseModel):
    addresses: list[IPv4AddressModel | IPv6AddressModel] = Field(..., description="The list of IP addresses.", alias="data")

    # TODO: Have another look at this validator, its correctness can be challenged
    @field_validator('address', mode="after")
    @classmethod
    def validate_type(cls, addresses):
        ipv4Adresses = []
        ipv6Adresses = []

        for address in addresses:
            ip = ip_address(address.ipAddress)
            if ip.version == 4:
                ipv4Adresses.append(IPv4AddressModel.model_validate(address))
            elif ip.version == 6:
                ipv6Adresses.append(IPv6AddressModel.model_validate(address))
            else:
                raise ValueError(f"Unexpected IP address version: {ip.version}")
        return ipv4Adresses + ipv6Adresses