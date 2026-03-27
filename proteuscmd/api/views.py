from ..models.views.views import GetViewsListResponse, View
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