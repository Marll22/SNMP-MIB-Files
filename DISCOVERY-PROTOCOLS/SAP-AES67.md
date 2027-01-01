# SAP and AES67 (UDP 9875)

[Back to overview](README.md)

## Discovery

SAP is a passive announcement protocol. A sender periodically multicasts a description of each stream. Listen on UDP 9875; there is no query packet.

- AES67 implementations such as Dante announce on `239.255.255.255:9875`. See [Shure port documentation](<https://content-files.shure.com/FileRepository/common-ip-ports-v2.pdf>).
- The global SAP addresses defined by RFC 2974 are `224.2.127.254` and IPv6 `FF0X::2:7FFE`. `224.2.127.255` is the obsolete address.
- The aes67-sender example announces every 30 seconds. Listen for at least 30–60 seconds to collect current streams.
- A stream announcement identifies a stream and its originating address. Several streams can come from one device, and a device that is not transmitting may send none.

## Packet format

| Offset | Size | Field | Meaning |
| --- | --- | --- | --- |
| 0 | 1 byte | V (3 bits), A, R, T, E, C | V=1 for SAPv2; A=0 IPv4 origin, A=1 IPv6 origin; R reserved; T=0 announcement, T=1 deletion; E encrypted; C zlib-compressed. |
| 1 | 1 byte | Authentication length | Number of 32-bit words of authentication data. |
| 2 | 2 bytes | Message identifier hash | Together with the originating source, identifies a version of an announcement. Changes when the description changes. |
| 4 | 4 or 16 bytes | Originating source | Source IPv4 or IPv6 address. |
| variable | variable | Authentication data | Present only if authentication length is nonzero. |
| variable | variable | Payload type | MIME type terminated by a NUL byte, usually application/sdp. |
| variable | remainder | Payload | SDP text. For a deletion, usually the origin (o=) line of the deleted session. |

A common IPv4 AES67 packet starts with `20 00 <hash:2> <source IPv4:4>`, followed by `application/sdp` and a NUL byte. An otherwise identical deletion packet starts with `24`. The aes67-sender writes its hash in little-endian order; for correlation, treat the two hash bytes as an opaque value.

Source: [RFC 2974](<https://www.rfc-editor.org/rfc/rfc2974.txt>).

## Example SDP

Based on the aes67-sender implementation, with placeholders:

```
v=0
o=- <session id> <session version> IN IP4 <sender ip>
s=<stream name>
c=IN IP4 <multicast address>/32
t=0 0
a=clock-domain:PTPv2 0
m=audio 5004 RTP/AVP 96
a=rtpmap:96 L24/48000/2
a=sync-time:0
a=framecount:48
a=ptime:1
a=mediaclk:direct=0
a=ts-refclk:ptp=IEEE1588-2008:<PTP master>
a=recvonly
```

Excerpt from a Telos Alliance example for a stream to `239.30.22.1:5004`:

```
c=IN IP4 239.30.22.1
a=rtpmap:96 L24/48000/2
a=recvonly
a=ptime:1
a=ts-refclk:ptp=IEEE1588-2008:01-23-45-67-89-AB-CD-EF:127
a=mediaclk:direct=0
a=sync-time:0
```

## Fingerprints

| Type | Identifier | Notes | Source |
| --- | --- | --- | --- |
| multicast | `239.255.255.255:9875` | SAP announcements for AES67 streams. | [source](<https://content-files.shure.com/FileRepository/common-ip-ports-v2.pdf>) |
| packet_signature | `SAP first byte 0x20 ; application/sdp` | SAPv2 IPv4 announcement, followed by NUL-terminated application/sdp in the common AES67 form. | [source](<https://github.com/philhartung/aes67-sender/blob/0e8097dd73fb5e30d5ec2a4d7127000fb431ef2b/lib/sdp.js>) |
| packet_signature | `SAP first byte 0x24` | IPv4 SAP deletion message (T bit set). | [source](<https://www.rfc-editor.org/rfc/rfc2974.txt>) |
| sdp_field | `o=` | Origin and session identifier. Identifies a stream, not uniquely a physical device. | [source](<https://github.com/philhartung/aes67-sender/blob/0e8097dd73fb5e30d5ec2a4d7127000fb431ef2b/lib/sdp.js>) |
| sdp_field | `s=` | Stream/session name. Identifies a stream, not uniquely a physical device. | [source](<https://github.com/philhartung/aes67-sender/blob/0e8097dd73fb5e30d5ec2a4d7127000fb431ef2b/lib/sdp.js>) |
| sdp_field | `c=IN IP4 <multicast>/<ttl>` | Stream multicast address. Identifies a stream, not uniquely a physical device. | [source](<https://github.com/philhartung/aes67-sender/blob/0e8097dd73fb5e30d5ec2a4d7127000fb431ef2b/lib/sdp.js>) |
| sdp_field | `m=audio <port> RTP/AVP <payload>` | Audio media description. Identifies a stream, not uniquely a physical device. | [source](<https://github.com/philhartung/aes67-sender/blob/0e8097dd73fb5e30d5ec2a4d7127000fb431ef2b/lib/sdp.js>) |
| sdp_field | `a=rtpmap:<payload> L24/48000/<channels>` | Linear PCM encoding, sample rate and channel count. Identifies a stream, not uniquely a physical device. | [source](<https://github.com/philhartung/aes67-sender/blob/0e8097dd73fb5e30d5ec2a4d7127000fb431ef2b/lib/sdp.js>) |
| sdp_field | `a=ptime:<ms>` | Packet duration. Identifies a stream, not uniquely a physical device. | [source](<https://github.com/philhartung/aes67-sender/blob/0e8097dd73fb5e30d5ec2a4d7127000fb431ef2b/lib/sdp.js>) |
| sdp_field | `a=ts-refclk:ptp=IEEE1588-2008:<clock id>` | PTP reference clock. Identifies a stream, not uniquely a physical device. | [source](<https://github.com/philhartung/aes67-sender/blob/0e8097dd73fb5e30d5ec2a4d7127000fb431ef2b/lib/sdp.js>) |
| sdp_field | `a=mediaclk:direct=0` | Media clock mapping. Identifies a stream, not uniquely a physical device. | [source](<https://github.com/philhartung/aes67-sender/blob/0e8097dd73fb5e30d5ec2a4d7127000fb431ef2b/lib/sdp.js>) |
| sdp_field | `a=clock-domain:PTPv2 <domain>` | Clock domain annotation used by some AES67 senders. Identifies a stream, not uniquely a physical device. | [source](<https://github.com/philhartung/aes67-sender/blob/0e8097dd73fb5e30d5ec2a4d7127000fb431ef2b/lib/sdp.js>) |
| sdp_field | `a=sync-time:0` | Synchronization annotation used by some AES67 senders. Identifies a stream, not uniquely a physical device. | [source](<https://github.com/philhartung/aes67-sender/blob/0e8097dd73fb5e30d5ec2a4d7127000fb431ef2b/lib/sdp.js>) |
| sdp_field | `a=framecount:<frames>` | Frames per packet annotation used by some AES67 senders. Identifies a stream, not uniquely a physical device. | [source](<https://github.com/philhartung/aes67-sender/blob/0e8097dd73fb5e30d5ec2a4d7127000fb431ef2b/lib/sdp.js>) |
| sdp_field | `a=recvonly` | Media direction. Identifies a stream, not uniquely a physical device. | [source](<https://github.com/philhartung/aes67-sender/blob/0e8097dd73fb5e30d5ec2a4d7127000fb431ef2b/lib/sdp.js>) |

## Matching guidance

- Support authentication data, compression and packets that omit the optional payload type before extracting SDP.
- Store the origin IP from the SAP header and correlate it with mDNS, SNMP or the MAC vendor. SAP/SDP normally does not contain a reliable hardware manufacturer, model or serial number.
- Treat stream records as attributes of a device or as separate stream objects. Do not create one CI per stream unless the CMDB model calls for it.
- AES67 uses PTP for clocking. Dante devices may also announce their own mDNS services; see [Dante](PLATFORMS/Dante.md).

## Commands

```bash
tcpdump -n -s0 -w sap.pcap 'udp port 9875'
tshark -r sap.pcap -Y 'sap || sdp'
```

## Tools and specifications

- [RFC 2974 — Session Announcement Protocol](<https://www.rfc-editor.org/rfc/rfc2974.txt>)
- [RFC 4566 — SDP](<https://www.rfc-editor.org/rfc/rfc4566.txt>)
- [RFC 7272 — clock source and media clock SDP attributes](<https://www.rfc-editor.org/rfc/rfc7272.txt>)
- [RFC 3190 — RTP payload for linear audio](<https://www.rfc-editor.org/rfc/rfc3190.txt>)
- [RFC 3550 — RTP](<https://www.rfc-editor.org/rfc/rfc3550.txt>)
- [RFC 3551 — RTP audio/video profile](<https://www.rfc-editor.org/rfc/rfc3551.txt>)
- [Telos Alliance example SDP](<https://docs.telosalliance.com/docs/example-sdp-file>)
- [Shure device IP ports and protocols](<https://content-files.shure.com/FileRepository/common-ip-ports-v2.pdf>)
- [wireshark/wireshark](<https://github.com/wireshark/wireshark/tree/4819c69dff9f19833895046b439ac7758f1fcb61>) — epan/dissectors/packet-sap.c and packet-sdp.c; display filters sap and sdp.
- [philhartung/aes67-monitor](<https://github.com/philhartung/aes67-monitor/tree/c61e6212a901efc9cae1fff7041be4de742ce78a>) — Monitor for AES67, RAVENNA and ST 2110-30 streams.
- [philhartung/aes67-sender](<https://github.com/philhartung/aes67-sender/tree/0e8097dd73fb5e30d5ec2a4d7127000fb431ef2b>) — Generates SAP/SDP announcements.
- [jonasohland/sap-receiver](<https://github.com/jonasohland/sap-receiver/tree/386b69bdf98e7ac0bd86f2fd11864aa402820af7>) — Receives and stores AES67 SAP announcements. No license file was found, so it is linked only.
- [Mo-way/awesome-aoip](<https://github.com/Mo-way/awesome-aoip/tree/21d635f48f3fa60e7750cc946eea9f58fecae832>) — Community list of audio-over-IP tools.
