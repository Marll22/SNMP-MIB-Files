# Other AV vendors

[Back to overview](../README.md)

Additional discovery methods encountered during this research. Vendor-specific mDNS and SSDP identifiers for many more manufacturers are included in [MDNS-DNS-SD.md](../MDNS-DNS-SD.md), [SSDP-UPNP.md](../SSDP-UPNP.md) and the [fingerprint CSV](../DISCOVERY-FINGERPRINTS.csv).

## AMX

AMX-compatible devices multicast a beacon to `239.255.250.250`, UDP `9131`. The beacon starts with `AMXB`, contains angle-bracketed fields and ends with a carriage return. The following is a schematic assembled from the ABeacon implementation:

```text
AMXB<-UUID=<hostname>@<MAC>><-SDKClass=<class>><-Make=<manufacturer>><-Model=<model>><-Revision=<revision>><Config-Name=<name>><Config-URL=<url>><CR>
```

Some third-party AV devices also emit AMX beacons. Classify by `Make` and `Model` rather than treating every beacon as AMX hardware. Existing SNMP notes: [AMX-Harman-SVSI.md](../../AV-DISCOVERY/AMX-Harman-SVSI.md).

## Shure

Shure devices use multicast SLP on `239.255.254.253`, UDP `8427`. Shure reported that MXA devices running firmware 6.4 and later no longer use mDNS for Web Device Discovery; Shure Designer and Shure Update Utility use SLP. Dante-enabled Shure devices still use Dante's mDNS services. TCP `2202` carries third-party ASCII control commands.

Sources: [Shure IP ports and protocols](<https://content-files.shure.com/FileRepository/common-ip-ports-v2.pdf>), [Shure: Web Device Discovery and mDNS no longer in use](<https://service.shure.com/s/article/Web-Device-Discovery-and-mDNS>). Existing SNMP notes: [Shure.md](../../AV-DISCOVERY/Shure.md).

## Sennheiser

Sennheiser SSC-over-UDP servers publish `_ssc._udp`; servers that also support TCP publish `_ssc._tcp`. The instance name matches the device name. Sennheiser Control Cockpit uses mDNS for discovery.

Sources: [Sennheiser Sound Control Protocol manual (manual archive)](<https://www.manualshelf.com/manual/sennheiser/em-9046-su/sound-control-protocol-english/page-34.html>), [Sennheiser control software ports](<https://docs.cloud.sennheiser.com/en-us/tc-bar/network-guide/control-software-ports.html>). Existing SNMP notes: [Sennheiser.md](../../AV-DISCOVERY/Sennheiser.md).

## Biamp

Biamp Tesira software discovers servers using UDP broadcast. Tesira devices can also resolve hostnames through mDNS at `<hostname>.local`. No specific Biamp broadcast packet format was collected.

Sources: [Biamp Tesira device discovery methods](<https://support.biamp.com/Tesira/Control/Tesira_device_discovery_methods>), [Biamp System Connect Considerations](<https://tesira-help.biamp.com/System_Design/System_Connect_Considerations.htm>). Existing SNMP notes: [Biamp.md](../../AV-DISCOVERY/Biamp.md).

## Onkyo and Pioneer

Onkyo and Pioneer receivers answer SSDP as `MediaRenderer`. They also answer an eISCP discovery broadcast on UDP `60128`. The eISCP payload is `!xECNQSTN` for Onkyo and `!pECNQSTN` for Pioneer. A response payload has the form `!<category>ECN<model>/<port>/<area>/<identifier>`, for example `!1ECNTX-NR609/60128/DX/<identifier>`; the identifier is up to 12 characters and is used by the library to deduplicate devices.

Source: [onkyo-eiscp](<https://github.com/miracle2k/onkyo-eiscp/blob/f570239f5a0a2eadbadb8b0f01f7cdbfc3a96d04/eiscp/core.py>).

## Projectors and displays: PJLink

PJLink Class 2 sends the UDP broadcast `%2SRCH` followed by CR to port `4352`. A projector or display replies with `%2ACKN=<MAC address>` followed by CR, after a random delay of 0–10 seconds. The specification's search procedure waits 30 seconds. PJLink control uses TCP `4352`.

Source: [PJLink specification 2.10](<https://pjlink.jbmia.or.jp/data_cl2/PJLink_5-1.pdf>).

## Broadcast IP: AMWA NMOS

NMOS IS-04 uses DNS-SD over multicast or unicast DNS: `_nmos-node._tcp`, `_nmos-register._tcp`, `_nmos-query._tcp` and the legacy `_nmos-registration._tcp`. SMPTE 2110 and other broadcast systems use these services. NDI video devices advertise `_ndi._tcp`.

Source: [AMWA IS-04 discovery](<https://github.com/AMWA-TV/nmos-discovery-registration/blob/6e87d2d3996c63f1148ab9e06c059182cd8207b8/docs/Discovery.md>).

## IP cameras: Axis and ONVIF vendors

Axis cameras advertise `_axis-video._tcp`; IANA also lists `_axis-nvr._tcp`, `_vapix-http._tcp` and `_vapix-https._tcp`. Other camera manufacturers are best identified through ONVIF scopes followed by `GetDeviceInformation`. See [WS-Discovery and ONVIF](../WS-DISCOVERY-ONVIF.md) and [Axis SNMP notes](../../AV-DISCOVERY/Axis.md).

## Fingerprints

| Protocol | Manufacturer | Type | Identifier | Notes | Source |
| --- | --- | --- | --- | --- | --- |
| mDNS | Sonance | service_type | `_pasconnect._tcp` | Sonance DSP/PowerZone Connect Open API. Recorded previously in this repository. | [source](<https://github.com/Marll22/SNMP-MIB-Files/blob/main/AV-DISCOVERY/NetApp-Karrera-camera-lighting-audio-followups.md>) |
| mDNS | Audix | service_type | `_audix-ndcp._udp` | Audix Novacore NDC API. Recorded previously in this repository. | [source](<https://github.com/Marll22/SNMP-MIB-Files/blob/main/AV-DISCOVERY/SAF-SmartZone-Hikvision-venue-followups.md>) |
| mDNS | Sennheiser | service_type | `_ssc._udp` | Required DNS-SD publication for SSC-over-UDP servers. | [source](<https://www.manualshelf.com/manual/sennheiser/em-9046-su/sound-control-protocol-english/page-34.html>) |
| AMX Beacon | AMX | beacon | `239.255.250.250:9131 ; AMXB` | AMX-compatible beacon. Also emitted by some third-party AV equipment; inspect Make and Model. | [source](<https://github.com/bengtmartensson/ABeacon/blob/1d0f8038965e43365129477f6be470d39acb1057/README.md>) |
| AMX Beacon | AMX | beacon | `AMXB <-UUID=...><-SDKClass=...><-Make=...><-Model=...><-Revision=...><-Config-Name=...><-Config-URL=...>` | Beacon field structure. | [source](<https://github.com/bengtmartensson/ABeacon/blob/1d0f8038965e43365129477f6be470d39acb1057/src/Beacon.cpp>) |
| PJLink | Generic | request_signature | `UDP 4352 ; %2SRCH<CR>` | Broadcast search. | [source](<https://pjlink.jbmia.or.jp/data_cl2/PJLink_5-1.pdf>) |
| PJLink | Generic | response_pattern | `UDP 4352 ; %2ACKN=<MAC address><CR>` | Search response; delays up to 10 seconds are allowed. | [source](<https://pjlink.jbmia.or.jp/data_cl2/PJLink_5-1.pdf>) |
| Shure SLP | Shure | multicast | `239.255.254.253:8427` | Shure multicast SLP discovery. | [source](<https://content-files.shure.com/FileRepository/common-ip-ports-v2.pdf>) |
| Shure SLP | Shure | port | `TCP 2202` | Third-party ASCII control. | [source](<https://content-files.shure.com/FileRepository/common-ip-ports-v2.pdf>) |
| Biamp | Biamp | discovery_method | `UDP broadcast` | Tesira software auto-discovery uses UDP broadcast; mDNS resolves .local hostnames. | [source](<https://support.biamp.com/Tesira/Control/Tesira_device_discovery_methods>) |
| Onkyo eISCP | Onkyo | port | `TCP/UDP 60128` | eISCP control and discovery. Discovery output includes model, IP, port and MAC. | [source](<https://github.com/miracle2k/onkyo-eiscp/blob/f570239f5a0a2eadbadb8b0f01f7cdbfc3a96d04/README.rst>) |
| mDNS | Sennheiser | service_type | `_ssc._tcp` | Additional service published by SSC servers that support TCP. | [source](<https://www.manualshelf.com/manual/sennheiser/em-9046-su/sound-control-protocol-english/page-34.html>) |
| Onkyo eISCP | Onkyo | request_signature | `UDP 60128 ; eISCP !xECNQSTN` | Broadcast discovery query wrapped in an eISCP packet. | [source](<https://github.com/miracle2k/onkyo-eiscp/blob/f570239f5a0a2eadbadb8b0f01f7cdbfc3a96d04/eiscp/core.py>) |
| Onkyo eISCP | Pioneer | request_signature | `UDP 60128 ; eISCP !pECNQSTN` | Broadcast discovery query wrapped in an eISCP packet. | [source](<https://github.com/miracle2k/onkyo-eiscp/blob/f570239f5a0a2eadbadb8b0f01f7cdbfc3a96d04/eiscp/core.py>) |
| Onkyo eISCP | Generic | response_pattern | `!<category>ECN<model>/<port>/<area>/<identifier>` | Example: !1ECNTX-NR609/60128/DX. Identifier is typically the MAC address. | [source](<https://github.com/miracle2k/onkyo-eiscp/blob/f570239f5a0a2eadbadb8b0f01f7cdbfc3a96d04/eiscp/core.py>) |

## Tools

- [bengtmartensson/ABeacon](<https://github.com/bengtmartensson/ABeacon/tree/1d0f8038965e43365129477f6be470d39acb1057>) — AMX-compatible beacon implementation.
- [miracle2k/onkyo-eiscp](<https://github.com/miracle2k/onkyo-eiscp/tree/f570239f5a0a2eadbadb8b0f01f7cdbfc3a96d04>) — Onkyo and Pioneer eISCP discovery and control.
- [nmap/nmap](<https://github.com/nmap/nmap/tree/8a229adbab13afbcbc0ccdc3d67091392ae92031>) — broadcast-listener.nse collects selected broadcast and multicast announcements; broadcast-bjnp-discover.nse finds Canon printers.
- [wireshark/wireshark](<https://github.com/wireshark/wireshark/tree/4819c69dff9f19833895046b439ac7758f1fcb61>) — Also includes dissectors for Art-Net (packet-artnet.c), ACN (packet-acn.c) and Roon discovery (packet-roon_discovery.c).
