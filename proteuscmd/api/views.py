from ..models.views.views import GetViewsListResponse, View
from ..models.views.zones import GetZonesListResponse
from bluecat_libraries.address_manager.apiv2 import Client, MediaType


class ViewsClient:
    def __init__(self, proteus: Client):
        self.__proteus: Client = proteus

    def getAllViews(self) -> list[View]:
        response = self.__proteus.http_get('/views', media_type=MediaType.JSON)
        return GetViewsListResponse.model_validate(response).views
    
    def getViewById(self, id: int) -> View:
        response = self.__proteus.http_get(f'/views/{id}', media_type=MediaType.JSON)
        return View.model_validate(response)
    
    def getViewByConfigurationId(self, configuration_id: int) -> list[View]:
        response = self.__proteus.http_get(f'/configurations/{configuration_id}/views', media_type=MediaType.JSON)
        return GetViewsListResponse.model_validate(response).views
    
    def filterViewsByName(self, name: str, configuration_id: int|None = None) -> list[View]:
        params = {
            'filter': f"name:'{name}'"
        }
        if configuration_id:
            response = self.__proteus.http_get(f'/configurations/{configuration_id}/views', media_type=MediaType.JSON, params=params)
        else:
            response = self.__proteus.http_get('/views', media_type=MediaType.JSON, params=params)
        return GetViewsListResponse.model_validate(response).views
    
class ZoneClient:
    def __init__(self, proteus: Client):
        self.__proteus: Client = proteus
    
    def getAll(self):
        response = self.__proteus.http_get('/zones', media_type=MediaType.JSON)

        return GetZonesListResponse.model_validate(response).zones
    
    def getById(self, id: int):
        response = self.__proteus.http_get(f'/zones/{id}', media_type=MediaType.JSON)
        return GetZonesListResponse.model_validate({'data': [response]}).zones[0]
