# SDDP (UDP 1902)

[Back to overview](README.md)

## Discovery

Control4's Simple Device Discovery Protocol resembles SSDP but uses a different port and different start lines. Control4 offers SDDP to manufacturers so that a Control4 controller can recognize their equipment and add the appropriate driver. The community implementations were derived from observed traffic; the official implementation is distributed through Control4's partner program.

- Multicast address: `239.255.255.250`, UDP `1902`.
- A client sends `SEARCH` from an ephemeral port. The device replies by unicast, typically from UDP 1902, to the client.
- Devices periodically multicast `NOTIFY ALIVE`. The sammck library describes a typical interval of 20 minutes and shows `Max-Age: 1800`.
- Other notifications are `NOTIFY OFFLINE` and `NOTIFY IDENTIFY`. openHAB tests also show a `SDDP/1.0 404 NOT FOUND` response.
- Lines end in CRLF. String header values are enclosed in double quotes; strip the quotes before matching.

## Example packets

Search:

```
SEARCH * SDDP/1.0
Host: "192.168.4.237:24378"
```

Advertisement of a JVC projector:

```
NOTIFY ALIVE SDDP/1.0
From: "192.168.4.237:1902"
Host: "JVC_PROJECTOR-E0DADC152802"
Max-Age: 1800
Type: "JVCKENWOOD:Projector"
Primary-Proxy: "projector"
Proxies: "projector"
Manufacturer: "JVCKENWOOD"
Model: "DLA-RS3100_NZ8"
Driver: "projector_JVCKENWOOD_DLA-RS3100_NZ8.c4i"
```

A response to an active search uses the same headers with the first line `SDDP/1.0 200 OK`.

## Fingerprints

| Manufacturer | Type | Identifier | Notes | Source |
| --- | --- | --- | --- | --- |
| Generic | message_start | `NOTIFY ALIVE SDDP/1.0` | SDDP message start line. | [source](<https://github.com/openhab/openhab-core/blob/9ad8a414ece5f3353cba47c4aca40d40292c0028/bundles/org.openhab.core.config.discovery.sddp/src/main/java/org/openhab/core/config/discovery/sddp/SddpDiscoveryService.java>) |
| Generic | message_start | `NOTIFY OFFLINE SDDP/1.0` | SDDP message start line. | [source](<https://github.com/openhab/openhab-core/blob/9ad8a414ece5f3353cba47c4aca40d40292c0028/bundles/org.openhab.core.config.discovery.sddp/src/main/java/org/openhab/core/config/discovery/sddp/SddpDiscoveryService.java>) |
| Generic | message_start | `NOTIFY IDENTIFY SDDP/1.0` | SDDP message start line. | [source](<https://github.com/openhab/openhab-core/blob/9ad8a414ece5f3353cba47c4aca40d40292c0028/bundles/org.openhab.core.config.discovery.sddp/src/main/java/org/openhab/core/config/discovery/sddp/SddpDiscoveryService.java>) |
| Generic | message_start | `SDDP/1.0 200 OK` | SDDP message start line. | [source](<https://github.com/openhab/openhab-core/blob/9ad8a414ece5f3353cba47c4aca40d40292c0028/bundles/org.openhab.core.config.discovery.sddp/src/main/java/org/openhab/core/config/discovery/sddp/SddpDiscoveryService.java>) |
| Generic | sddp_header | `From` | Device IP address and port. String values are normally double-quoted. | [source](<https://github.com/sammck/sddp-discovery-protocol/blob/5430bc559933335b9765b7ccf781160140d1772f/README.md>) |
| Generic | sddp_header | `Host` | Device name; in a SEARCH request, the requesting client address. String values are normally double-quoted. | [source](<https://github.com/sammck/sddp-discovery-protocol/blob/5430bc559933335b9765b7ccf781160140d1772f/README.md>) |
| Generic | sddp_header | `Max-Age` | Advertisement lifetime in seconds. String values are normally double-quoted. | [source](<https://github.com/sammck/sddp-discovery-protocol/blob/5430bc559933335b9765b7ccf781160140d1772f/README.md>) |
| Generic | sddp_header | `Type` | Usually <manufacturer>:<device type>. String values are normally double-quoted. | [source](<https://github.com/sammck/sddp-discovery-protocol/blob/5430bc559933335b9765b7ccf781160140d1772f/README.md>) |
| Generic | sddp_header | `Primary-Proxy` | Main Control4 proxy type. String values are normally double-quoted. | [source](<https://github.com/sammck/sddp-discovery-protocol/blob/5430bc559933335b9765b7ccf781160140d1772f/README.md>) |
| Generic | sddp_header | `Proxies` | Comma-separated Control4 proxy types. String values are normally double-quoted. | [source](<https://github.com/sammck/sddp-discovery-protocol/blob/5430bc559933335b9765b7ccf781160140d1772f/README.md>) |
| Generic | sddp_header | `Manufacturer` | Manufacturer name. String values are normally double-quoted. | [source](<https://github.com/sammck/sddp-discovery-protocol/blob/5430bc559933335b9765b7ccf781160140d1772f/README.md>) |
| Generic | sddp_header | `Model` | Model. String values are normally double-quoted. | [source](<https://github.com/sammck/sddp-discovery-protocol/blob/5430bc559933335b9765b7ccf781160140d1772f/README.md>) |
| Generic | sddp_header | `Driver` | Control4 driver filename, typically .c4i. String values are normally double-quoted. | [source](<https://github.com/sammck/sddp-discovery-protocol/blob/5430bc559933335b9765b7ccf781160140d1772f/README.md>) |
| JVC | sddp_type | `JVCKENWOOD:Projector` | Manufacturer: JVCKENWOOD; example model DLA-RS3100_NZ8; Primary-Proxy projector. | [source](<https://github.com/sammck/sddp-discovery-protocol/blob/5430bc559933335b9765b7ccf781160140d1772f/README.md>) |
| Sonos | sddp_type | `sonos:Zoneplayer` | Primary-Proxy media_service; Proxies media_service,amplifier. | [source](<https://github.com/sammck/sddp-discovery-protocol/blob/5430bc559933335b9765b7ccf781160140d1772f/README.md>) |

## Matching guidance

- Prefer `Manufacturer` and `Model` for CI attributes. `Type` usually combines a manufacturer identifier and a device type, for example `JVCKENWOOD:Projector`.
- `Primary-Proxy` and `Proxies` describe the Control4 function, such as `projector`, `media_service` or `amplifier`.
- Use the IP address in the UDP packet as the observed address, and check it against `From`.
- SDDP does not guarantee a serial number or MAC address. Correlate with SSDP, mDNS, SNMP or the switch's LLDP/ARP data before merging CIs.

## Commands

```bash
sddp --help
tcpdump -n -s0 -A 'udp port 1902'
```

The `sddp` command is provided by sammck/sddp-discovery-protocol.

## Tools and documentation

- [Control4 SDDP brochure](<https://res.cloudinary.com/control4/image/upload/v1624303156/downloads/simple-device-discovery-protocol-brochure-rev-a_kk5ubn.pdf>) — Describes the partner program; further information through partners@control4.com.
- [Control4: Sonos and Control4 SDDP FAQ](<https://docs.control4.com/docs/product/sonos-and-control4-sddp/dealer-faq/english/latest/>)
- [Home Assistant community: Control4/Triad audio matrix via SDDP](<https://community.home-assistant.io/t/directly-controlling-a-control4-triad-audio-matrix-via-sddp/319975>) — Direct retrieval returned HTTP 403.
- [openHAB commit adding SDDP IDENTIFY support](<https://github.com/openhab/openhab-core/commit/940a9905db4ab2c1130aa5e66c5e296032d9f287>)
- [sammck/sddp-discovery-protocol](<https://github.com/sammck/sddp-discovery-protocol/tree/5430bc559933335b9765b7ccf781160140d1772f>) — Python client, server and command-line tool; includes example messages.
- [openhab/openhab-core](<https://github.com/openhab/openhab-core/tree/9ad8a414ece5f3353cba47c4aca40d40292c0028>) — SDDP discovery service in bundles/org.openhab.core.config.discovery.sddp.
- [The1TrueJoe/sddp](<https://github.com/The1TrueJoe/sddp/tree/0bfade662ddb5a0adc935366e55b7545637a9471>) — Rust implementation.
- [AndreMarcato/PySDDP](<https://github.com/AndreMarcato/PySDDP/tree/e61e4a1af563cef748085981e54e3616158113f8>) — Another Python SDDP implementation.
