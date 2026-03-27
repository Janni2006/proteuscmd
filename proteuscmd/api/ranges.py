from bluecat_libraries.address_manager.apiv2 import Client, MediaType
from ..models.range.range import IPv4Range, IPv6Range, IPRange, getIPv4RangeListResponse, getIPv6RangeListResponse, getRangeListResponse, BaseResource
from ipaddress import IPv4Address, IPv6Address

class RangesClient:
    def __init__(self, proteus):
        self.__proteus = proteus

    def getAllIPv4Ranges(self) -> list[IPv4Range]:
        response = self.__proteus.get('/ranges', media_type=MediaType.JSON, params={"filter": "type:'IPv4DHCPRange'"})
        return getIPv4RangeListResponse.model_validate(response).ranges

    def getAllIPv6Ranges(self) -> list[IPv6Range]:
        response = self.__proteus.get('/ranges', media_type=MediaType.JSON, params={"filter": "type:'IPv6DHCPRange'"})
        return getIPv6RangeListResponse.model_validate(response).ranges

    def getAllRanges(self) -> list[IPv4Range | IPv6Range]:
        response = self.__proteus.get('/ranges', media_type=MediaType.JSON)
        return getRangeListResponse.model_validate(response).ranges

    def getRangeById(self, id: int) -> IPv4Range | IPv6Range:
        response = self.__proteus.get(f'/ranges/{id}', media_type=MediaType.JSON)
        if BaseResource.model_validate(response).type == "IPv4DHCPRange":
            return IPv4Range.model_validate(response)
        elif BaseResource.model_validate(response).type == "IPv6DHCPRange":
            return IPv6Range.model_validate(response)
        else:
            raise ValueError(f"Unexpected range type: {BaseResource.model_validate(response).type}")

    def getRangeByIp(self, ip: IPv4Address | IPv6Address) -> IPv4Range | IPv6Range | None:
        params = {
            "filter": f"range:contains('{ip.compressed}')"
        }
        response = self.__proteus.http_get('/ranges', media_type=MediaType.JSON, params=params)

        if response:
            ranges = getRangeListResponse.model_validate(response).ranges
            if ranges:
                return ranges[0]
        return None
        