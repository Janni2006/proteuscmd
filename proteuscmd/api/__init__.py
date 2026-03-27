import ipaddress
import requests
from bluecat_libraries.address_manager.apiv2 import Client, MediaType
from ..models.common.resource import ResourceType

from .configuration import ConfigurationClient
from .ranges import RangesClient
from .views import ViewsClient, ZoneClient
from .address import AddressClient
from .resource import ResourceClient

from ipaddress import IPv4Address, IPv6Address

from typing import Literal

class Proteus:

    __user: str = ''
    __password: str = ''
    __base_url: str = ''
    __replacements: dict[str, str] = {}

    def __init__(self, user, password, base_url, replacements):
        self.__user = user
        self.__password = password
        self.__base_url = base_url
        self.__replacements = replacements
        self.__proteus = Client(base_url)


        self.__ranges_client = RangesClient(self.__proteus)
        self.__view_client = ViewsClient(self.__proteus)
        self.__configuration_client = ConfigurationClient(self.__proteus)
        self.__address_client = AddressClient(self.__proteus)
        self.__zone_client = ZoneClient(self.__proteus)
        self.__resource_client = ResourceClient(self.__proteus)

    def __enter__(self):
        self.login()
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.logout()

    def __url(self, path):
        '''Build URL based on configuration.
        '''
        path = path.lstrip('/')
        return f'{self.__base_url}/api/v2/{path}'

    def __post(self, path, params):
        if not self.__proteus.is_authenticated:
            self.login()

        # Only 200 is an expected status code by default, every other code should raise an exception??
        response = self.__proteus.http_post(path, params=params, timeout=30) 
        
        if type(response) == dict[str, str]:
            try:
                return response['data']
            except KeyError:
                raise Exception(f'Error from requesting {path}: {response}')
        else:
            return response

    def __get(self, path, params):
        if not self.__proteus.is_authenticated:
            self.login()

        # Only 200 is an expected status code by default, every other code should raise an exception??
        response = self.__proteus.http_get(path, params=params, timeout=30)
        
        if type(response) == dict[str, str]:
            try:
                return response['data']
            except KeyError:
                raise Exception(f'Error from requesting {path}: {response}')
        else:
            return response

    def __delete(self, path, params):
        if not self.__proteus.is_authenticated:
            self.login()

        # Only 200 is an expected status code by default, every other code should raise an exception??
        response = self.__proteus.http_delete(path, params=params, timeout=30)
        
        if type(response) == dict[str, str]:
            try:
                return response['data']
            except KeyError:
                raise Exception(f'Error from requesting {path}: {response}')
        else:
            return response

    def __parse_domain(self, domain):
        for src, to in self.__replacements.items():
            domain = domain.replace(src, to)
        fragments = list(filter(bool, domain.split('.')[::-1]))
        return fragments[:-1], fragments[-1]

    def __record_type_from_target(self, targets):
        '''Return type of record based on the target.
        HostRecord if the target is an IP address,
        AliasRecord if it is a domain
        '''
        try:
            for target in targets:
                ipaddress.ip_address(target)
            return 'HostRecord'
        except ValueError:
            if len(targets) != 1:
                raise ValueError('Multiple targets must all be IP addresses')
            return 'AliasRecord'

    def __parse_properties(self, properties):
        '''Take the property string returned by Proteus and turn it into a
        dictionary containing the key-value pairs.
        '''
        properties = properties.split('|')
        properties = [prop.split('=', 1) for prop in properties if prop]
        return {prop[0]: prop[1] for prop in properties}

    def login(self):
        '''Logging in at Proteus.
        '''
        self.__proteus.login(self.__user, self.__password)

    def logout(self):
        '''Logout from BlueCat
        '''
        self.__proteus.logout()

    def get_entities_by_name(self, name, parent, object_type: ResourceType):
        match object_type:
            case ResourceType.IPv4DHCPRange:
                return self.__ranges_client
            case _:
                raise ValueError("The provided object_type ist not yet implemented.")

    def get_entities(self, parent: int, object_type: ResourceType):
        params = {'count': 50,
                  'parentId': parent,
                  'start': 0,
                  'type': object_type}
        return self.__get('getEntities', params)

    def assign_ip4_address(self, conf_id, status, ip, mac, properties,
                           hostname=None, view=None):
        status = status.upper()
        if status not in ['STATIC', 'RESERVED', 'DHCP_RESERVED']:
            raise Exception(f'Invalid status: {status}')

        props = '|'.join([f'{k}={v}' for k, v in properties.items()])

        params = {'action': f'MAKE_{status}',
                  'configurationId': conf_id,
                  'ip4Address': ip,
                  'macAddress': mac,
                  'properties': props}

        if hostname and view:
            view_ids = [x[1] for x in self.get_requested_views(view)]
            hosts = ','.join([f'{hostname},{v},true,false' for v in view_ids])
            params['hostInfo'] = hosts
        return self.__post('assignIP4Address', params)

    def assign_ip6_address(self, container_id, status, ip, mac, properties,
                           hostname=None, view=None):
        if ip.version != 6:
            raise TypeError(f'Address must be IPv6: {ip}')

        status = status.upper()
        if status not in ['STATIC', 'DHCP_RESERVED']:
            raise Exception(f'Invalid status: {status}')

        # IPv4 properties contain the address name
        # IPv6 uses a separate field *arrgh!!*
        props = '|'.join([
            f'{k}={v}'
            for k, v in properties.items()
            if k != 'name'])

        # We need to create the IPv6 address before assigning it
        params = {'address': ip.compressed,
                  'containerId': container_id,
                  'properties': props,
                  'type': 'IP6Address'}
        if properties.get('name'):
            params['name'] = properties['name']
        self.__post('addIP6Address', params)

        # Assign newly created IPv6 address
        props = f'{props}|reserveUsing=MAC_ADDRESS'
        params = {'action': f'MAKE_{status}',
                  'address': ip.compressed,
                  'containerId': container_id,
                  'macAddress': mac,
                  'properties': props}
        # Also pass along hostname information
        if hostname and view:
            result = []
            for view_id in [x[1] for x in self.get_requested_views(view)]:
                host_info = f'{view_id},{hostname},false,true'
                params['hostInfo'] = host_info
                result.append(self.__post('assignIP6Address', params))
            return result
        else:
            return self.__post('assignIP6Address', params)



    def get_container_by_ip(self, address: IPv4Address | IPv6Address, conf_id):        
        return self.__ranges_client.getRangeByIp(address)

    def get_ip_address(self, ip: IPv4Address|IPv6Address, container_id: int | None = None):
        if container_id:
            data = self.__address_client.getByIPandNetwork(ip, container_id)
        else:            
            data = self.__address_client.getByIp(ip)
        
        # TODO: Check if there are properties which have to be split here (according to specification there are none)
        # if data.get('properties'):
        #     data['properties'] = self.__parse_properties(data['properties'])

        return data

    def delete_ip_address(self, ip: IPv4Address | IPv6Address, container_id: int | None = None):
        object_id = self.get_ip_address(ip)
        if not object_id:
            raise ValueError(f"No address found for IP: {ip}")
        
        return self.__address_client.deleteById(object_id.id)

    def get_requested_views(self, view_arg: Literal['intern', 'extern', 'all']):
        '''Get requested views.
        view_arg can be intern, extern or all.
        It controls if this will return the view intern, extern or both.
        '''
        # get configuration_id
        configuration = self.__configuration_client.getDefaultConfiguration()

        if not configuration:
            raise Exception('No default configuration found.')

        views_ids: list[tuple[Literal["intern", "extern"], int]] = []

        if view_arg in ('all', 'intern'):
            data = self.__view_client.filterViewsByName('intern', configuration.id)
            if len(data) > 0:
                views_ids.append(('intern', data[0].id))

        if view_arg in ('all', 'extern'):
            data = self.__view_client.filterViewsByName('extern', configuration.id)
            if len(data) > 0:
                views_ids.append(('extern', data[0].id))

        return views_ids

    def get_record(self, view: int, domain):
        '''Get record for domain in specified view.
        '''

        zones, host = self.__parse_domain(domain)

        # Navigate through zones
        parent = view
        for zone in zones:
            data = self.get_entities_by_name(zone, parent, 'Zone')
            if not data:
                zone_path = ' → '.join(zones)
                raise Exception(f'Zone {zone_path} could not be found.')
            parent = data[0]['id']

        # Get host
        data = self.get_entities_by_name(host, parent, 'HostRecord') \
            + self.get_entities_by_name(host, parent, 'AliasRecord')
        for record in data:
            return self.__parse_properties(record['properties'])
        return {}

    def set_record(self, view, domain, targets):

        record_type = self.__record_type_from_target(targets)

        if record_type == 'HostRecord':
            params = {'absoluteName': domain,
                      'addresses': ','.join(targets),
                      'ttl': -1,
                      'viewId': view}
            return self.__post('addHostRecord', params)

        else:  # add aliias record
            params = {'absoluteName': domain,
                      'linkedRecordName': targets[0],
                      'ttl': -1,
                      'viewId': view}
            return self.__post('addAliasRecord', params)

    def delete_record(self, view: int, domain:str):

        zones, host = self.__parse_domain(domain)

        # Navigate through zones
        parent = view
        for zone in zones:
            data = self.get_entities_by_name(zone, parent, 'Zone')
            parent = data[0]['id']

        # Get host
        data = self.get_entities_by_name(host, parent, 'HostRecord') \
            or self.get_entities_by_name(host, parent, 'AliasRecord')
        if not data:
            return

        payload = {'objectId': data[0]['id']}
        result = self.__delete('delete', payload)
        return result
