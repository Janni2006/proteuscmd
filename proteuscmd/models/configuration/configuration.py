from pydantic import BaseModel, Field

class Configuration(BaseModel):
    id: int = Field(..., description="The resource identifier.")
    name: str = Field(..., description="The name of the configuration.")
    description: str = Field(default="", description="The description of the configuration.")
    configurationGroup: str = Field(default="", description="The configuration group of the configuration.")

class GetConfigurationsResponse(BaseModel):
    count: int = Field(..., description="The number of configurations.")
    totalCount: int = Field(..., description="The total number of configurations.")
    configurations: list[Configuration] = Field(..., description="The list of configurations.", alias="data")

