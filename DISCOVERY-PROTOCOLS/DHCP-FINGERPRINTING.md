# DHCP fingerprinting and other passive identifiers

Passive identifiers that a DHCP server, switch or packet capture can collect without querying the device.

## DHCP options

| Option | Name | Use |
| --- | --- | --- |
| 55 | Parameter Request List | Ordered list of requested options. Fingerbank and OpenWrt ufp store this list as a device fingerprint. |
| 60 | Vendor Class Identifier | Vendor string, such as `MSFT 5.0`, `MSFT 5.0 XBOX`, `PS4`, `PS5` or `android-dhcp-<version>`. |
| 12 | Host Name | Client hostname, such as `xbox*`, `ps5-*`, `ring*` or `blink*`. |

## Examples collected

| Device | Identifier | Source |
| --- | --- | --- |
| Xbox | option 60 `MSFT 5.0 XBOX`; hostname `xbox*`; older option 55 `1,3,6,15` and `3,6` | OpenWrt ufp, Home Assistant, Fingerbank 6.8.2 |
| PlayStation 4 / 5 | option 60 `PS4` / `PS5`; hostnames `ps4-*`, `ps5-*` | OpenWrt ufp, Home Assistant |
| Nintendo Switch OLED and Switch 2 | option 55 `1,3,6,28` | OpenWrt ufp |
| Nintendo Switch | hostname often absent | OpenWrt forum |
| Ring | hostname `ring*` with known MAC prefixes; doorbell option 55 `1,3,28,6` | Home Assistant, OpenWrt ufp |
| Blink | hostname `blink*` with MAC prefixes B8:5F:98, 00:03:7F, 20:A1:71 | Home Assistant |
| Amazon Fire Stick | option 55 `1,3,6,15,26,28,51,58,59,43` | OpenWrt ufp |
| Roku Express 4K | option 55 `1,3,6,15,12` | OpenWrt ufp |
| Chromecast | option 55 `1,33,3,6,15,28,51,58,59` | OpenWrt ufp |
| Apple TV | Apple model identifiers such as `AppleTV11,1` | OpenWrt ufp |
| Axis cameras | option 60 `AXIS,Network Camera,<model>,<firmware>` | Recog |

Fingerbank's public database copy used here is version 6.8.2 from 2014, mirrored at [karottc/fingerbank](https://github.com/karottc/fingerbank). The current Fingerbank service reports millions of fingerprints, but its repository clone asked for credentials. Satori and p0f are passive fingerprinting tools; their signature databases were not copied because device-specific entries for this scope were not extracted.

## Names

- NetBIOS node status on UDP 137 returns a NetBIOS name and MAC address.
- LLMNR uses UDP 5355.

## HTTP, UPnP and TLS

- UPnP description XML fields such as `manufacturer`, `modelName`, `modelNumber`, `serialNumber` and `UDN` are covered in [SSDP-UPNP.md](SSDP-UPNP.md).
- HTTP Server headers identified by Recog include Roku, Sonos, Extron MediaLink, Crestron web server and AirTunes.
- TLS certificate subjects identified by Recog include Philips Hue (`O=Philips Hue`), Google Chromecast, Crestron Mercury and AirMedia, Extron controllers, Axis cameras and Avigilon cameras.

## MAC OUI

OUI rows are supporting evidence only. They were taken from the nmap MAC prefix list, which is derived from IEEE registrations. Added prefixes cover Ring, Blink by Amazon, Nintendo, Sony Interactive Entertainment, Roku, Tuya, Valve, Signify / Philips Lighting, Wyze, SmartThings, ecobee, LIFX, Broadlink, Nest Labs and Chamberlain.
