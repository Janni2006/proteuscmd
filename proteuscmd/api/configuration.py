from bluecat_libraries.address_manager.apiv2 import Client, MediaType
from ..models.configuration.configuration import GetConfigurationsResponse, Configuration


class ConfigurationClient(Client):
    def __init__(self, proteus):
        self.__proteus = proteus

    def getAllConfigurations(self) -> list[Configuration]:
        """
        Get all configurations specified in Proteus.

        Retrieve all configurations from the Proteus system.
        
        This method fetches the complete list of configurations that are defined
        in the Proteus instance by making a GET request to the '/configurations'
        endpoint.
        
        Returns:
            list[Configuration]: A list of Configuration objects representing all
                configurations available in the Proteus system.
        
        Raises:
            RequestException: If the API request to Proteus fails or returns an error.
        """
        response = self.__proteus.get('/configurations', media_type=MediaType.JSON)
        return GetConfigurationsResponse.model_validate(response).configurations

    def getConfiguration(self, filter: str | None = None, limit: int = 10, offset: int = 0) -> list[Configuration]:
        params = {
            'filter': filter,
            'limit': limit,
            'offset': offset
        }
        response = self.__proteus.get('/configurations', params=params, media_type=MediaType.JSON)
        return GetConfigurationsResponse.model_validate(response).configurations
    
    def getConfigurationById(self, id: int) -> list[Configuration]:
        response = self.__proteus.get(f'/configurations/{id}', media_type=MediaType.JSON)
        return GetConfigurationsResponse.model_validate(response).configurations
    
    def getDefaultConfiguration(self) -> Configuration | None: 
        config = self.getConfiguration(filter='default', limit=1, offset=0)
        return config[0] if config else None