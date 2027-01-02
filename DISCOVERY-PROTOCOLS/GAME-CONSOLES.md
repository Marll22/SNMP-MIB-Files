# Game consoles

Local discovery and identification for game consoles. Console classes are left blank in the CSV because `av_ci_classes.txt` has no game-console class. `x_2359424_avcmdb_console` is "AV Credenza, Lectern & Console" and is not used for game consoles.

## Microsoft Xbox

See [Microsoft Xbox](<PLATFORMS/Microsoft Xbox.md>).

- SmartGlass discovery uses UDP 5050. Discovery request type `0xDD00`; response `0xDD01` includes console name, UUID and a certificate. Power-on is a different packet, `0xDD02`, and must not be sent during inventory.
- mDNS `_xboxcol._tcp` carries TXT `N` (name) and `U` (live ID). `_xboxda._tcp` is also mentioned, but it is not always advertised.
- DHCP hostname `xbox*`. DHCP vendor class `MSFT 5.0 XBOX`.
- Existing SSDP matches: manufacturer Microsoft Corporation with modelName Xbox 360 or Xbox One.

## Sony PlayStation

See [Sony PlayStation](<PLATFORMS/Sony PlayStation.md>).

- Device Discovery Protocol: UDP 987 for PS4 (version `00020020`) and UDP 9302 for PS5 (version `00030010`).
- Request: `SRCH * HTTP/1.1` followed by `device-discovery-protocol-version:<version>`, with LF line endings.
- Response status 200 means ready; 620 means standby. Headers include `host-id` (MAC), `host-name`, `host-type`, `system-version` and running-app fields.
- `WAKEUP` is a separate message that carries a user credential. Do not send it during inventory.
- Remote Play uses TCP 9295 and requires pairing. It is not needed for identification.
- DHCP vendor class `PS4` or `PS5`. DHCP hostnames `ps5-*`, `ps4-*`, `ps3`.

## Nintendo Switch

See [Nintendo](PLATFORMS/Nintendo.md).

- No always-on LAN inventory service was found for retail consoles.
- Identify by Nintendo MAC OUI. The OUI identifies Nintendo, not the console generation.
- DHCP option 55 `1,3,6,28` is recorded for Switch OLED (OUI BC:CE:25) and Switch 2 (OUI 48:F1:EB).
- A Switch may send no DHCP hostname.

## Steam and Steam Deck

See [Valve Steam](<PLATFORMS/Valve Steam.md>).

- Steam In-Home Streaming discovery uses UDP 27036.
- Every packet starts with `0xFFFFFFFFA05F4C21` little-endian (`21 4C 5F A0 FF FF FF FF`), then a length-prefixed protobuf header and body.
- Discovery is broadcast to 255.255.255.255. The status response includes hostname, OS type, MAC addresses, IP addresses, Steam version and a `steam_deck` flag.
- Valve OUI E0:31:9E.
