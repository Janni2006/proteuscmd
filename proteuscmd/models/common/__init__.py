from pydantic import BaseModel, Field
from enum import Enum

class ConfigurationReferenceType(str, Enum):
    CONFIGURATION = "Configuration"

class ConfigurationReference(BaseModel):
    id: int = Field(..., description="The resource identifier.")
    type: ConfigurationReferenceType = Field(..., description="The resource type.")
    name: str = Field(..., description="The name of the configuration.")