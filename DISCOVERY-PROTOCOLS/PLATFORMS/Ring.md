# Ring

Ring doorbells, cameras, chimes and base stations are mostly cloud-managed. No local query that returns model or serial was collected. Use DHCP and MAC evidence.

| Identifier | Value |
| --- | --- |
| DHCP hostname and MAC | `ring*` with 0C:AE:7D, 2C:AB:33, 94:E3:6D, 9C:76:13 or 34:15:13 |
| Doorbell hostname | `RingPro-` followed by the last two MAC digits, from a community report |
| Ring Video Doorbell option 55 | `1,3,28,6`, with OUI 5C:47:5E |

Ring OUIs in the nmap prefix list include 00:B4:63, 18:7F:88, 24:2B:D6, 34:3E:A4, 54:E0:19, 5C:47:5E, 64:9A:63, 90:48:6C, 9C:76:13, AC:9F:C3, C4:DB:AD and CC:3B:FB. Prefixes registered to Ring Access, Ring Solutions, RingCube and RingBell were not included.

Ring rows are left without a `servicenow_class` because the hostname `ring*` does not distinguish a camera or doorbell from a chime or base station.

Sources: [Home Assistant Ring manifest](https://github.com/home-assistant/core/blob/6384c637bfa2230cf21ec3d17d49ab3e1d1d723e/homeassistant/components/ring/manifest.json), [Ring community hostname post](https://community-ring.sprinklr.com/conversations/ring-video-doorbell/doorbell-network-hostname/6580136251f6e6fe7869c4c5), [OpenWrt ufp Ring data](https://git.openwrt.org/project/ufp/plain/data/ring.json).
