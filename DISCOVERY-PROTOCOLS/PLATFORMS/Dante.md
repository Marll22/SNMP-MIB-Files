# Dante (Audinate)

[Back to overview](../README.md)

## Discovery

Dante devices publish DNS-SD services. Browse the device-level `_netaudio-arc._udp` and `_netaudio-cmc._udp` services for an inventory. Dante is embedded in products from many manufacturers, so a Dante service alone should classify the device as networked audio; read `mf` and `model` to determine the hardware manufacturer.

```bash
avahi-browse -rt _netaudio-arc._udp
avahi-browse -rt _netaudio-cmc._udp
avahi-browse -rt _netaudio-chan._udp
```

Example from the network-audio-controller device fixture for `avio-usb-1.local.`:

```json
{
  "host": "avio-usb-1.local.",
  "_netaudio-cmc._udp": {
    "channels": "0x6000004d",
    "cmcp_min": "1.0.0",
    "cmcp_vers": "1.2.0",
    "id": "001dc1fffe50368b",
    "mf": "Audinate",
    "model": "DIOUSB",
    "process": "0",
    "server_vers": "4.1.0"
  }
}
```

Channel instances are named `<channel>@<device>`. Group channels under the SRV host. The CMC `id` is commonly an 8-byte identifier derived from the MAC address; for example, `001dc1fffe50368b` contains the Audinate prefix `00:1D:C1`. Do not assume every ID has that layout, especially for software devices.

## Multicast and ports

| Address | Port | Use |
| --- | --- | --- |
| 224.0.0.251 | UDP 5353 | mDNS |
| 224.0.0.230–233 | UDP 8700–8708 | Multicast control and monitoring; 224.0.0.233 is used for heartbeat and 224.0.0.231 for control/monitoring |
| 224.0.1.129 | UDP 319–320 | PTP |
| 239.255.0.0/16 | UDP 4321 | Dante multicast audio |
| 239.69.0.0/16 | UDP 5004 | AES67 multicast audio |
| 239.255.255.255 | UDP 9875 | SAP for AES67 |
| 239.254.1.1, 239.254.3.3, 239.254.44.44 | UDP 9998 | Logging |
| Unicast | UDP 4440, 4444, 4455 | Audio control/routing |
| Unicast | UDP 8000–8002 | Dante Domain Manager device and proxy ports listed by nexgentec |

Sources: [nexgentec Dante network specification](<https://docs.nexgentecaudio.com/sdm/specification/network>), [Shure IP ports and protocols](<https://content-files.shure.com/FileRepository/common-ip-ports-v2.pdf>), [network-audio-controller protocol definitions](<https://github.com/chris-ritsen/network-audio-controller/blob/08f4314d73f938889de27fec42a89e7e712e8252/packages/netaudio-core/src/protocol.rs>).

The Shure document prints Dante control as `223.0.0.233`; the community implementation and nexgentec identify the heartbeat group as `224.0.0.233`, so the Shure value appears to be a typographical error. Software endpoints such as Dante Virtual Soundcard, Dante Via and Shure IntelliMix Room can use different port ranges. Use the SRV record for the actual port.

## Fingerprints

| Protocol | Product family | Type | Identifier | Notes | Source |
| --- | --- | --- | --- | --- | --- |
| mDNS | Dante | service_type | `_netaudio-arc._udp` | Dante audio routing/control (ARC). Use device-level ARC and CMC services for inventory. Identifies Dante technology; the hardware manufacturer may be another company. | [source](<https://github.com/chris-ritsen/network-audio-controller/blob/08f4314d73f938889de27fec42a89e7e712e8252/packages/netaudio/src/netaudio/core/_protocols.py>) |
| mDNS | Dante | service_type | `_netaudio-cmc._udp` | Dante connection/control monitoring (CMC); carries device id, manufacturer and model. Identifies Dante technology; the hardware manufacturer may be another company. | [source](<https://github.com/chris-ritsen/network-audio-controller/blob/08f4314d73f938889de27fec42a89e7e712e8252/packages/netaudio/src/netaudio/core/_protocols.py>) |
| mDNS | Dante | service_type | `_netaudio-dbc._udp` | Dante connection setup (DBC). Identifies Dante technology; the hardware manufacturer may be another company. | [source](<https://github.com/chris-ritsen/network-audio-controller/blob/08f4314d73f938889de27fec42a89e7e712e8252/packages/netaudio/src/netaudio/core/_protocols.py>) |
| mDNS | Dante | service_type | `_netaudio-chan._udp` | One advertisement per transmit channel, named <channel>@<device>. Do not create a CI per channel. Identifies Dante technology; the hardware manufacturer may be another company. | [source](<https://github.com/chris-ritsen/network-audio-controller/blob/08f4314d73f938889de27fec42a89e7e712e8252/packages/netaudio/src/netaudio/core/_protocols.py>) |
| mDNS | Dante | service_type | `_dantevideo._udp` | Dante video media service. Identifies Dante technology; the hardware manufacturer may be another company. | [source](<https://github.com/chris-ritsen/network-audio-controller/blob/08f4314d73f938889de27fec42a89e7e712e8252/packages/netaudio/src/netaudio/core/_protocols.py>) |
| mDNS | Dante | txt_key | `_netaudio-arc._udp ; TXT arcp_min` | Minimum ARC protocol version. Example: 0.2.4 | [source](<https://github.com/chris-ritsen/network-audio-controller/blob/08f4314d73f938889de27fec42a89e7e712e8252/tests/webapp/fixtures/devices.json>) |
| mDNS | Dante | txt_key | `_netaudio-arc._udp ; TXT arcp_vers` | ARC protocol version. Example: 2.7.41, 2.8.15, 2.8.9 | [source](<https://github.com/chris-ritsen/network-audio-controller/blob/08f4314d73f938889de27fec42a89e7e712e8252/tests/webapp/fixtures/devices.json>) |
| mDNS | Dante | txt_key | `_netaudio-arc._udp ; TXT mf` | Manufacturer. Example: Audinate, Digigram | [source](<https://github.com/chris-ritsen/network-audio-controller/blob/08f4314d73f938889de27fec42a89e7e712e8252/tests/webapp/fixtures/devices.json>) |
| mDNS | Dante | txt_key | `_netaudio-arc._udp ; TXT model` | Model identifier. Example: DIOBT, DIOUSB, DvsWin | [source](<https://github.com/chris-ritsen/network-audio-controller/blob/08f4314d73f938889de27fec42a89e7e712e8252/tests/webapp/fixtures/devices.json>) |
| mDNS | Dante | txt_key | `_netaudio-arc._udp ; TXT router_debug` | Router build information. Example: Build , Build :702 | [source](<https://github.com/chris-ritsen/network-audio-controller/blob/08f4314d73f938889de27fec42a89e7e712e8252/tests/webapp/fixtures/devices.json>) |
| mDNS | Dante | txt_key | `_netaudio-arc._udp ; TXT router_info` | Router/module description. Example: Audinate DCM, DIOBT, DIOUSB | [source](<https://github.com/chris-ritsen/network-audio-controller/blob/08f4314d73f938889de27fec42a89e7e712e8252/tests/webapp/fixtures/devices.json>) |
| mDNS | Dante | txt_key | `_netaudio-arc._udp ; TXT router_vers` | Router version. Example: 4.0.1, 4.3.0, 4.4.0 | [source](<https://github.com/chris-ritsen/network-audio-controller/blob/08f4314d73f938889de27fec42a89e7e712e8252/tests/webapp/fixtures/devices.json>) |
| mDNS | Dante | txt_key | `_netaudio-cmc._udp ; TXT channels` | Channel information. Example: 0x6000004d, 0x6000017f | [source](<https://github.com/chris-ritsen/network-audio-controller/blob/08f4314d73f938889de27fec42a89e7e712e8252/tests/webapp/fixtures/devices.json>) |
| mDNS | Dante | txt_key | `_netaudio-cmc._udp ; TXT cmcp_min` | Minimum CMC protocol version. Example: 1.0.0 | [source](<https://github.com/chris-ritsen/network-audio-controller/blob/08f4314d73f938889de27fec42a89e7e712e8252/tests/webapp/fixtures/devices.json>) |
| mDNS | Dante | txt_key | `_netaudio-cmc._udp ; TXT cmcp_vers` | CMC protocol version. Example: 1.2.0 | [source](<https://github.com/chris-ritsen/network-audio-controller/blob/08f4314d73f938889de27fec42a89e7e712e8252/tests/webapp/fixtures/devices.json>) |
| mDNS | Dante | txt_key | `_netaudio-cmc._udp ; TXT id` | Identifier; on CMC this is the device ID. Example: 001dc10812580000, 001dc1fffe50368b, 001dc1fffe5279b6 | [source](<https://github.com/chris-ritsen/network-audio-controller/blob/08f4314d73f938889de27fec42a89e7e712e8252/tests/webapp/fixtures/devices.json>) |
| mDNS | Dante | txt_key | `_netaudio-cmc._udp ; TXT mf` | Manufacturer. Example: Audinate, Digigram | [source](<https://github.com/chris-ritsen/network-audio-controller/blob/08f4314d73f938889de27fec42a89e7e712e8252/tests/webapp/fixtures/devices.json>) |
| mDNS | Dante | txt_key | `_netaudio-cmc._udp ; TXT model` | Model identifier. Example: DIOBT, DIOUSB, DvsWin | [source](<https://github.com/chris-ritsen/network-audio-controller/blob/08f4314d73f938889de27fec42a89e7e712e8252/tests/webapp/fixtures/devices.json>) |
| mDNS | Dante | txt_key | `_netaudio-cmc._udp ; TXT process` | Process identifier. Example: 0 | [source](<https://github.com/chris-ritsen/network-audio-controller/blob/08f4314d73f938889de27fec42a89e7e712e8252/tests/webapp/fixtures/devices.json>) |
| mDNS | Dante | txt_key | `_netaudio-cmc._udp ; TXT server_vers` | Server version. Example: 4.0.0, 4.1.0, 4.2.0 | [source](<https://github.com/chris-ritsen/network-audio-controller/blob/08f4314d73f938889de27fec42a89e7e712e8252/tests/webapp/fixtures/devices.json>) |
| mDNS | Dante | txt_key | `_netaudio-chan._udp ; TXT txtvers` | TXT version | [source](<https://github.com/chris-ritsen/network-audio-controller/blob/08f4314d73f938889de27fec42a89e7e712e8252/packages/netaudio-endpoint/src/advertisement.rs>) |
| mDNS | Dante | txt_key | `_netaudio-chan._udp ; TXT id` | Channel number | [source](<https://github.com/chris-ritsen/network-audio-controller/blob/08f4314d73f938889de27fec42a89e7e712e8252/packages/netaudio-endpoint/src/advertisement.rs>) |
| mDNS | Dante | txt_key | `_netaudio-chan._udp ; TXT nchan` | Flow channel capacity | [source](<https://github.com/chris-ritsen/network-audio-controller/blob/08f4314d73f938889de27fec42a89e7e712e8252/packages/netaudio-endpoint/src/advertisement.rs>) |
| mDNS | Dante | txt_key | `_netaudio-chan._udp ; TXT dbcp1` | DBC protocol revision | [source](<https://github.com/chris-ritsen/network-audio-controller/blob/08f4314d73f938889de27fec42a89e7e712e8252/packages/netaudio-endpoint/src/advertisement.rs>) |
| mDNS | Dante | txt_key | `_netaudio-chan._udp ; TXT dbcp` | DBC protocol revision | [source](<https://github.com/chris-ritsen/network-audio-controller/blob/08f4314d73f938889de27fec42a89e7e712e8252/packages/netaudio-endpoint/src/advertisement.rs>) |
| mDNS | Dante | txt_key | `_netaudio-chan._udp ; TXT rate` | Sample rate | [source](<https://github.com/chris-ritsen/network-audio-controller/blob/08f4314d73f938889de27fec42a89e7e712e8252/packages/netaudio-endpoint/src/advertisement.rs>) |
| mDNS | Dante | txt_key | `_netaudio-chan._udp ; TXT en` | Sample bit depth | [source](<https://github.com/chris-ritsen/network-audio-controller/blob/08f4314d73f938889de27fec42a89e7e712e8252/packages/netaudio-endpoint/src/advertisement.rs>) |
| mDNS | Dante | txt_key | `_netaudio-chan._udp ; TXT enc` | Sample bit depth | [source](<https://github.com/chris-ritsen/network-audio-controller/blob/08f4314d73f938889de27fec42a89e7e712e8252/packages/netaudio-endpoint/src/advertisement.rs>) |
| mDNS | Dante | txt_key | `_netaudio-chan._udp ; TXT pcm` | PCM format information | [source](<https://github.com/chris-ritsen/network-audio-controller/blob/08f4314d73f938889de27fec42a89e7e712e8252/packages/netaudio-endpoint/src/advertisement.rs>) |
| mDNS | Dante | txt_key | `_netaudio-chan._udp ; TXT fpp` | Frames per packet | [source](<https://github.com/chris-ritsen/network-audio-controller/blob/08f4314d73f938889de27fec42a89e7e712e8252/packages/netaudio-endpoint/src/advertisement.rs>) |
| mDNS | Dante | txt_key | `_netaudio-chan._udp ; TXT latency_ns` | Transmit latency in nanoseconds | [source](<https://github.com/chris-ritsen/network-audio-controller/blob/08f4314d73f938889de27fec42a89e7e712e8252/packages/netaudio-endpoint/src/advertisement.rs>) |
| mDNS | Dante | txt_key | `_netaudio-chan._udp ; TXT at2` | Boolean TXT attribute | [source](<https://github.com/chris-ritsen/network-audio-controller/blob/08f4314d73f938889de27fec42a89e7e712e8252/packages/netaudio-endpoint/src/advertisement.rs>) |
| mDNS | Dante | txt_key | `_netaudio-chan._udp ; TXT subdomain` | Named clock domain | [source](<https://github.com/chris-ritsen/network-audio-controller/blob/08f4314d73f938889de27fec42a89e7e712e8252/packages/netaudio-endpoint/src/advertisement.rs>) |
| mDNS | Dante | txt_key | `_netaudio-dbc._udp ; TXT dbcp1` | DBC protocol revision. | [source](<https://github.com/chris-ritsen/network-audio-controller/blob/08f4314d73f938889de27fec42a89e7e712e8252/packages/netaudio-endpoint/src/advertisement.rs>) |
| mDNS | Dante | txt_key | `_netaudio-dbc._udp ; TXT dbcp` | DBC protocol revision. | [source](<https://github.com/chris-ritsen/network-audio-controller/blob/08f4314d73f938889de27fec42a89e7e712e8252/packages/netaudio-endpoint/src/advertisement.rs>) |
| mDNS | Dante Virtual Soundcard | service_match | `_netaudio-arc._udp ; TXT mf=Audinate ; TXT model=DvsWin` | Observed combination in the network-audio-controller device fixtures. | [source](<https://github.com/chris-ritsen/network-audio-controller/blob/08f4314d73f938889de27fec42a89e7e712e8252/tests/webapp/fixtures/devices.json>) |
| mDNS | DIOBT | service_match | `_netaudio-arc._udp ; TXT mf=Audinate ; TXT model=DIOBT` | Observed combination in the network-audio-controller device fixtures. | [source](<https://github.com/chris-ritsen/network-audio-controller/blob/08f4314d73f938889de27fec42a89e7e712e8252/tests/webapp/fixtures/devices.json>) |
| mDNS | AVIO-USB | service_match | `_netaudio-arc._udp ; TXT mf=Audinate ; TXT model=DIOUSB` | Observed combination in the network-audio-controller device fixtures. | [source](<https://github.com/chris-ritsen/network-audio-controller/blob/08f4314d73f938889de27fec42a89e7e712e8252/tests/webapp/fixtures/devices.json>) |
| mDNS | LX-DANTE | service_match | `_netaudio-arc._udp ; TXT mf=Digigram ; TXT model=LX-DANTE` | Observed combination in the network-audio-controller device fixtures. | [source](<https://github.com/chris-ritsen/network-audio-controller/blob/08f4314d73f938889de27fec42a89e7e712e8252/tests/webapp/fixtures/devices.json>) |
| Dante | Dante | multicast | `224.0.0.231` | Control and monitoring group. | [source](<https://github.com/chris-ritsen/network-audio-controller/blob/08f4314d73f938889de27fec42a89e7e712e8252/packages/netaudio/src/netaudio/core/_protocols.py>) |
| Dante | Dante | multicast | `224.0.0.233` | Heartbeat group. | [source](<https://github.com/chris-ritsen/network-audio-controller/blob/08f4314d73f938889de27fec42a89e7e712e8252/packages/netaudio/src/netaudio/core/_protocols.py>) |
| Dante | Dante | port | `UDP 4440` | ARC. Use as a supporting signal only. | [source](<https://github.com/chris-ritsen/network-audio-controller/blob/08f4314d73f938889de27fec42a89e7e712e8252/packages/netaudio-core/src/protocol.rs>) |
| Dante | Dante | port | `UDP 4455` | ARC secondary. Use as a supporting signal only. | [source](<https://github.com/chris-ritsen/network-audio-controller/blob/08f4314d73f938889de27fec42a89e7e712e8252/packages/netaudio-core/src/protocol.rs>) |
| Dante | Dante | port | `UDP 8700` | Settings. Use as a supporting signal only. | [source](<https://github.com/chris-ritsen/network-audio-controller/blob/08f4314d73f938889de27fec42a89e7e712e8252/packages/netaudio-core/src/protocol.rs>) |
| Dante | Dante | port | `UDP 8702` | Information. Use as a supporting signal only. | [source](<https://github.com/chris-ritsen/network-audio-controller/blob/08f4314d73f938889de27fec42a89e7e712e8252/packages/netaudio-core/src/protocol.rs>) |
| Dante | Dante | port | `UDP 8708` | Heartbeat. Use as a supporting signal only. | [source](<https://github.com/chris-ritsen/network-audio-controller/blob/08f4314d73f938889de27fec42a89e7e712e8252/packages/netaudio-core/src/protocol.rs>) |
| Dante | Dante | port | `UDP 8800` | Control. Use as a supporting signal only. | [source](<https://github.com/chris-ritsen/network-audio-controller/blob/08f4314d73f938889de27fec42a89e7e712e8252/packages/netaudio-core/src/protocol.rs>) |
| Dante | Dante | port | `UDP 8751` | Controller metering. Use as a supporting signal only. | [source](<https://github.com/chris-ritsen/network-audio-controller/blob/08f4314d73f938889de27fec42a89e7e712e8252/packages/netaudio-core/src/protocol.rs>) |
| Dante | Dante | port | `UDP 8752` | Multicast metering. Use as a supporting signal only. | [source](<https://github.com/chris-ritsen/network-audio-controller/blob/08f4314d73f938889de27fec42a89e7e712e8252/packages/netaudio-core/src/protocol.rs>) |
| mDNS | Dante Via | service_type | `_netaudio-via._tcp` | Recognized as a Dante device service by network-audio-controller alongside ARC and CMC. | [source](<https://github.com/chris-ritsen/network-audio-controller/blob/08f4314d73f938889de27fec42a89e7e712e8252/packages/netaudio-core/src/device_lookup.rs>) |
| mDNS | Dante video | service_type | `_dantevid-flow._udp` | Dante video flow service. | [source](<https://github.com/chris-ritsen/network-audio-controller/blob/08f4314d73f938889de27fec42a89e7e712e8252/packages/netaudio-core/src/video/discovery.rs>) |

## CMDB mapping and existing SNMP data

Map `mf` to manufacturer, `model` to model, the mDNS instance or host to name, and the device ID/MAC to the network interface. If the same device also sends AES67 SAP announcements, attach those streams to the existing device. Audinate MAC prefix: `00:1D:C1`.

Existing SNMP notes: [AV-DISCOVERY/Audinate.md](../../AV-DISCOVERY/Audinate.md) and [AV-DISCOVERY/Extron-DMP64-Audinate-DDM-followups.md](../../AV-DISCOVERY/Extron-DMP64-Audinate-DDM-followups.md). See also [SAP and AES67](../SAP-AES67.md).

## Tools and documentation

- [chris-ritsen/network-audio-controller](<https://github.com/chris-ritsen/network-audio-controller/tree/08f4314d73f938889de27fec42a89e7e712e8252>) — Unofficial Dante controller; documents service types, ports and TXT fields.
- [avahi/avahi](<https://github.com/avahi/avahi/tree/2fa5b55b75331c87e1c6cc4884857ec394b631c5>) — Browse and resolve Dante services.
- [Audinate: setting up DNS discovery](<https://www.getdante.com/support/faq/setting-up-dns-discovery/>) — Returned HTTP 403 during this research.
- [Audinate: network ports used by Dante](<https://www.getdante.com/support/faq/which-network-ports-does-dante-use/>) — Returned HTTP 403 during this research.
