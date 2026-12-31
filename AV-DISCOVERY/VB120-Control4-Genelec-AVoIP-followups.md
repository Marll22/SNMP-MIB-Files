# VB120 probe SNMP, Control4 Composer communities, Genelec Smart IP API port, and AV-over-IP SNMP rechecks

SNMP identification notes for ServiceNow Discovery. Pull request #14 head `e28abec0` was current before this commit. This commit does not change PR #14 files, Bridge Technologies MIB files, Deva OID files, Ross MIB or OID files, or `OID/README.md`.

## Bridge Technologies VB120 and VB120D

- PEN: 24562.
- The VB1-series Probe User's Manual for software release v5.6, revision 827609b dated 2020-09-21, says the probe SNMP community string can be changed. Trap destinations 1 to 3 receive SNMP traps. Setting a destination to `0.0.0.0` disables SNMP trap transmission.
- The same manual says Enable SNMP defaults to on. If SNMP is disabled, no MIB is available on port 161, and SNMP traps are still sent on port 162.
- The fetched v5.6 text does not print a factory community name. Do not treat a search-engine summary that says the default community is `public` as a manual statement.
- The VB1xx GigE Probe User's Manual for software release v7.0, dated March 2026 and valid for the VB120, repeats that the community string can be changed. It says setting all three trap destinations to `0.0.0.0` disables SNMP trap transmission and also disables storing of traps accessible through SNMP queries.
- The v7.0 manual says the default user name and password are `admin` and `elvis`. That is a web login, not an SNMP community.
- Source: https://www.profiber.eu/files/produkty/monitorovacie_systemy/dohlad_digitalnej_televize/1RU_sondy/VB120/Manual/vb120-5.6.0-4.pdf
- Source: https://www.sencore.com/wp-content/uploads/2026/09/VB120D-Manual-v7.0.0.pdf

## Control4 Composer Pro SNMP defaults

- PEN: 35177.
- Composer Pro user guide revision M says the Control4 MIBs are `CONTROL4-DIRECTOR-MIB`, `CONTROL4-GLOBAL-REG`, and `CONTROL4-TEST-MIB`. Composer 2.2 installs them under `Program Files\Control4\Composer 2.2\SNMP\MIBs\`.
- The same guide says SNMP is enabled by default if controllers, IO Extenders, and touch screens have been updated to OS 2.2.
- Community strings default to Read: Public and Write: Private.
- Those MIB files were not found as a public download. The Control4 GitHub organization does not publish them.
- An earlier forum note still says OS 2.10 dropped the SNMP agent. Confirm the controller OS before expecting an SNMP response.
- Source: https://docs.control4.com/docs/product/composer-pro/dealer-user-guide/revision/M/composer-pro-user-guide-rev-m.pdf
- Source: https://www.c4forums.com/forums/topic/24838-snmp-experts/

## Genelec Smart IP API port

- The Smart IP API documentation revision 0.8.4, dated May 2024, prints default API port 9000. The sample mDNS response also shows Port 9000. Default HTTP Basic credentials in that document are `admin` / `admin`.
- A Crestron SmartIP module help page says the speaker must be accessible on port 80. That is a module setup note, not the API default printed in the Genelec API document.
- Neither document describes SNMP. No Genelec SNMP MIB was found.
- Source: https://applicationmarket.crestron.com/content/Help/Genelec/Smart_IP_API_Documentation.pdf
- Source: https://applicationmarket.crestron.com/content/Help/Genelec/Genelec_SmartIP_v1.0_Help.pdf

## WyreStorm NetworkHD, Gefen KVM over IP, Aurora IPX, and Visionary Solutions

- WyreStorm NetworkHD API v6.5, dated January 2023, describes Telnet on port 23 with user `wyrestorm` and password `networkhd`. The fetched API text does not mention SNMP. The NetworkHD Security Overview lists Telnet, Telnet over TLS, SSH, HTTP, and HTTPS. That fetched overview text does not mention SNMP.
- The Gefen Gen 2.0 KVM over IP user manual version A3 describes Syner-G and the EXT-CU-LAN controller. The fetched manual text does not mention SNMP.
- The Aurora IPX Manager user guide version 1.3.6 says third-party control uses Telnet to the IPX Server on port 6970. The fetched guide text does not mention SNMP.
- The Visionary Solutions FAQ lists web, serial/console, and API control. The E5100/D5100 user manual dated 2025-08-06 does not mention SNMP in the fetched text.
- Source: https://www.ambertech.com.au/Documents/Wyrestorm/NetworkHD_API_v6.5.pdf
- Source: https://downloads.wyrestorm.cloud/network-hd/documents/NetworkHD%20Security%20Overview.pdf
- Source: https://www.markertek.com/Attachments/Manuals/Gefen/EXT-UHDKA-LANS-TX-Manual.pdf
- Source: https://www.avsupply.co.nz/site/avsupply/files/Aurora/IPX-Manager_User%20guide.pdf
- Source: https://visionary-av.com/faq/
- Source: https://visionary-av.com/wp-content/uploads/2025/08/VISIONARY-ED5100-UserManual-250806.pdf

## Blustream PWR4IEC

- The PWR4IEC user manual says the unit acts as an SNMP agent. SNMP uses UDP ports 161 and 162. The manual lists SNMP v1, v2c, and v3.
- The manual says the read-only community is commonly set to `public` and the read-write community is commonly set to `private`. Those sentences are not labeled as factory defaults.
- Numeric OIDs were not printed.
- Source: https://www.bhphotovideo.com/lit_files/1210264.pdf

## RTI XP-3 and Savant rack hosts

- The RTI XP-3 installation and operation guide describes Ethernet for programming, control, and two-way communication. The fetched guide text does not mention SNMP.
- The Savant rack-mountable hosts deployment guide for SHR-S2 and SHR-2000, document 009-1914-03 dated February 2022, describes Ethernet and Blueprint control connections. The fetched guide text does not mention SNMP.
- Source: https://www.comm-tec.de/en-us/product/attachment/28XP3/bedienungsanleitung_rti_xp3_ba01.pdf
- Source: https://images.salsify.com/image/upload/s--Ea0kbBVK--/dmo7kuwuxvpjk9aveh78.pdf

## ServiceNow use

Classify a Bridge Technologies probe from sysObjectID `1.3.6.1.4.1.24562.10` after a walk confirms that value. Do not assume community `public` on a VB120 from a secondary summary. Use Control4 community defaults Public and Private only for OS 2.2-era agents, and confirm the live OS because a later forum note says OS 2.10 dropped the agent. Do not classify Genelec Smart IP, WyreStorm NetworkHD, Gefen Gen 2 KVM, Aurora IPX, Visionary E5100/D5100, RTI XP-3, or Savant SHR hosts as SNMP agents from the sources checked here.
