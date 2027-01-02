# Valve Steam

Steam In-Home Streaming discovery uses IPv4 UDP port 27036.

- The first 8 bytes of each packet are `0xFFFFFFFFA05F4C21` little-endian.
- The next 4 bytes are the header length, followed by a `CMsgRemoteClientBroadcastHeader` protobuf.
- The next 4 bytes are the body length, followed by the body protobuf.
- Discovery messages are broadcast to 255.255.255.255.
- The status response includes the control port, hostname, version, OS type, MAC addresses, IP addresses, Steam version and a `steam_deck` flag.

Valve OUI: E0:31:9E.

Sources: [Steam In-Home Streaming discovery protocol](https://codingrange.com/blog/steam-in-home-streaming-discovery-protocol), [Wireshark dissector](https://github.com/wireshark/wireshark/blob/55d6bc873342c251d39634504aeba274b7a7bde4/epan/dissectors/packet-steam-ihs-discovery.c).
