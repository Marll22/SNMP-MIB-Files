# WS-Discovery and ONVIF (UDP 3702)

[Back to overview](README.md)

## Discovery

- IPv4 multicast `239.255.255.250`; IPv6 `FF02::C`; UDP `3702`. Messages are SOAP 1.2 envelopes with WS-Addressing headers.
- `Hello`: multicast by a device when it joins the network or changes metadata.
- `Bye`: multicast when a device leaves.
- `Probe`: multicast by a client, optionally filtered by `Types` and `Scopes`. Devices answer with unicast `ProbeMatches`.
- `Resolve`: asks for a specific endpoint; answered by `ResolveMatches`.
- ONVIF uses the 2005 namespace `http://schemas.xmlsoap.org/ws/2005/04/discovery` and WS-Addressing `http://schemas.xmlsoap.org/ws/2004/08/addressing`. OASIS WS-Discovery 1.1 defines a newer namespace, `http://docs.oasis-open.org/ws-dd/ns/discovery/2009/01`. Support both if you also want to see Windows and other WS-Discovery devices.
- An ONVIF device set to non-discoverable mode neither listens for nor sends discovery messages.

## Example packets

A typed probe. Removing the `d:Types` element gives an untyped probe, which finds a broader set of devices.

```xml
<?xml version="1.0" encoding="UTF-8"?>
<e:Envelope xmlns:e="http://www.w3.org/2003/05/soap-envelope"
            xmlns:w="http://schemas.xmlsoap.org/ws/2004/08/addressing"
            xmlns:d="http://schemas.xmlsoap.org/ws/2005/04/discovery"
            xmlns:dn="http://www.onvif.org/ver10/network/wsdl">
  <e:Header>
    <w:Action>http://schemas.xmlsoap.org/ws/2005/04/discovery/Probe</w:Action>
    <w:MessageID>urn:uuid:<new-uuid></w:MessageID>
    <w:To>urn:schemas-xmlsoap-org:ws:2005:04:discovery</w:To>
  </e:Header>
  <e:Body>
    <d:Probe>
      <d:Types>dn:NetworkVideoTransmitter</d:Types>
    </d:Probe>
  </e:Body>
</e:Envelope>
```

Sample response from javaWsDiscovery:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<SOAP-ENV:Envelope xmlns:SOAP-ENV="http://www.w3.org/2003/05/soap-envelope"
                   xmlns:wsa="http://schemas.xmlsoap.org/ws/2004/08/addressing"
                   xmlns:d="http://schemas.xmlsoap.org/ws/2005/04/discovery"
                   xmlns:dn="http://www.onvif.org/ver10/network/wsdl">
    <SOAP-ENV:Header>
        <wsa:Action>http://schemas.xmlsoap.org/ws/2005/04/discovery/ProbeMatches</wsa:Action>
        <wsa:MessageID>uuid:32f05949-5256-1fa8-3972-2a9e66b4</wsa:MessageID>
        <wsa:RelatesTo>urn:uuid:acac63be-ba61-458a-98d3-83ca045304a8</wsa:RelatesTo>
        <wsa:To>http://schemas.xmlsoap.org/ws/2004/08/addressing/role/anonymous</wsa:To>
        <d:AppSequence InstanceId="1234" MessageNumber="28"></d:AppSequence>
    </SOAP-ENV:Header>
    <SOAP-ENV:Body>
        <d:ProbeMatches>
            <d:ProbeMatch>
                <wsa:EndpointReference>
                    <wsa:Address>urn:uuid:0004634c-ec65-65ec-4c63-040004634c63</wsa:Address>
                </wsa:EndpointReference>
                <d:Types>dn:NetworkVideoTransmitter tds:Device</d:Types>
                <d:Scopes>onvif://www.onvif.org/type/Network_Video_Transmitter onvif://www.onvif.org/Profile/Streaming
                    onvif://www.onvif.org/name/Bosch onvif://www.onvif.org/location/
                    onvif://www.onvif.org/hardware/FLEXIDOME_NDN-498-P
                </d:Scopes>
                <d:XAddrs>http://192.168.188.200:80/onvif/device_service
                    https://192.168.188.200:443/onvif/device_service
                </d:XAddrs>
                <d:MetadataVersion>1234</d:MetadataVersion>
            </d:ProbeMatch>
        </d:ProbeMatches>
    </SOAP-ENV:Body>
</SOAP-ENV:Envelope>
```

Follow up by sending a read-only `GetDeviceInformation` request to an `XAddrs` URL:

```xml
<?xml version="1.0" encoding="utf-8"?>
<s:Envelope xmlns:s="http://www.w3.org/2003/05/soap-envelope">
  <s:Body>
    <GetDeviceInformation xmlns="http://www.onvif.org/ver10/device/wsdl"/>
  </s:Body>
</s:Envelope>
```

The response fields are `Manufacturer`, `Model`, `FirmwareVersion`, `SerialNumber` and `HardwareId`. A camera may require configured credentials for this request.

## Fingerprints

| Manufacturer | Product family | Type | Identifier | Notes | Source |
| --- | --- | --- | --- | --- | --- |
| Generic | ONVIF | wsd_type | `tds:Device` | Required in ONVIF Hello Types under the current core specification. Namespace http://www.onvif.org/ver10/device/wsdl. | [source](<https://www.onvif.org/specs/2412/ONVIF-Core-Spec-v2412.pdf>) |
| Generic | ONVIF | wsd_type | `dn:NetworkVideoTransmitter` | Camera/transmitter type. Namespace http://www.onvif.org/ver10/network/wsdl. | [source](<https://www.onvif.org/wp-content/uploads/2018/07/ONVIF_Feature_Discovery_Specification_18.06.pdf>) |
| Generic | ONVIF | onvif_scope | `onvif://www.onvif.org/Profile/<value>` | Supported ONVIF profile | [source](<https://www.onvif.org/specs/2412/ONVIF-Core-Spec-v2412.pdf>) |
| Generic | ONVIF | onvif_scope | `onvif://www.onvif.org/location/<value>` | Device location | [source](<https://www.onvif.org/specs/2412/ONVIF-Core-Spec-v2412.pdf>) |
| Generic | ONVIF | onvif_scope | `onvif://www.onvif.org/hardware/<value>` | Hardware/model; at least one required | [source](<https://www.onvif.org/specs/2412/ONVIF-Core-Spec-v2412.pdf>) |
| Generic | ONVIF | onvif_scope | `onvif://www.onvif.org/name/<value>` | Searchable device name; at least one required; may be user-configurable | [source](<https://www.onvif.org/specs/2412/ONVIF-Core-Spec-v2412.pdf>) |
| Generic | ONVIF | onvif_scope | `onvif://www.onvif.org/MacAddress/<value>` | MAC address of the network interface | [source](<https://www.onvif.org/specs/2412/ONVIF-Core-Spec-v2412.pdf>) |
| Generic | ONVIF | onvif_scope | `onvif://www.onvif.org/SerialNumber/<value>` | Unique serial number | [source](<https://www.onvif.org/specs/2412/ONVIF-Core-Spec-v2412.pdf>) |
| Generic | ONVIF | onvif_scope | `onvif://www.onvif.org/type/<value>` | Device function | [source](<https://docs.rs/crate/cctv-discovery/0.1.0/source/src/wsd.rs>) |
| Axis | AXIS cameras | onvif_scope | `onvif://www.onvif.org/name/AXIS <model>` | URL-decoded form; wire value uses AXIS%20. Example: AXIS%20P3818-PVE. | [source](<https://github.com/0x524a/onvif-go/blob/d63ebfd492b6311c2dc220937e8818b1d1f99f07/testing/reports/discovery_raw_20260113.log>) |
| Bosch | AUTODOME / FLEXIDOME | onvif_scope | `onvif://www.onvif.org/name/Bosch` | Captured camera discovery log. | [source](<https://github.com/0x524a/onvif-go/blob/d63ebfd492b6311c2dc220937e8818b1d1f99f07/testing/reports/discovery_raw_20260113.log>) |
| Bosch | AUTODOME | onvif_scope | `onvif://www.onvif.org/hardware/AUTODOME_*` | Example: AUTODOME_IP_starlight_5000i. | [source](<https://github.com/0x524a/onvif-go/blob/d63ebfd492b6311c2dc220937e8818b1d1f99f07/testing/reports/discovery_raw_20260113.log>) |
| Bosch | FLEXIDOME | onvif_scope | `onvif://www.onvif.org/hardware/FLEXIDOME_*` | Examples include FLEXIDOME_IP_starlight_8000i. | [source](<https://github.com/0x524a/onvif-go/blob/d63ebfd492b6311c2dc220937e8818b1d1f99f07/testing/reports/discovery_raw_20260113.log>) |
| Reolink | TrackMix | onvif_scope | `onvif://www.onvif.org/hardware/ReolinkTrackMixWiFi` | Captured camera discovery log. | [source](<https://github.com/0x524a/onvif-go/blob/d63ebfd492b6311c2dc220937e8818b1d1f99f07/testing/reports/discovery_raw_20260113.log>) |
| Avigilon | Avigilon cameras | onvif_scope | `onvif://www.onvif.org/avigilon/` | Vendor-specific scope prefix for firmware, MAC and change identifiers. | [source](<https://github.com/vicmartos/onvif-discovery/blob/be368a4efd3ac047d79b12efdbda660b548b2ee8/OnvifDiscovery.Tests/Resources/ScopesTestData.json>) |
| FLIR | FLIR cameras | onvif_scope | `onvif://www.onvif.org/acc/mfr/FLIR%20Systems` | Vendor-specific manufacturer scope in test data. | [source](<https://github.com/vicmartos/onvif-discovery/blob/be368a4efd3ac047d79b12efdbda660b548b2ee8/OnvifDiscovery.Tests/Resources/ScopesTestData.json>) |
| FLIR | FLIR cameras | onvif_scope | `onvif://www.onvif.org/name/FLIR <model>` | Example: FLIR%20CM-6204-11-I%20K816600858. | [source](<https://github.com/vicmartos/onvif-discovery/blob/be368a4efd3ac047d79b12efdbda660b548b2ee8/OnvifDiscovery.Tests/Resources/ScopesTestData.json>) |
| GeoVision | GeoVision cameras | onvif_scope | `onvif://www.onvif.org/name/Geovision` | ONVIF discovery test data. | [source](<https://github.com/vicmartos/onvif-discovery/blob/be368a4efd3ac047d79b12efdbda660b548b2ee8/OnvifDiscovery.Tests/Resources/ScopesTestData.json>) |
| Panasonic | Panasonic cameras | onvif_scope | `onvif://www.onvif.org/name/Panasonic` | ONVIF discovery test data. | [source](<https://github.com/vicmartos/onvif-discovery/blob/be368a4efd3ac047d79b12efdbda660b548b2ee8/OnvifDiscovery.Tests/Resources/ScopesTestData.json>) |
| Panasonic | WV cameras | onvif_scope | `onvif://www.onvif.org/hardware/WV-V1330LK` | ONVIF discovery test data. | [source](<https://github.com/vicmartos/onvif-discovery/blob/be368a4efd3ac047d79b12efdbda660b548b2ee8/OnvifDiscovery.Tests/Resources/ScopesTestData.json>) |
| Hikvision | DS-2CD cameras | onvif_scope | `onvif://www.onvif.org/hardware/DS-2CD2143G0` | Example hardware identifier in cctv-discovery test data; DS-2CD prefix is a model pattern. | [source](<https://docs.rs/crate/cctv-discovery/0.1.0/source/src/wsd.rs>) |
| Generic | ONVIF | http_path | `/onvif/device_service` | Common ONVIF device service path; use the XAddrs returned by the device. | [source](<https://github.com/thhart/javaWsDiscovery/blob/8a865d76e838fff997ce298f3baa9a4d7240f3db/src/org/me/javawsdiscovery/sampleResponseOnvif.xml>) |
| Generic | WSD printers | wsd_type | `wprt:PrintDeviceType` | Windows WSD printer. | [source](<https://github.com/nmap/nmap/blob/8a229adbab13afbcbc0ccdc3d67091392ae92031/scripts/broadcast-wsdd-discover.nse>) |
| Microsoft | Windows computers | wsd_type | `pub:Computer` | Windows WSD computer; often exposes a TCP 5357 URL. | [source](<https://github.com/nmap/nmap/blob/8a229adbab13afbcbc0ccdc3d67091392ae92031/scripts/broadcast-wsdd-discover.nse>) |
| QSC | Q-SYS cameras | port | `UDP 3702` | Q-SYS cameras use WS-Discovery at 239.255.255.250. | [source](<https://help.qsys.com/q-sys_8.1/Content/Networking/Protocols.htm>) |

## Matching guidance

- Match XML by namespace and local element name, because namespace prefixes vary between vendors.
- Use the `EndpointReference/Address` UUID as the device identifier. `XAddrs` is a whitespace-separated list and may include HTTP, HTTPS, IPv6 and link-local addresses; choose one reachable from the MID Server.
- Split `Scopes` on whitespace and URL-decode each scope afterward. Match scope categories case-insensitively: captured cameras advertise both `Network_Video_Transmitter` and `network_video_transmitter`.
- Probe for both `tds:Device` and `dn:NetworkVideoTransmitter`, or send an untyped probe followed by client-side filtering. Newer ONVIF devices must include `tds:Device`, while older cameras may emphasize `dn:NetworkVideoTransmitter`.
- `name` can be changed by an installer. Confirm vendor and serial with `GetDeviceInformation` when credentials are available.
- WS-Discovery also finds printers, Windows computers and other appliances. Do not classify every response on UDP 3702 as a camera.

## Commands

```bash
nmap --script broadcast-wsdd-discover
tcpdump -n -s0 -A 'udp port 3702'
```

## Tools and specifications

- [ONVIF Core Specification 24.12](<https://www.onvif.org/specs/2412/ONVIF-Core-Spec-v2412.pdf>) — Section 7 covers discovery and scope categories. Local copy in REFERENCE/specs/onvif/.
- [ONVIF Feature Discovery Specification 18.06](<https://www.onvif.org/wp-content/uploads/2018/07/ONVIF_Feature_Discovery_Specification_18.06.pdf>)
- [WS-Discovery, April 2005](<https://specs.xmlsoap.org/ws/2005/04/discovery/ws-discovery.pdf>)
- [OASIS WS-Discovery 1.1](<https://docs.oasis-open.org/ws-dd/discovery/1.1/os/wsdd-discovery-1.1-spec-os.html>)
- [cctv-discovery WS-Discovery implementation](<https://docs.rs/crate/cctv-discovery/0.1.0/source/src/wsd.rs>)
- [nmap/nmap](<https://github.com/nmap/nmap/tree/8a229adbab13afbcbc0ccdc3d67091392ae92031>) — broadcast-wsdd-discover.nse.
- [thhart/javaWsDiscovery](<https://github.com/thhart/javaWsDiscovery/tree/8a865d76e838fff997ce298f3baa9a4d7240f3db>) — WS-Discovery library with an ONVIF sample response.
- [0x524a/onvif-go](<https://github.com/0x524a/onvif-go/tree/d63ebfd492b6311c2dc220937e8818b1d1f99f07>) — ONVIF library; includes a log captured from real cameras.
- [vicmartos/onvif-discovery](<https://github.com/vicmartos/onvif-discovery/tree/be368a4efd3ac047d79b12efdbda660b548b2ee8>) — .NET ONVIF discovery library with scope test data.
- [FalkTannhaeuser/python-onvif-zeep](<https://github.com/FalkTannhaeuser/python-onvif-zeep/tree/d3a2d68b6c3a1c49891da54e5a430f1f6fc83581>) — Python ONVIF client.
- [alb423/wsdiscovery](<https://github.com/alb423/wsdiscovery/tree/69e7e535c7d49b5c8cd269fc6e66f002794dfec2>) — Small C WS-Discovery implementation for ONVIF.
