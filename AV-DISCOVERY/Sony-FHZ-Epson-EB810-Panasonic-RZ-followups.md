# Sony FHZ and GTZ community case, Epson EB-810E community prompt, Panasonic RZ990 SNMP recheck, Tesira port list, and Q-SYS community field

SNMP identification notes for ServiceNow Discovery. Pull request #14 head `c950b9d0` was current before this commit. This commit does not change PR #14 files, Sony MIB files, Panasonic MIB files, QSC MIB files, or `OID/README.md`.

## Sony VPL-FHZ85/FHZ80 and VPL-GTZ380

- PEN: 122.
- The VPL-FHZ85/FHZ80 help guide says SNMP must be turned on with Start SNMP Service. The default factory community setting is `Public`, with a capital P. Community names are case-sensitive in SNMP, so do not treat `Public` and `public` as the same string.
- The VPL-GTZ380 help guide says the factory default community setting is `public`, lowercase. SNMP settings apply only when Start SNMP Service is on.
- The existing VPL-XW8100 note already records factory community `public`.
- Source: https://helpguide.sony.net/vpl/fhz85/v1/en/contents/TP1000542571.html
- Source: https://helpguide.sony.net/vpl/gtz380/v1/en/contents/TP1000542510.html

## Epson EB-810E and EB-815E

- PEN: 1248.
- The EB-810E/EB-815E user's guide says SNMP is set On in Network Settings, Projector Control. If no SNMP Community Name has been set, the projector prompts for one. The community name can be up to 32 alphanumeric characters. The guide says the projector supports SNMPv1 and accepts up to two trap IP addresses.
- The fetched guide does not print a factory community named `public`. Do not copy the AMX module default `public` onto these projectors as an Epson factory setting.
- Source: https://download.epson-europe.com/pub/download/6554/epson655459eu.pdf

## Panasonic PT-RZ990

- PEN: 258.
- The PT-RZ990/RZ890/RZ790/RZ690 operating instructions fetched in this pass do not mention SNMP. Factory network defaults printed in that manual are DHCP Off and IP address `192.168.0.8`. Those are network defaults, not SNMP communities.
- Panasonic Multi Monitoring & Control Software 4.0 sends SNMP traps from the monitoring PC. The manual prints enterprise `1.3.6.1.4.1.258.1000` and specific-trap values 101 and 102. The community name is entered by the operator. That software trap path is not a projector SNMP agent.
- Source: https://eu.connect.panasonic.com/sites/default/files/media/document/2025-01/rz990_manual_en.pdf
- Source: https://eu.connect.panasonic.com/sites/default/files/media/document/2024-04/MultiMonitoring_ver.4.0_Ol_DPQP1589ZB_E_15.pdf

## Biamp Tesira port list

- The Tesira network ports and protocols article, fetched in this pass, lists SSH, Telnet, HTTPS, SIP, mDNS, RTP, and proprietary discovery ports. The fetched article does not list SNMP or UDP 161.
- Source: https://support.biamp.com/Tesira/Control/Tesira_network_ports_and_protocols

## Q-SYS Core Manager SNMP page

- The current Core Manager SNMP help page says SNMP is disabled by default on new Cores and after factory reset. The v2c community is a text string the administrator specifies. The page does not print a factory community. Xyte documentation tells operators to enter `public`; that is a monitoring-tool instruction, not a Q-SYS factory default.
- The same help page names inventory objects `invDeviceName`, `invDeviceType`, `invDeviceModel`, `invDeviceLocation`, `invDeviceStatus`, and `invDeviceStatusValue`, and snapshot objects `ssSnapshotName`, `ssSsTotalSnapshots`, `ssActiveSnapshot`, and `ssRampTimeSec`. Numeric OIDs for the snapshot objects were not printed on that page.
- Source: https://help.qsys.com/Content/Core_Manager/Core_Management/SNMP.htm

## ServiceNow use

Use Sony community `Public` only for VPL-FHZ85/FHZ80 after confirming the live string, and use `public` for VPL-XW and VPL-GTZ380. Require an operator-set community on Epson EB-810E before expecting SNMP. Do not classify PT-RZ990 or Tesira as SNMP agents from the sources checked here. Enable Q-SYS SNMP and set the community before Discovery can classify a Core.
