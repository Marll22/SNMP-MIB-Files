# Microsoft Xbox

## SmartGlass, UDP 5050

Discovery request, 16 bytes, big-endian:

`DD 00 00 0A 00 00 | 00 00 00 00 | 00 03 | 00 00 | 00 02`

Header: type `0xDD00`, payload length 10, version 0. Body: flags 0, client type 3, minimum version 0, maximum version 2.

The request can be sent to broadcast 255.255.255.255, multicast 239.255.255.250, or the console IP.

The discovery response type is `0xDD01`. It contains primary device flags, device type, console name, UUID, last error and a DER certificate. Device type `0x01` is Xbox One and `0x02` is Xbox 360.

Power-on is packet type `0xDD02`. Do not send it during inventory.

## Other identifiers

- mDNS `_xboxcol._tcp`: TXT `N` is the console name and `U` is the live ID.
- mDNS `_xboxda._tcp.local` is mentioned in SmartGlass LAN notes, but a reachable console did not always advertise it.
- DHCP hostname `xbox*`.
- DHCP vendor class `MSFT 5.0 XBOX`.
- Older Fingerbank option 55 lists: Xbox `1,3,6,15` and `3,6`; Xbox 360 `1,3,6`.

Sources: [OpenXbox simple messages](https://openxbox.org/smartglass-documentation/simple_message), [py-durango-tools mDNS](https://github.com/tuxuser/py-durango-tools/blob/HEAD/durango/network_transfer/mdns.py), [ripcord Xbox LAN notes](https://github.com/altrhombus/ripcord/blob/HEAD/docs/protocol/xbox-smartglass-lan.md).
