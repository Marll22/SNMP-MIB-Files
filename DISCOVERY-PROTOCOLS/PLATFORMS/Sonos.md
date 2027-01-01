# Sonos

[Back to overview](../README.md)

## SSDP/UPnP

Send an SSDP `M-SEARCH` to `239.255.255.250:1900` with `ST: urn:schemas-upnp-org:device:ZonePlayer:1`. Sonos replies from a player and provides `LOCATION: http://<ip>:1400/xml/device_description.xml`. The `SERVER` header contains `Sonos/<version>`, and `USN` starts with `uuid:RINCON_`. A complete response is shown in [SSDP and UPnP](../SSDP-UPNP.md).

SoCo verifies that the response contains the text `Sonos`. It can then query ZoneGroupTopology on one player to learn about the other players in the household.

Excerpt from a SoCo test fixture (selected fields):

```xml
<device>
  <deviceType>urn:schemas-upnp-org:device:ZonePlayer:1</deviceType>
  <manufacturer>Sonos, Inc.</manufacturer>
  <modelNumber>S3</modelNumber>
  <modelName>Sonos Play:3</modelName>
  <softwareVersion>49.2-64250</softwareVersion>
  <hardwareVersion>1.8.1.2-2</hardwareVersion>
  <UDN>uuid:RINCON_000E5884455C01400</UDN>
  <roomName>Room</roomName>
  <displayName>Play:5</displayName>
</device>
```

The same fixture uses `serialNum` for the serial number. It is a test fixture and its model fields are inconsistent with one another; on real devices prefer `displayName` together with `modelNumber`, and keep the original values. Compare the fields on your own devices before choosing a primary model field.

## mDNS

```bash
avahi-browse -rt _sonos._tcp
```

- S2 players advertise `RINCON_<UUID>01400@<Room>`, with TXT fields `uuid`, `hhid`, `mhhid`, `bootseq`, `location`, `sslport` and `wss`.
- S1 players advertise `Sonos-<MAC>`, with `info`, `vers` and `protovers`. Read the household information from the device description.
- The community report says bridges do not advertise `_sonos._tcp`, so use SSDP as well.

These observations come from [FrankenSonos protocol notes](<https://raw.githubusercontent.com/Dicklesworthstone/frankensonos/main/docs/PROTOCOL.md>).

## Other discovery signals

Sonos added SDDP support in Sonos OS 10.3 for Control4 integration. The SDDP type recorded by the sammck library is `sonos:Zoneplayer`.

## Fingerprints

| Protocol | Product family | Type | Identifier | Notes | Source |
| --- | --- | --- | --- | --- | --- |
| mDNS | Sonos | service_type | `_sonos._tcp` | Home Assistant integration "sonos" matches this service type. | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/sonos/manifest.json>) |
| SSDP | Sonos | ssdp_match | `st=urn:schemas-upnp-org:device:ZonePlayer:1` | Home Assistant integration "sonos"; all listed conditions must match. | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/sonos/manifest.json>) |
| SSDP | ZonePlayers | ssdp_st | `urn:schemas-upnp-org:device:ZonePlayer:1` | Targeted Sonos search. SoCo additionally checks that the response contains "Sonos". | [source](<https://github.com/SoCo/SoCo/blob/3a126d17ae57e1f92b918086dfeadb937c5fd5b3/soco/discovery.py>) |
| SSDP | ZonePlayers | ssdp_header | `SERVER: Linux UPnP/1.0 Sonos/<version> (<model>)` | Example: Linux UPnP/1.0 Sonos/26.1-76230 (ZPS3). | [source](<https://github.com/SoCo/SoCo/blob/3a126d17ae57e1f92b918086dfeadb937c5fd5b3/soco/discovery.py>) |
| SSDP | ZonePlayers | usn | `uuid:RINCON_<MAC>01400` | Player identifier; MAC address without separators. | [source](<https://raw.githubusercontent.com/Dicklesworthstone/frankensonos/main/docs/PROTOCOL.md>) |
| SSDP | ZonePlayers | ssdp_header | `X-RINCON-HOUSEHOLD` | Sonos household identifier. | [source](<https://github.com/SoCo/SoCo/blob/3a126d17ae57e1f92b918086dfeadb937c5fd5b3/soco/discovery.py>) |
| SSDP | ZonePlayers | ssdp_header | `X-RINCON-BOOTSEQ` | Boot sequence. | [source](<https://github.com/SoCo/SoCo/blob/3a126d17ae57e1f92b918086dfeadb937c5fd5b3/soco/discovery.py>) |
| SSDP | ZonePlayers | http_path | `http://<device>:1400/xml/device_description.xml` | Standard Sonos UPnP device description. | [source](<https://github.com/SoCo/SoCo/blob/3a126d17ae57e1f92b918086dfeadb937c5fd5b3/soco/discovery.py>) |
| SSDP | ZonePlayers | upnp_manufacturer | `Sonos, Inc.` | manufacturer element in the device description. | [source](<https://github.com/SoCo/SoCo/blob/3a126d17ae57e1f92b918086dfeadb937c5fd5b3/tests/test_core.py>) |
| SSDP | ZonePlayers | upnp_field | `serialNum` | Sonos description uses serialNum; standard UPnP serialNumber may be absent. | [source](<https://github.com/SoCo/SoCo/blob/3a126d17ae57e1f92b918086dfeadb937c5fd5b3/tests/test_core.py>) |
| SSDP | ZonePlayers | upnp_service | `urn:schemas-sonos-com:service:Queue:1` | Sonos-specific UPnP service. | [source](<https://raw.githubusercontent.com/Dicklesworthstone/frankensonos/main/docs/PROTOCOL.md>) |
| mDNS | Sonos S2 | txt_key | `_sonos._tcp ; TXT uuid` | Player UUID | [source](<https://raw.githubusercontent.com/Dicklesworthstone/frankensonos/main/docs/PROTOCOL.md>) |
| mDNS | Sonos S2 | txt_key | `_sonos._tcp ; TXT hhid` | Household ID | [source](<https://raw.githubusercontent.com/Dicklesworthstone/frankensonos/main/docs/PROTOCOL.md>) |
| mDNS | Sonos S2 | txt_key | `_sonos._tcp ; TXT mhhid` | Household ID with session suffix | [source](<https://raw.githubusercontent.com/Dicklesworthstone/frankensonos/main/docs/PROTOCOL.md>) |
| mDNS | Sonos S2 | txt_key | `_sonos._tcp ; TXT bootseq` | Reboot detection | [source](<https://raw.githubusercontent.com/Dicklesworthstone/frankensonos/main/docs/PROTOCOL.md>) |
| mDNS | Sonos S2 | txt_key | `_sonos._tcp ; TXT location` | Description URL | [source](<https://raw.githubusercontent.com/Dicklesworthstone/frankensonos/main/docs/PROTOCOL.md>) |
| mDNS | Sonos S2 | txt_key | `_sonos._tcp ; TXT sslport` | TLS port, 1443 | [source](<https://raw.githubusercontent.com/Dicklesworthstone/frankensonos/main/docs/PROTOCOL.md>) |
| mDNS | Sonos S2 | txt_key | `_sonos._tcp ; TXT wss` | WebSocket path /websocket/api | [source](<https://raw.githubusercontent.com/Dicklesworthstone/frankensonos/main/docs/PROTOCOL.md>) |
| mDNS | Sonos S1 | txt_key | `_sonos._tcp ; TXT info` | S1 instance name is Sonos-<MAC>; no household field in this TXT record. | [source](<https://raw.githubusercontent.com/Dicklesworthstone/frankensonos/main/docs/PROTOCOL.md>) |
| mDNS | Sonos S1 | txt_key | `_sonos._tcp ; TXT vers` | S1 instance name is Sonos-<MAC>; no household field in this TXT record. | [source](<https://raw.githubusercontent.com/Dicklesworthstone/frankensonos/main/docs/PROTOCOL.md>) |
| mDNS | Sonos S1 | txt_key | `_sonos._tcp ; TXT protovers` | S1 instance name is Sonos-<MAC>; no household field in this TXT record. | [source](<https://raw.githubusercontent.com/Dicklesworthstone/frankensonos/main/docs/PROTOCOL.md>) |
| SDDP | ZonePlayers | sddp_type | `sonos:Zoneplayer` | Primary-Proxy media_service; Proxies media_service,amplifier. | [source](<https://github.com/sammck/sddp-discovery-protocol/blob/5430bc559933335b9765b7ccf781160140d1772f/README.md>) |
| SNMP | Sonos | sysobjectid_prefix | `1.3.6.1.4.1.44974` | Existing AV-DISCOVERY data; enterprise prefix only. 1 row(s) for this manufacturer in the existing SNMP table. | [source](<https://docs.vesana.org/en/integrationen/geraetekompatibilitaet/>) |

## CMDB mapping and existing SNMP data

Use the UDN `uuid:RINCON_<MAC>01400`, the normalized MAC address, or both to correlate SSDP and mDNS. Map `roomName` to a location or room label, `softwareVersion` to firmware, and extract the serial number from `serialNum`. Create a CI for each physical player, including stereo-pair members and hidden players, rather than one CI per group.

The existing [AV-DISCOVERY](../../AV-DISCOVERY/README.md) master CSV contains the Sonos SNMP entry.

## Tools

- [SoCo/SoCo](<https://github.com/SoCo/SoCo/tree/3a126d17ae57e1f92b918086dfeadb937c5fd5b3>) — Python Sonos library.
- [music-assistant/aiosonos](<https://github.com/music-assistant/aiosonos/tree/1751696775411095e33a3568a5afe3735ff17e91>) — Asynchronous Sonos library.
- [Home Assistant Sonos manifest](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/sonos/manifest.json>)
- [Control4 Sonos and SDDP FAQ](<https://docs.control4.com/docs/product/sonos-and-control4-sddp/dealer-faq/english/latest/>)
