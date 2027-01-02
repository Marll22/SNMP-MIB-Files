# TP-Link

Kasa discovery uses UDP broadcast datagrams on port 9999 for legacy devices and ports 20002 and 20004 for newer devices.

- Legacy discovery query: `{"system":{"get_sysinfo":{}}}`. The `get_sysinfo` response includes model, name, firmware and MAC.
- Newer discovery query, hex: `02 00 00 01 00 00 00 00 00 00 00 00 46 3C B5 D3`.
- Newer devices that respond on 20002 may require TP-Link cloud credentials for control.

Home Assistant TP-Link DHCP discovery combines hostname patterns such as `hs*`, `lb*`, `k[lps]*` and `e[sp]*` with MAC prefixes. Those pairs are listed in the CSV.

Kasa Smart Plug HS105 DHCP option 55: `1,2,3,6,69`.

Source: [python-kasa discover.py](https://github.com/python-kasa/python-kasa/blob/44bf98c8c2b5fc6f2b4681348f131aa7c3c816cf/kasa/discover.py).
