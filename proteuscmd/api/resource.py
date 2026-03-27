from bluecat_libraries.address_manager.apiv2 import Client, MediaType
from ..models.common.resource import BaseResource, ResourceType
from ..models.resource.get_resource import *
from ..models.resource.post_resource import *

class ResourceClient:
    def __init__(self, proteus):
        self.__proteus = proteus

    def getAll(self, resource_type: str):
        response = self.__proteus.get(f'/{resource_type}', media_type=MediaType.JSON)
        return GetResourceResponse.model_validate(response).resource
    
    def getById(self, id: int):
        response = self.__proteus.get(f'/resourceRecords/{id}', media_type=MediaType.JSON)
        base = BaseResource.model_validate(response)

        ''''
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
        '''

        match base.type:
            case ResourceType.AliasRecord:
                return AliasRecordModel.model_validate(response)
            case ResourceType.ExternalHostRecord:
                return ExternalHostRecordModel.model_validate(response)
            case ResourceType.GenericRecord:
                return GenericRecordModel.model_validate(response)
            case ResourceType.HINFORecord:
                return HINFORecordModel.model_validate(response)
            case ResourceType.HostRecord:
                return HostRecordModel.model_validate(response)
            case ResourceType.HTTPSRecord:
                return HTTPSRecordModel.model_validate(response)
            case ResourceType.MXRecord:
                return MXRecordModel.model_validate(response)
            case ResourceType.NAPTRRecord:
                return NAPTRecordModel.model_validate(response)
            case ResourceType.SRVRecord:
                return SRVRecordModel.model_validate(response)
            case ResourceType.SVCBRecord:
                return SVCBRecordModel.model_validate(response)
            case ResourceType.TXTRecord:
                return TXTRecordModel.model_validate(response)
            case ResourceType.URIRecord:
                return URIRecordModel.model_validate(response)
            case _:
                raise ValueError(f"Unexpected resource type: {base.type}")
            
    def filterByName(self, name:str, resource_type: Literal["AliasRecord", "ExternalHostRecord", "GenericRecord", "HINFORecord", "HostRecord", "HTTPSRecord", "MXRecord", "NAPTRRecord", "SRVRecord", "SVCBRecord", "TXTRecord", "URIRecord"]|None = None):
        if resource_type is None:
            params = {
                'filter': f"name:'{name}'"
            }
        else:
            params = {
                'filter': f"name:'{name}' and type:'{resource_type}'",
            }
        response = self.__proteus.get(f'/resourceRecords', media_type=MediaType.JSON, params=params)
        return GetResourceResponse.model_validate(response).resource
    
    def filterByType(self, resource_type: Literal["AliasRecord", "ExternalHostRecord", "GenericRecord", "HINFORecord", "HostRecord", "HTTPSRecord", "MXRecord", "NAPTRRecord", "SRVRecord", "SVCBRecord", "TXTRecord", "URIRecord"]):
        params = {
            'filter': f"type:'{resource_type}'",
        }
        response = self.__proteus.get(f'/resourceRecords', media_type=MediaType.JSON, params=params)
        return GetResourceResponse.model_validate(response).resource
    
    def create(self, type: RecordResourceType, params: AliasRecordPostRequestBody | ExternalHostRecordPostRequestBody | GenericRecordPostRequestBody | HINFORecordPostRequestBody  | HTTPSRecordPostRequestBody | MXRecordPostRequestBody | NAPTRecordPostRequestBody | SRVRecordPostRequestBody | SVCBRecordPostRequestBody | TXTRecordPostRequestBody | URIRecordPostRequestBody):
        match type:
            case RecordResourceType.AliasRecord:
                body = AliasRecordPostRequestBody.model_validate(params)
            case RecordResourceType.ExternalHostRecord:
                body = ExternalHostRecordPostRequestBody.model_validate(params)
            case RecordResourceType.GenericRecord:
                body = GenericRecordPostRequestBody.model_validate(params)
            case RecordResourceType.HINFORecord:
                body = HINFORecordPostRequestBody.model_validate(params)
            case RecordResourceType.HTTPSRecord:
                body = HTTPSRecordPostRequestBody.model_validate(params)
            case RecordResourceType.MXRecord:
                body = MXRecordPostRequestBody.model_validate(params)
            case RecordResourceType.NAPTRRecord:
                body = NAPTRecordPostRequestBody.model_validate(params)
            case RecordResourceType.SRVRecord:
                body = SRVRecordPostRequestBody.model_validate(params)
            case RecordResourceType.SVCBRecord:
                body = SVCBRecordPostRequestBody.model_validate(params)
            case RecordResourceType.TXTRecord:
                body = TXTRecordPostRequestBody.model_validate(params)
            case RecordResourceType.URIRecord:
                body = URIRecordPostRequestBody.model_validate(params)
            case _:
                raise ValueError(f"Unexpected resource type: {type}")
        
        response = self.__proteus.http_post('/resourceRecords', media_type=MediaType.JSON, json=body.model_dump(by_alias=True))
        match type:
            case RecordResourceType.AliasRecord:
                result = AliasRecordModel.model_validate(response)
            case RecordResourceType.ExternalHostRecord:
                result = ExternalHostRecordModel.model_validate(response)
            case RecordResourceType.GenericRecord:
                result = GenericRecordModel.model_validate(response)
            case RecordResourceType.HINFORecord:
                result = HINFORecordModel.model_validate(response)
            case RecordResourceType.HTTPSRecord:
                result = HTTPSRecordModel.model_validate(response)
            case RecordResourceType.MXRecord:
                result = MXRecordModel.model_validate(response)
            case RecordResourceType.NAPTRRecord:
                result = NAPTRecordModel.model_validate(response)
            case RecordResourceType.SRVRecord:
                result = SRVRecordModel.model_validate(response)
            case RecordResourceType.SVCBRecord:
                result = SVCBRecordModel.model_validate(response)
            case RecordResourceType.TXTRecord:
                result = TXTRecordModel.model_validate(response)
            case RecordResourceType.URIRecord:
                result = URIRecordModel.model_validate(response)
            case _:
                raise ValueError(f"Unexpected resource type: {type}")
        
        return result
    

    def deleteById(self, id: int):
        return self.__proteus.http_delete(f'/resourceRecords/{id}')