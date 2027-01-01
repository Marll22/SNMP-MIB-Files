# Discovery protocols for network and AV devices

Fingerprints and protocol references for building ServiceNow Discovery patterns and CMDB classifiers. This folder complements the existing SNMP data in [AV-DISCOVERY](../AV-DISCOVERY/README.md). It was prepared on December 31, 2026 from public specifications, vendor documentation and open-source implementations. The patterns described here have not been tested against live devices as part of this collection.

## Contents

- [DISCOVERY-FINGERPRINTS.csv](DISCOVERY-FINGERPRINTS.csv) — 706 fingerprint rows covering 178 manufacturer labels, plus generic protocol identifiers.
- [PLATFORMS](PLATFORMS/) — [Crestron](PLATFORMS/Crestron.md), [Dante](PLATFORMS/Dante.md), [Q-SYS](PLATFORMS/Q-SYS.md), [Control4](PLATFORMS/Control4.md), [Sonos](PLATFORMS/Sonos.md), [Apple AirPlay](<PLATFORMS/Apple AirPlay.md>), [Denon and Marantz](PLATFORMS/Denon-Marantz.md), and [other AV vendors](<PLATFORMS/Other AV Vendors.md>).
- [REFERENCE](REFERENCE/README.md) — unchanged specifications, sample packets and open-source code, with license files.
- [SOURCES.md](SOURCES.md) — source URLs, including sources that could not be retrieved.

## Ports and protocols

| Protocol | Port | Address | Common uses | Details |
| --- | --- | --- | --- | --- |
| mDNS / DNS-SD | UDP 5353 | 224.0.0.251; FF02::FB | AirPlay, Chromecast, Dante, network speakers | [MDNS-DNS-SD.md](MDNS-DNS-SD.md) |
| SSDP / UPnP | UDP 1900 | 239.255.255.250; FF02::C, FF05::C, FF0E::C | DLNA, smart TVs, AV receivers, media servers | [SSDP-UPNP.md](SSDP-UPNP.md) |
| WS-Discovery / ONVIF | UDP 3702 | 239.255.255.250; FF02::C | IP cameras, ONVIF devices, printers, Windows devices | [WS-DISCOVERY-ONVIF.md](WS-DISCOVERY-ONVIF.md) |
| SNMP | UDP 161; traps UDP 162 | Unicast | Inventory, status, monitoring; reads LLDP neighbors from switches | [SNMP.md](SNMP.md) |
| SAP / AES67 | UDP 9875 | 239.255.255.255 (AES67); 224.2.127.254 (global SAP) | Professional audio streams | [SAP-AES67.md](SAP-AES67.md) |
| LLDP | Layer 2, EtherType 0x88CC | 01:80:C2:00:00:0E and other nearest-bridge addresses | Topology and connected devices | [LLDP.md](LLDP.md) |
| SDDP | UDP 1902 | 239.255.255.250 | Control4-compatible AV equipment | [SDDP.md](SDDP.md) |
| Crestron AutoDiscovery | UDP 41794 | Broadcast | Crestron processors, panels and other devices | [Crestron](PLATFORMS/Crestron.md) |
| Crestron CIP / secure CIP | TCP 41794 / 41796 | Unicast | Crestron control sessions | [Crestron](PLATFORMS/Crestron.md) |
| Q-SYS QDP | UDP 2467–2470; unicast 6504 | 224.0.23.175 | Q-SYS Cores and peripherals | [Q-SYS](<PLATFORMS/Q-SYS.md>) |
| AMX beacon | UDP 9131 | 239.255.250.250 | AMX and AMX-compatible devices | [Other AV vendors](<PLATFORMS/Other AV Vendors.md>) |
| Shure SLP | UDP 8427 | 239.255.254.253 | Shure devices | [Other AV vendors](<PLATFORMS/Other AV Vendors.md>) |
| PJLink Class 2 | UDP 4352; control TCP 4352 | Broadcast | Projectors and displays | [Other AV vendors](<PLATFORMS/Other AV Vendors.md>) |
| Onkyo / Pioneer eISCP | UDP and TCP 60128 | Broadcast | AV receivers | [Other AV vendors](<PLATFORMS/Other AV Vendors.md>) |

## Using this data to build ServiceNow patterns

1. **Collect on each VLAN.** Most of these protocols use link-local multicast or broadcast. Run a MID Server probe or a MID Server script on each AV VLAN, binding to the interface for that VLAN. Check that the MID Server host firewall allows the returning UDP traffic. For passive protocols (SAP, QDP and unsolicited announcements), listen on the protocol's port for long enough to receive an announcement.
2. **Send read-only discovery requests.** Use the queries in each protocol file. Listen passively for SAP and QDP. Retrieve SSDP description XML or, for ONVIF, call `GetDeviceInformation` only when appropriate credentials are available.
3. **Normalize the results.** Store one observation per response with protocol, source IP, service or device type, manufacturer, model, serial number, MAC, firmware, unique identifier and raw attributes. Parse XML by local name, SSDP headers case-insensitively, and SDDP values after removing quotes.
4. **Classify from most specific to least specific.** Load the CSV into a lookup table and apply rules in this order:
   1. Vendor-specific protocol and manufacturer fields, such as a Crestron UDP 41794 response, a QDP `<QDP>` packet, or an SDDP `Manufacturer`.
   2. A combination such as SSDP device type plus UPnP `manufacturer`, or an mDNS service plus a TXT value.
   3. Vendor-specific service types, such as `_sonos._tcp` or `_netaudio-arc._udp`.
   4. Shared capabilities, such as `_airplay._tcp`, `_googlecast._tcp` or `MediaRenderer:1`. Use these only when another field identifies the device type or manufacturer.
   5. MAC vendor prefix, as supporting evidence only.
5. **Correlate before creating CIs.** Combine observations from several protocols for the same physical device. Prefer manufacturer plus serial number, then MAC address, then a stable protocol identifier such as a UPnP UDN or ONVIF endpoint UUID. Use IP address only as a temporary correlation key. Pass reconciled records through the ServiceNow Identification and Reconciliation Engine.
6. **Enrich with existing data.** If SNMP is available, compare the result with [AV-DISCOVERY](../AV-DISCOVERY/AV-SNMP-IDENTIFICATION.csv). Read LLDP neighbor tables from switches to record which switch and port an AV device is connected to.

| Observed identifier | Suggested initial classification | Attributes to extract | `servicenow_class` |
| --- | --- | --- | --- |
| Crestron UDP 41794 response starting with 0x15 | Crestron control processor or AV device, refined by model | Hostname, model, firmware, serial, MAC | `x_2359424_avcmdb_control_proc`; `x_2359424_avcmdb_touch_panel` for TS/TSW panel models |
| `_netaudio-arc._udp` or `_netaudio-cmc._udp` | Networked audio device | Dante `mf`, `model`, CMC `id` | `x_2359424_avcmdb_audio_iface` |
| QDP XML `<QDP>` | QSC Q-SYS Core or peripheral | `n`/`name`, `part_number`, `lan_a_mac`, `lan_a_lldp` | `x_2359424_avcmdb_audio_dsp` for Q-SYS Core; peripherals by part type, such as `x_2359424_avcmdb_camera`, `x_2359424_avcmdb_touch_panel` or `x_2359424_avcmdb_audio_iface` |
| UPnP `ZonePlayer:1` and `Sonos, Inc.` | Sonos speaker | UDN/RINCON, model, serial, firmware, room | `x_2359424_avcmdb_speaker` |
| UPnP manufacturer Denon or Marantz | AV receiver or HEOS speaker | `modelName`, serial, UDN | `x_2359424_avcmdb_amplifier` for AV receivers; `x_2359424_avcmdb_speaker` for HEOS speakers |
| ONVIF `tds:Device` or `dn:NetworkVideoTransmitter` | IP camera or video device | Endpoint UUID, scopes, GetDeviceInformation | `x_2359424_avcmdb_camera` for `dn:NetworkVideoTransmitter`; `x_2359424_avcmdb_surveillance` for NVRs; otherwise blank until the device type is known |
| SDDP `NOTIFY ALIVE` | Class indicated by `Primary-Proxy` and `Type` | `Manufacturer`, `Model` | Class indicated by `Primary-Proxy` and `Type`, such as `JVCKENWOOD:Projector` → `x_2359424_avcmdb_projector` or `sonos:Zoneplayer` → `x_2359424_avcmdb_speaker` |
| SAP announcement with `a=ts-refclk:ptp=...` | Audio stream attached to the originating device | Stream name, multicast address, encoding, PTP clock | Blank for stream announcements; `x_2359424_avcmdb_avoip` only for a device-level AES67 or NMOS node |

## CSV columns

`protocol, manufacturer, product_family, identifier_type, identifier_value, notes, source_url, servicenow_class`

- `servicenow_class` is the full ServiceNow AV CMDB table name, such as `x_2359424_avcmdb_audio_iface`. It is filled only when the identifier reasonably implies a specific AV device type. **A blank value means there is no reliable class**: the row is a generic protocol, a MAC/LLDP definition, a shared capability, a non-AV device, or too ambiguous to classify. Rows with a blank value should not be used on their own to assign a CMDB class. When an observed model identifies a more specific device type, use that model to refine the class.
- `Generic` means the identifier describes a shared protocol or device function and does not identify a manufacturer.
- A `service_match` or `ssdp_match` value contains several conditions separated by ` ; `; all conditions in that row must match.
- Angle brackets denote variable parts. Example values marked as such in the notes are illustrations.
- GitHub source links are pinned to the commit collected.

| Protocol | CSV rows |
| --- | --- |
| AMX Beacon | 2 |
| Biamp | 1 |
| Crestron | 6 |
| Dante | 10 |
| LLDP | 112 |
| MAC | 41 |
| Onkyo eISCP | 4 |
| PJLink | 2 |
| QDP | 32 |
| SAP | 15 |
| SDDP | 15 |
| SNMP | 5 |
| SSDP | 111 |
| Shure SLP | 2 |
| WS-Discovery | 25 |
| mDNS | 323 |

Discovery advertisements are unauthenticated in most of these protocols. Treat them as identification hints and avoid changing device configuration during inventory.
