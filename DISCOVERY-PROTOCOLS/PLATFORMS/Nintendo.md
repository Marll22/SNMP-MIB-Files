# Nintendo

Retail Nintendo Switch consoles have no known always-on LAN inventory service. Identification is mainly by MAC address and DHCP fingerprint.

- Nintendo OUIs are listed in the CSV. An OUI identifies Nintendo, not the generation, and can belong to older hardware or accessories.
- OpenWrt ufp records DHCP option 55 `1,3,6,28` for Switch OLED (OUI BC:CE:25) and Switch 2 (OUI 48:F1:EB).
- OpenWrt users reported that a Switch appears in DHCP leases without a hostname.
- Older Fingerbank option 55 lists: GameCube `3,6,26,28,58,59`; Wii `1,3,6,12,15,28,33,58,59`.

Sources: [OpenWrt ufp Nintendo data](https://git.openwrt.org/project/ufp/plain/data/nintendo.json), [OpenWrt forum](https://forum.openwrt.org/t/active-dhcp-leases-shows-nintendo-switch-with-instead-of-hostname/71867).
