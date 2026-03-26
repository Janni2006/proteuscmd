from pydantic import BaseModel, Field
from enum import Enum

class SessionType(str, Enum):
    USER = "UserSession"

class SessionState(str, Enum):
    LOGGED_IN = "LOGGED_IN"
    LOGGED_OUT = "LOGGED_OUT"
    TIMED_OUT = "TIMED_OUT"
    EXPIRED = "EXPIRED"
    LOGIN_FAIL = "LOGIN_FAIL"
    TERMINATED = "TERMINATED"

class UserType(str, Enum):
    USER = "User"

class AuthenticatorType(str, Enum):
    AUTHENTICATOR = "Authenticator"

class SecurityPrivilege(str, Enum):
    NO_ACCESS = "NO_ACCESS"
    VIEW_MY_ACCESS_REIGHTS = "VIEW_MY_ACCESS_RIGHTS"
    VIEW_OTHERS_ACCESS_RIGHTS = "VIEW_OTHERS_ACCESS_RIGHTS"
    CHANGE_ACCESS_RIGHTS = "CHANGE_ACCESS_RIGHTS"
    ADD_ACCESS_RIGHTS = "ADD_ACCESS_RIGHTS"
    DELETE_ACCESS_RIGHTS = "DELETE_ACCESS_RIGHTS"
    ADMINISTRATOR = "ADMINISTRATOR"

class HistoryPrivilege(str, Enum):
    HIDE = "HIDE"
    VIEW_HISTORY_LIST = "VIEW_HISTORY_LIST"
    ADMINISTRATOR = "ADMINISTRATOR"

class AccessType(str, Enum):
    GUI = "GUI"
    API = "API"
    GUI_AND_API = "GUI_AND_API"

class Authenticator(BaseModel):
    id: int = Field(..., description="The authenticator resource identifier.")
    type: AuthenticatorType = Field(..., description="The authenticator resource type.")
    name: str = Field(..., description="The name of the authenticator.")

class User(BaseModel):
    id: int = Field(..., description="The user resource identifier.")
    type: UserType = Field(..., description="The user resource type.")
    name: str = Field(..., description="The name of the user.")
    authenticator: Authenticator = Field(..., description="The authenticator associated with the user.")
    email: str = Field(..., description="The email address of the user.")
    phoneNumber: str = Field(..., description="The phone number of the user.")
    securityPrivilege: SecurityPrivilege = Field(..., description="The security privilege of the user.")
    historyPrivilege: HistoryPrivilege = Field(..., description="The history privilege of the user.")
    accessType: AccessType = Field(..., description="The access type of the user.")

class UserSession(BaseModel):
    id: int = Field(..., description="The resource identifier.")
    type: SessionType = Field(..., description="The resource type.")
    apiToken: str = Field(..., description="The API token associated with the session.")
    apiTokenExpirationDateTime: str = Field(..., description="The timestamp of the API token expiration.")
    remoteAddress: str = Field(..., description="The remote address associated with the session.")
    readOnly: bool = Field(..., description="Indicates whether the initiated session is a read-only session. When database replication is configured between Address Manager servers, you can initiate a read-only session to call API methods with read-only support and retrieve information from the Secondary or Tertiary Address Manager server.")
    loginDateTime: str = Field(..., description="The timestamp of the session initialization.")
    logoutDateTime: str = Field(..., description="The timestamp of the session termination.")
    state: SessionState = Field(..., description="The session state.")
    response: str = Field(..., description="The response message of the session initialization or termination.")
    user: User = Field(..., description="The user associated with the session.")
    authenticator: Authenticator = Field(..., description="The authenticator associated with the session.")

class UserSessionRequestBody(BaseModel):
    username: str = Field(..., description="The username of the user.")
    password: str = Field(..., description="The password of the user.")