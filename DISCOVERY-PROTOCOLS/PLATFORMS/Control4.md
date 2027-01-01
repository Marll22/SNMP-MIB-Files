# Control4

[Back to overview](../README.md)

## Discovery

Control4 Director controllers are discovered by Home Assistant through SSDP using the search target `c4:director`. Third-party AV equipment compatible with Control4 announces itself with Control4's SDDP on UDP 1902, which includes the manufacturer, model and suggested Control4 driver.

```http
M-SEARCH * HTTP/1.1
HOST: 239.255.255.250:1900
MAN: "ssdp:discover"
MX: 2
ST: c4:director
```

The request above applies the standard SSDP format to the Control4 search target listed by Home Assistant.

SDDP search:

```text
SEARCH * SDDP/1.0
Host: "<MID Server IP>:<UDP port>"
```

Send the SDDP search to `239.255.255.250:1902`. A Sonos player can reply with `Type: "sonos:Zoneplayer"`; a JVC projector example uses `Type: "JVCKENWOOD:Projector"`. See [SDDP](../SDDP.md) for complete packets and header definitions.

## Fingerprints

| Protocol | Product family | Type | Identifier | Notes | Source |
| --- | --- | --- | --- | --- | --- |
| SSDP | Control4 | ssdp_match | `st=c4:director` | Home Assistant integration "control4"; all listed conditions must match. | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/control4/manifest.json>) |
| SDDP | D-ILA projectors | sddp_type | `JVCKENWOOD:Projector` | Manufacturer: JVCKENWOOD; example model DLA-RS3100_NZ8; Primary-Proxy projector. | [source](<https://github.com/sammck/sddp-discovery-protocol/blob/5430bc559933335b9765b7ccf781160140d1772f/README.md>) |
| SDDP | ZonePlayers | sddp_type | `sonos:Zoneplayer` | Primary-Proxy media_service; Proxies media_service,amplifier. | [source](<https://github.com/sammck/sddp-discovery-protocol/blob/5430bc559933335b9765b7ccf781160140d1772f/README.md>) |
| SNMP | Control4 | sysobjectid_prefix | `1.3.6.1.4.1.35177` | Existing AV-DISCOVERY data; enterprise prefix only. 2 row(s) for this manufacturer in the existing SNMP table. | [source](<https://www.c4forums.com/forums/topic/24838-snmp-experts/>) |

## CMDB mapping and existing SNMP data

Classify a response to `c4:director` as a Control4 controller. Classify an SDDP announcement by its own `Manufacturer` and `Model`; an SDDP device is not necessarily manufactured by Control4. Control4's registered MAC prefix includes `00:0F:FF`.

Existing SNMP notes: [AV-DISCOVERY/VB120-Control4-Genelec-AVoIP-followups.md](../../AV-DISCOVERY/VB120-Control4-Genelec-AVoIP-followups.md).

## Sources

- [Home Assistant Control4 manifest](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/control4/manifest.json>)
- [Control4 SDDP brochure](<https://res.cloudinary.com/control4/image/upload/v1624303156/downloads/simple-device-discovery-protocol-brochure-rev-a_kk5ubn.pdf>)
- [Control4 Sonos and SDDP FAQ](<https://docs.control4.com/docs/product/sonos-and-control4-sddp/dealer-faq/english/latest/>)
- [sammck/sddp-discovery-protocol](<https://github.com/sammck/sddp-discovery-protocol/tree/5430bc559933335b9765b7ccf781160140d1772f>) — SDDP client and server.
- [openhab/openhab-core](<https://github.com/openhab/openhab-core/tree/9ad8a414ece5f3353cba47c4aca40d40292c0028>) — openHAB SDDP discovery.
