from pydantic import BaseModel, Field
from ..common.resource import BaseResource, ResourceType
from .views import View
from enum import Enum

class ZoneBase(BaseResource):
    view: View = Field(..., description="The view associated with the zone.")

class EnumNumberZoneModel(ZoneBase):
    numberName: str = Field(description="The ENUM number name associated with the zone.")
    absoluteName: str = Field(default="", description="The absolute name of the zone.")

class ENUMZoneModel(ZoneBase):
    deploymentEnabled: bool = Field(..., description="Indicates whether the ENUM zone is enabled for deployment.")
    absoluteName: str = Field(default="", description="The absolute name of the zone.")

class ExternalHostsZoneModel(ZoneBase):
    pass

class InternalRootZoneModel(ZoneBase):
    deploymentEnabled: bool = Field(..., description="Indicates whether the internal root zone is enabled for deployment.")

class ResponsePolicyZoneType(str, Enum):
    LOCAL = "LOCAL"
    FEED = "FEED"
    EXTERNAL = "EXTERNAL"

class OverridePolicyType(str, Enum):
    ALLOWLIST = "ALLOWLIST"
    BLACKHOLE = "BLACKHOLE"
    BLOCKLIST = "BLOCKLIST"
    REDIRECT = "REDIRECT"

class ResponsePolicyZoneModel(ZoneBase):
    responsePolicyZoneType: ResponsePolicyZoneType = Field(..., description="The type of the response policy zone.")
    overridePolicyType: OverridePolicyType = Field(..., description="The type of the override policy.")
    overrideRefreshTime: str = Field(..., description="The override refresh time for the response policy zone.") 
    redirectTarget: str = Field(default="", description="The target FQDN to which all undesirable connection attemps are redirected.")
    feedCategories: list[str] = Field(default_factory=list, description="The list of feed categories associated with the response policy zone.")

class ZoneTemplate(BaseResource):
    pass

class DNSSECSigningPolicy(BaseResource):
    pass

class ZoneModel(ZoneBase):
    deploymentEnabled: bool = Field(..., description="Indicates whether the zone is enabled for deployment.")
    dynamicUpdateEnabled: bool = Field(..., description="Indicates whether dynamic updates are enabled for the zone.")
    template: ZoneTemplate = Field(..., description="The template associated with the zone.")
    signed: bool = Field(..., description="Indicates whether the zone is signed.")
    signingPolicy: DNSSECSigningPolicy = Field(..., description="The DNSSEC signing policy associated with the zone.")
    absoluteName: str = Field(default="", description="The absolute name of the zone.")

class GetZonesListResponse(BaseModel):
    zones: list[EnumNumberZoneModel | ENUMZoneModel | ExternalHostsZoneModel | InternalRootZoneModel | ResponsePolicyZoneModel | ZoneModel] = Field(..., description="The list of zone resources.", alias="data")