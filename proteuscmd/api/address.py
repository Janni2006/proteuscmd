from bluecat_libraries.address_manager.apiv2 import Client, MediaType
from ..models.ipv4_and_ipv6.ip_address import GetIPAddressesResponse, IPv4AddressModel, IPv6AddressModel, IPAddressModel
from ipaddress import ip_address, IPv4Address, IPv6Address
from ..models.common.resource import ResourceType

class AddressClient:
    def __init__(self, proteus: Client):
        self.__proteus = proteus

    def getAll(self):
        response = self.__proteus.http_get('/addresses', media_type=MediaType.JSON)
        return GetIPAddressesResponse.model_validate(response).addresses
    
    def getById(self, id: int):
        response = self.__proteus.http_get(f'/addresses/{id}', media_type=MediaType.JSON)
        parse_response = IPAddressModel.model_validate({'data': [response]})
        if parse_response.type == ResourceType.IPv4Address:
            return IPv4AddressModel.model_validate(response)
        elif parse_response.type == ResourceType.IPv6Address:
            return IPv6AddressModel.model_validate(response)
        else:
            raise ValueError(f"Unexpected address type: {parse_response.type}")
        
    def getByIp(self, ip: IPv4Address | IPv6Address):
        params = {
            'address': ip.compressed
        }
        response = self.__proteus.http_get('/addresses', media_type=MediaType.JSON, params=params)
        addresses = GetIPAddressesResponse.model_validate(response).addresses
        if not addresses:
            return None
        elif len(addresses) > 1:
            raise ValueError(f"Multiple addresses found for IP: {ip.compressed}")
        
        address = addresses[0]
        if ip.version == 4 and ip_address(address.ipAddress).version == ip.version:
            return IPv4AddressModel.model_validate(address)
        elif ip.version == 6 and ip_address(address.ipAddress).version == ip.version:
            return IPv6AddressModel.model_validate(address)
        else:
            raise ValueError(f"Unexpected address type: {type(address)}")
        
    def getByIPandNetwork(self, ip: IPv4Address | IPv6Address, network_id: int):
        params = {
            'address': ip.compressed,
        }
        response = self.__proteus.http_get(f'/network/{network_id}/addresses', media_type=MediaType.JSON, params=params)
        addresses = GetIPAddressesResponse.model_validate(response).addresses
        if not addresses:
            return None
        elif len(addresses) > 1:
            raise ValueError(f"Multiple addresses found for IP: {ip.compressed} and network ID: {network_id}")
        
        address = addresses[0]
        if ip.version == 4 and ip_address(address.ipAddress).version == ip.version:
            return IPv4AddressModel.model_validate(address)
        elif ip.version == 6 and ip_address(address.ipAddress).version == ip.version:
            return IPv6AddressModel.model_validate(address)
        else:
            raise ValueError(f"Unexpected address type: {type(address)}")
        
    def deleteById(self, id: int):
        return self.__proteus.http_delete(f'/addresses/{id}', media_type=MediaType.JSON)