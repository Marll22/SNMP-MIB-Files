# Crestron

[Back to overview](../README.md)

## UDP autodiscovery

Crestron devices answer an unauthenticated discovery broadcast on UDP 41794, the same service used by Crestron Toolbox. Broadcasts stay within the local subnet, so send from each relevant interface. The community discovery tool notes that the responder can be disabled with the console command `autodiscovery off`. Close Toolbox before binding UDP 41794, because Toolbox uses that port.

| Packet | Offset | Length | Content |
| --- | --- | --- | --- |
| Request | 0 | 10 | 14 00 00 00 01 04 00 03 00 00 |
| Request | 10 | 256 | Sender hostname in ASCII, zero-padded. Total request length: 266 bytes. |
| Response | 0 | 1 | 0x15 identifies a discovery response. |
| Response | 1 | 9 | Remaining header bytes; these vary between responses. |
| Response | 10 | 256 | NUL-padded device hostname. |
| Response | 266 | 128 | NUL-padded information: MODEL [vVERSION (BUILD DATE), #SERIAL] @E-MACADDR. Total response length: 394 bytes. |

Request example, showing the beginning of the packet; the remaining bytes through byte 265 are zero:

```
14 00 00 00 01 04 00 03 00 00  discovery  ... zero padding
```

Decoded response information from a published capture:

```
DIN-AP3 [v1.503.3318.26859 (Feb 01 2018), #00D93D96] @E-00107f74f65f
```

That published capture is in [AMP-Research](<https://github.com/Phenomite/AMP-Research/blob/2c78c06ae5a1484ca6a4c9da2895d29092b1c303/Port%2041794%20-%20Crestron%20CIP/README.md>). Other observed models in the community tool include CP4, TS-1070 and XIO-CLOUD-GATEWAY.

Reference parser: [crestron_discovery.py](../REFERENCE/crestron/crestron_discovery/crestron_discovery.py). The model is the first token of the information block. Firmware follows `[v`, the build date is enclosed in parentheses, the serial number follows `#` or `%`, and the MAC address is the 12 hexadecimal digits after `@E-`. Check the first byte and packet length before reading fixed offsets.

## TCP CIP

Crestron CIP (Crestron over IP) uses TCP 41794; secure CIP uses TCP 41796. It is distinct from the Common Industrial Protocol, which Wireshark decodes as `cip`. Do not use the industrial CIP dissector for Crestron traffic.

A CIP message consists of a 1-byte type, a 2-byte big-endian payload length and the payload. From [python-cipclient](<https://github.com/klenae/python-cipclient/blob/1a1550586e50af62857efcbee0c60f6c57453f9f/cipclient.py>):

| Type | Meaning |
| --- | --- |
| 0x0F | Registration request event sent when a client connects. The client responds with 0x01 containing its IP ID. |
| 0x02 | Registration result. Payload 00 00 00 1f indicates success; ff ff 02 indicates an unknown IP ID. |
| 0x03 | Control system disconnect. |
| 0x05 | Data, including digital and analog joins, update requests and date/time. |
| 0x0D / 0x0E | Heartbeat. The client sends 0d 00 02 00 00. |
| 0x12 | Serial join data. |

Use UDP autodiscovery for inventory. CIP registration uses a control IP ID and is not needed to identify a device.

| Port | Crestron Home use |
| --- | --- |
| UDP 41794 | AutoDiscovery |
| TCP 41794 | CIP |
| TCP 41796 | Secure CIP |
| TCP 22 | SSH |
| TCP 80 / 443 | Web and Crestron Home setup |
| TCP 49200 | Mobility services, CP4-R only |
| TCP 50001 | Secure CRPC |
| TCP 49000 | Configure Pro WebSocket |

Source: [Ports Used by Crestron Home](<https://docs.crestron.com/en-us/9599/Content/Ports%20Used.htm>).

## Fingerprints

| Protocol | Product family | Type | Identifier | Notes | Source |
| --- | --- | --- | --- | --- | --- |
| Crestron | AutoDiscovery devices | packet_signature | `UDP 41794 ; response byte 0 = 0x15` | Response is normally 394 bytes. Hostname at offset 10; information block at offset 266. | [source](<https://github.com/n1gh7shift/crestron_discovery/blob/bdc878fc40e3160e55e0b8f5dea370acf808a594/README.md>) |
| Crestron | AutoDiscovery devices | request_signature | `UDP 41794 ; 14 00 00 00 01 04 00 03 00 00` | Discovery request; 266 bytes, sender hostname from offset 10, zero-padded. | [source](<https://github.com/n1gh7shift/crestron_discovery/blob/bdc878fc40e3160e55e0b8f5dea370acf808a594/README.md>) |
| Crestron | AutoDiscovery devices | response_pattern | `MODEL [vVERSION (BUILD DATE), #SERIAL] @E-MACADDR` | Serial prefix may be # or %. MAC follows @E- as 12 hex digits. | [source](<https://github.com/n1gh7shift/crestron_discovery/blob/bdc878fc40e3160e55e0b8f5dea370acf808a594/README.md>) |
| Crestron | CIP | port | `TCP 41794` | Crestron Internet Protocol (CIP), a control connection rather than the UDP discovery service. | [source](<https://docs.crestron.com/en-us/9599/Content/Ports%20Used.htm>) |
| Crestron | Secure CIP | port | `TCP 41796` | Secure CIP over TLS. | [source](<https://docs.crestron.com/en-us/9599/Content/Ports%20Used.htm>) |
| Crestron | Crestron Home | port | `TCP 50001` | Secure CRPC for the Crestron Home app. | [source](<https://docs.crestron.com/en-us/9599/Content/Ports%20Used.htm>) |
| SNMP | Crestron | sysobjectid_prefix | `1.3.6.1.4.1.3212` | Existing AV-DISCOVERY data; enterprise prefix only. 7 row(s) for this manufacturer in the existing SNMP table. | [source](<https://help.crestron.com/toolbox/Content/System_Info/SNMP/snmp_mibs.html>) |

## CMDB mapping and existing SNMP data

Map the hostname to the CI name, and store model, firmware, serial number and MAC address from the UDP response. Crestron MAC prefixes include `00:10:7F`, `94:88:35` and `C4:42:68`.

Existing SNMP notes: [AV-DISCOVERY/Crestron.md](../../AV-DISCOVERY/Crestron.md) and [AV-DISCOVERY/Extron-FlexPlus-AMX-NX-Crestron-NVX-followups.md](../../AV-DISCOVERY/Extron-FlexPlus-AMX-NX-Crestron-NVX-followups.md). Some Crestron devices, such as the TSS-10, report a generic net-snmp sysObjectID, which makes the UDP discovery response a useful additional classifier.

## Tools

- [n1gh7shift/crestron_discovery](<https://github.com/n1gh7shift/crestron_discovery/tree/bdc878fc40e3160e55e0b8f5dea370acf808a594>) — MIT Python discovery tool; run with --no-web to skip its follow-up TCP 443 check.
- [alvaroyurrita/AlYurr_CrestronDeviceDiscovery](<https://github.com/alvaroyurrita/AlYurr_CrestronDeviceDiscovery/tree/67aa6fbe53cecfbc087682d4297a034152cf5aa1>) — Apache-2.0 C# discovery library.
- [kielthecoder/CrestronAutoDiscovery](<https://github.com/kielthecoder/CrestronAutoDiscovery/tree/2241eb04aa7b7e9ff35f439804cf3db9bd8bbc10>) — SIMPL# discovery library.
- [klenae/python-cipclient](<https://github.com/klenae/python-cipclient/tree/1a1550586e50af62857efcbee0c60f6c57453f9f>) — Python CIP client.
- [rdriscoll/Crestron-CIP](<https://github.com/rdriscoll/Crestron-CIP/tree/a2e7bd30b42be71f7538e7f1b33fee05d7509c52>) — C# implementation of a CIP control-system endpoint.

## Console queries added January 1, 2027

The Crestron Terminal Port is TCP 41795 (IANA `crestron-ctp`); the secure terminal port is TCP 41797. Console command `ver` shows the current firmware version, and `ver -v` shows all firmware versions. A serial-number console command was not confirmed. See [AV-CONTROL-QUERY-PROTOCOLS.md](../AV-CONTROL-QUERY-PROTOCOLS.md).
