from pydantic import BaseModel, Field, model_validator
from typing import Literal, Optional

from enum import Enum

from proteuscmd.models.common.resource import ResourceType

class RecordResourceType(str, Enum):
    # Resource Records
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

class ResourceRecord(BaseModel):
    id: Optional[int] = Field(default=None, description="The resource identifier.")
    name: Optional[str] = Field(default=None, description="The name of the resource.")
    absoluteName: Optional[str] = Field(default=None, description="The absolute name of the resource record.")

    @model_validator(mode='after')
    def validate_identifier(self):
        if self.id == None and self.absoluteName == None:
            raise ValueError("Either id or absoluteName must be provided.")
        return self
    
class ViewModel(BaseModel):
    id: Optional[int] = Field(default=None, description="The resource identifier.")
    name: Optional[str] = Field(default=None, description="The name of the view.")
    type: Optional[ResourceType] = Field(default=None, description="The type of the resource.") # TODO: The Resource Type should be split up in Types which are specific to each directory and are then merged at the end

class ResourceBaseModel(BaseModel):
    '''Base model for getting DNS resources.'''
    id: Optional[int] = Field(default=None, description="The resource identifier.")
    name: str = Field(..., description="The name of the resource.")
    ttl: Optional[int] = Field(default=None, description="The TTL of the resource.")
    comment: Optional[str] = Field(default="", description="The comment associated with the resource.")
    absoluteName: Optional[str] = Field(default="", description="The absolute name of the resource.")

class AliasRecordPostRequestBody(ResourceBaseModel):
    type: RecordResourceType = Field(default=RecordResourceType.AliasRecord, description="The type of the resource.")
    linkedRecord: ResourceRecord = Field(..., description="The resource record to which the alias record is linked.")

class ExternalHostRecordPostRequestBody(ResourceBaseModel):
    type: RecordResourceType = Field(default=RecordResourceType.ExternalHostRecord, description="The type of the resource.")
    view: Optional[ViewModel] = Field(default=None, description="The view to which the external host record belongs.")

class GenericRecordPostRequestBody(ResourceBaseModel):
    type: RecordResourceType = Field(default=RecordResourceType.GenericRecord, description="The type of the resource.")
    recordType: Literal["A", "A6", "AAAA", "AFSDB", "APL", "CAA", "CERT", "DHCID",
                         "DNAME", "DS", "IPSECKEY", "ISDN", "KEY", "KX", "LOC", "MB", 
                         "MG", "MINFO", "MR", "NS", "NSAP", "PTR", "PX", "RP", "RT", 
                         "SINK", "SPF", "SSHFP", "TLSA", "TXT", "WKS", "X25"] = Field(..., description="The record type of the generic record.")
    rdata: str = Field(..., description="The rdata of the generic record.")

class HINFORecordPostRequestBody(ResourceBaseModel):
    type: RecordResourceType = Field(default=RecordResourceType.HINFORecord, description="The type of the resource.")
    cpu: Optional[str] = Field(default=None, description="The CPU field of the HINFO record.")
    os: Optional[str] = Field(default=None, description="The OS field of the HINFO record.")

# class HostRecordPostRequestBody(ResourceBaseModel):
#     #TODO: This one is not yet complete
#     # type: RecordResourceType = Field(default=RecordResourceType.HostRecord, description="The type of the resource.")
#     # recordType: Literal["UNKNOWN(-1)", "A(1)", "NS(2)", "MD(3)", "MF(4)", "CNAME(5)", 
#     #                     "SOA(6)", "MB(7)", "MG(8)", "MR(9)", "NULL(10)", "WKS(11)", "PTR(12)", 
#     #                     "HINFO(13)", "MINFO(14)", "MX(15)", "TXT(16)", "RP(17)", "AFSDB(18)", 
#     #                     "X25(19)", "ISDN(20)", "RT(21)", "NSAP(22)", "NSAP-PTR(23)", "SIG(24)", 
#     #                     "KEY(25)", "PX(26)", "GPOS(27)", "AAAA(28)", "LOC(29)", "NXT(30)", "EID(31)", 
#     #                     "NIMLOC(32)", "SRV(33)", "ATMA(34)", "NAPTR(35)", "KX(36)", "CERT(37)", "A6(38)", 
#     #                     "DNAME(39)", "SINK(40)", "OPT(41)", "APL(42)", "DS(43)", "SSHFP(44)", "IPSECKEY(45)", 
#     #                     "RRSIG(46)", "NSEC(47)", "DNSKEY(48)", "DHCID(49)", "NSEC3(50)", "NSEC3PARAM(51)",
#     #                     "HIP(55)", "SVCB(64)", "HTTPS(65)", "SPF(99)", "ADDRS(248)", "TKEY(249)", "TSIG(250)", 
#     #                     "IXFR(251)", "AXFR(252)", "MAILB(253)", "MAILA(254)", "ANY(255)", "URI(256)", 
#     #                     "DLV(32769)", "WINS(65281)", "WINSR(65282)", "RESERVED_65534(65534)", "TLSA(52)", "CAA(257)"] = Field(..., description="The record type of the host record.")
#     reverseRecord: Optional[bool] = Field(default=None, description="Indicates whether the host record is a reverse record.")

class HTTPSRecordPostRequestBody(ResourceBaseModel):
    type: RecordResourceType = Field(default=RecordResourceType.HTTPSRecord, description="The type of the resource.")
    linkedRecord: ResourceRecord = Field(..., description="The resource record to which the HTTPS record is linked.")
    priority: int = Field(..., description="The priority of the HTTPS record.")
    serviceParameters: Optional[SVCBServiceParameters] = Field(default=None, description="The service parameters of the HTTPS record.")

class MXRecordPostRequestBody(ResourceBaseModel):
    type: RecordResourceType = Field(default=RecordResourceType.MXRecord, description="The type of the resource.")
    linkedRecord: ResourceRecord = Field(..., description="The resource record to which the MX record is linked.")
    priority: Optional[int] = Field(..., description="The priority of the MX record.")

class NAPTRecordPostRequestBody(ResourceBaseModel):
    type: RecordResourceType = Field(default=RecordResourceType.NAPTRRecord, description="The type of the resource.")
    order: Optional[int] = Field(default=None, description="The order of the NPAT record.")
    preference: Optional[int] = Field(default=None, description="The preference of the NPAT record.")
    service: Optional[str] = Field(default=None, description="The service field of the NPAT record.")
    regularExpression: Optional[str] = Field(default=None, description="The regular expression field of the NPAT record.")
    replacement: Optional[str] = Field(default=None, description="The replacement field of the NPAT record.")
    flags: Optional[str] = Field(default=None, description="The flags field of the NPAT record.")

class SRVRecordPostRequestBody(ResourceBaseModel):
    type: RecordResourceType = Field(default=RecordResourceType.SRVRecord, description="The type of the resource.")
    linkedRecord: ResourceRecord = Field(..., description="The resource record to which the SRV record is linked.")
    priority: Optional[int] = Field(default=None, description="The priority of the SRV record.")
    weight: Optional[int] = Field(default=None, description="The weight of the SRV record.")
    port: Optional[int] = Field(default=None, description="The port of the SRV record.")

class SVCBServiceParameters(BaseModel):
    description: Optional[str] = Field(default=None, description="The description of the SVCB service parameter.")
    encryptedClientHello: Optional[list[str]] = Field(default=None, description="The encrypted client hello of the SVCB service parameter.")
    defaultAlpnIdentifierEnabled: Optional[bool] = Field(default=None, description="Indicates whether the default ALPN identifier is enabled for the SVCB service parameter.")
    port: Optional[int] = Field(default=None, description="The port of the SVCB service parameter.")
    alpnIdentifiers: Optional[list[str]] = Field(default=None, description="The ALPN identifiers of the SVCB service parameter.")
    ipv4AddressHints: Optional[list[str]] = Field(default=None, description="The IPv4 address hints of the SVCB service parameter.")
    ipv6AddressHints: Optional[list[str]] = Field(default=None, description="The IPv6 address hints of the SVCB service parameter.")
    mandatoryKeys: Optional[list[str]] = Field(default=None, description="The mandatory keys of the SVCB service parameter.")

class SVCBRecordPostRequestBody(ResourceBaseModel):
    type: RecordResourceType = Field(default=RecordResourceType.SVCBRecord, description="The type of the resource.")
    linkedRecord: ResourceRecord = Field(..., description="The resource record to which the SVCB record is linked.")
    priority: int = Field(..., description="The priority of the SVCB record.")
    serviceParameters: Optional[SVCBServiceParameters] = Field(default=None, description="The service parameters of the SVCB record.")

class TXTRecordPostRequestBody(ResourceBaseModel):
    type: RecordResourceType = Field(default=RecordResourceType.TXTRecord, description="The type of the resource.")
    text: Optional[str] = Field(default=None, description="The text of the TXT record.")

class URIRecordPostRequestBody(ResourceBaseModel):
    type: RecordResourceType = Field(default=RecordResourceType.URIRecord, description="The type of the resource.")
    priority: Optional[int] = Field(default=None, description="The priority of the URI record.")
    weight: Optional[int] = Field(default=None, description="The weight of the URI record.")
    target: str = Field(..., description="The target of the URI record.")