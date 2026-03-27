from pydantic import BaseModel, Field
from typing_inspection.introspection import UNKNOWN
from ..common.resource import BaseResource, ResourceType
from typing import Literal

class ResourceRecord(BaseResource):
    absoluteName: str = Field(default="", description="The absolute name of the resource record.")

class ResourceBaseModel(BaseResource):
    '''Base model for getting DNS resources.'''
    ttl: int = Field(..., description="The TTL of the resource.")
    comment: str = Field(default="", description="The comment associated with the resource.")
    dynamic: bool = Field(..., description="Indicates whether the resource is dynamic.")
    absoluteName: str = Field(default="", description="The absolute name of the resource.")

class AliasRecordModel(ResourceBaseModel):
    linkedRecord: ResourceRecord = Field(..., description="The resource record to which the alias record is linked.")
    recordType: Literal["CNAME"] = Field(..., description="The record type of the alias record.")

class ExternalHostRecordModel(ResourceBaseModel):
    pass

class GenericRecordModel(ResourceBaseModel):
    recordType: Literal["A", "A6", "AAAA", "AFSDB", "APL", "CAA", "CERT", "DHCID",
                         "DNAME", "DS", "IPSECKEY", "ISDN", "KEY", "KX", "LOC", "MB", 
                         "MG", "MINFO", "MR", "NS", "NSAP", "PTR", "PX", "RP", "RT", 
                         "SINK", "SPF", "SSHFP", "TLSA", "TXT", "WKS", "X25"] = Field(..., description="The record type of the generic record.")
    rdata: str = Field(..., description="The rdata of the generic record.")

class HINFORecordModel(ResourceBaseModel):
    recordType: Literal["HINFO"] = Field(..., description="The record type of the HINFO record.")
    cpu: str = Field(..., description="The CPU field of the HINFO record.")
    os: str = Field(..., description="The OS field of the HINFO record.")

class HostRecordModel(ResourceBaseModel):
    recordType: Literal["UNKNOWN(-1)", "A(1)", "NS(2)", "MD(3)", "MF(4)", "CNAME(5)", 
                        "SOA(6)", "MB(7)", "MG(8)", "MR(9)", "NULL(10)", "WKS(11)", "PTR(12)", 
                        "HINFO(13)", "MINFO(14)", "MX(15)", "TXT(16)", "RP(17)", "AFSDB(18)", 
                        "X25(19)", "ISDN(20)", "RT(21)", "NSAP(22)", "NSAP-PTR(23)", "SIG(24)", 
                        "KEY(25)", "PX(26)", "GPOS(27)", "AAAA(28)", "LOC(29)", "NXT(30)", "EID(31)", 
                        "NIMLOC(32)", "SRV(33)", "ATMA(34)", "NAPTR(35)", "KX(36)", "CERT(37)", "A6(38)", 
                        "DNAME(39)", "SINK(40)", "OPT(41)", "APL(42)", "DS(43)", "SSHFP(44)", "IPSECKEY(45)", 
                        "RRSIG(46)", "NSEC(47)", "DNSKEY(48)", "DHCID(49)", "NSEC3(50)", "NSEC3PARAM(51)",
                        "HIP(55)", "SVCB(64)", "HTTPS(65)", "SPF(99)", "ADDRS(248)", "TKEY(249)", "TSIG(250)", 
                        "IXFR(251)", "AXFR(252)", "MAILB(253)", "MAILA(254)", "ANY(255)", "URI(256)", 
                        "DLV(32769)", "WINS(65281)", "WINSR(65282)", "RESERVED_65534(65534)", "TLSA(52)", "CAA(257)"] = Field(..., description="The record type of the host record.")
    reverseRecord: bool = Field(..., description="Indicates whether the host record is a reverse record.")

class HTTPSRecordModel(ResourceBaseModel):
    linkedRecord: ResourceRecord = Field(..., description="The resource record to which the HTTPS record is linked.")
    priority: int = Field(..., description="The priority of the HTTPS record.")
    serviceParameters: SVCBServiceParameters = Field(..., description="The service parameters of the HTTPS record.")
    recordType: Literal["HTTPS"] = Field(..., description="The record type of the HTTPS record.")

class MXRecordModel(ResourceBaseModel):
    linkedRecord: ResourceRecord = Field(..., description="The resource record to which the MX record is linked.")
    priority: int = Field(..., description="The priority of the MX record.")
    recordType: Literal["MX"] = Field(..., description="The record type of the MX record.")

class NAPTRecordModel(ResourceBaseModel):
    recordType: Literal["NPAT"] = Field(..., description="The record type of the NPAT record.")
    order: int = Field(..., description="The order of the NPAT record.")
    preference: int = Field(..., description="The preference of the NPAT record.")
    service: str = Field(..., description="The service field of the NPAT record.")
    regularExpression: str = Field(..., description="The regular expression field of the NPAT record.")
    replacement: str = Field(..., description="The replacement field of the NPAT record.")
    flags: str = Field(..., description="The flags field of the NPAT record.")

class SRVRecordModel(ResourceBaseModel):
    recordType: Literal["SRV"] = Field(..., description="The record type of the SRV record.")
    linkedRecord: ResourceRecord = Field(..., description="The resource record to which the SRV record is linked.")
    priority: int = Field(..., description="The priority of the SRV record.")
    weight: int = Field(..., description="The weight of the SRV record.")
    port: int = Field(..., description="The port of the SRV record.")

class SVCBServiceParameters(BaseModel):
    description: str = Field(..., description="The description of the SVCB service parameter.")
    encryptedClientHello: list[str] = Field(..., description="The encrypted client hello of the SVCB service parameter.")
    defaultAlpnIdentifierEnabled: bool = Field(..., description="Indicates whether the default ALPN identifier is enabled for the SVCB service parameter.")
    port: int = Field(..., description="The port of the SVCB service parameter.")
    alpnIdentifiers: list[str] = Field(..., description="The ALPN identifiers of the SVCB service parameter.")
    ipv4AddressHints: list[str] = Field(..., description="The IPv4 address hints of the SVCB service parameter.")
    ipv6AddressHints: list[str] = Field(..., description="The IPv6 address hints of the SVCB service parameter.")
    mandatoryKeys: list[str] = Field(..., description="The mandatory keys of the SVCB service parameter.")

class SVCBRecordModel(ResourceBaseModel):
    recordType: Literal["SVCB"] = Field(..., description="The record type of the SVCB record.")
    linkedRecord: ResourceRecord = Field(..., description="The resource record to which the SVCB record is linked.")
    priority: int = Field(..., description="The priority of the SVCB record.")
    serviceParameters: SVCBServiceParameters = Field(..., description="The service parameters of the SVCB record.")

class TXTRecordModel(ResourceBaseModel):
    recordType: Literal["TXT"] = Field(..., description="The record type of the TXT record.")
    text: str = Field(..., description="The text of the TXT record.")

class URIRecordModel(ResourceBaseModel):
    recordType: Literal["URI"] = Field(..., description="The record type of the URI record.")
    priority: int = Field(..., description="The priority of the URI record.")
    weight: int = Field(..., description="The weight of the URI record.")
    target: str = Field(..., description="The target of the URI record.")

class GetResourceResponse(BaseModel):
    resource: AliasRecordModel | ExternalHostRecordModel | GenericRecordModel | HINFORecordModel | HostRecordModel | MXRecordModel | NAPTRecordModel | SRVRecordModel | SVCBRecordModel | TXTRecordModel | URIRecordModel = Field(..., description="The resource record.", alias="data")