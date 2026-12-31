# TITAN Live, Platinum IP3, ProView 7100, Makito X4, and related SNMP notes

SNMP identification notes for ServiceNow Discovery. Pull request #14 head `37732e4f` was current before this commit. That branch updates Harris, Telos Alliance, Crystal Vision, and other files. This commit does not change those files or `OID/README.md`.

## Ateme TITAN Live

- PEN: 27338. IANA lists ATEME.
- Model OID: the stored `TITAN-MIB` defines `productName` at `1.3.6.1.4.1.27338.40.2`. The MIB description of that object is `Titan Live 4.0`.
- Firmware OID: not defined in `TITAN-MIB`. `mibVersion` `1.3.6.1.4.1.27338.40.1` is the MIB version, not the product firmware.
- Other useful OIDs: `titan` `1.3.6.1.4.1.27338.40`; alarm notification `1.3.6.1.4.1.27338.40.5.3`; alarm name `.40.5.4`; alarm description `.40.5.5`; alarm level `.40.5.9`; alarm system time `.40.5.12`.
- SNMP versions: the TITAN Live user manual version 4.1 describes SNMP community strings and traps. It does not name the SNMP version in the fetched alarm section.
- Notes: The TITAN Live user manual version 4.1 says the default read-only community is `public` and the default read/write community is `private`. Traps can be enabled at system level and sent to up to four receivers. DataMiner connector ranges before 4.0.0.x use SNMP port 161, with connector defaults `public` and `private`. Those connector defaults match the manual. Later DataMiner ranges use HTTP only. Do not use DR5000 objects under `1.3.6.1.4.1.27338.5` for TITAN Live. Do not use this MIB for DTV Innovations TITAN encoders.
- Source: https://pdfcoffee.com/titan-live-um-v41pdf-pdf-free.html
- Source: https://docs.dataminer.services/connector/doc/Ateme_Titan_Live_Technical.html
- Source: A/Ateme/TITAN-MIB.mib

## Imagine Communications Platinum IP3 Controller

- PEN: 29286. IANA lists Imagine Communications.
- Notes: The Platinum IP3 Controller manual 175-100449-00, version 1.3.3, says controller 1.3 supports SNMP for switching, parametric control, and traps. The generic MIBs are `infrastructurenetwork29286.mib`, `IP3_Controller.mib`, and `routing.mib`. Module-specific MIBs are loaded for the cards in the frame. The SNMP ID is set in the controller web UI under Configure System, Manage IP3 Controller Settings, Router Settings. The manual says not to install the Windows SNMP agent on the IP3 Controller, then later instructs the operator to enable the Windows Simple Network Management Protocol feature and configure communities in the Windows SNMP Service security tab. The trap example uses community `public`. That example is not labeled as a factory default. The manual does not print numeric OIDs. Public copies of the three generic MIB files were not retrieved. A 2020 forum post says a Platinum MX did not expose MIBs at `/mibs/`.
- Source: https://manualzz.com/doc/6976632/imagine-communications-platinum-ip3-ip3-controller-instal...
- Source: https://www.reddit.com/r/VIDEOENGINEERING/comments/hw8xb2/does_anyone_have_snmp_mibs_for_a_imagineharris/

## Imagine Communications Selenio TCIP1 and ENC2

- PEN: 29286 for Imagine Communications. Older Selenio ENC1 modules in this repository use Harris PEN 290.
- Notes: The DataMiner Selenio TCIP1 connector polls name, serial number, software version, and board temperature over SNMP. Connector defaults are get community `public` and set community `private`. Those are connector defaults. The connector page does not print numeric OIDs. The DataMiner Selenio ENC2 connector uses SNMP port 161, with connector defaults get `public` and set `public`. Device address is the slot number, range 1-14. Numeric serial OIDs were not printed. Do not apply ENC1 serial OID `1.3.6.1.4.1.290.9.3.3.21.6.3.5.1.1` to TCIP1 or ENC2 unless a walk shows that tree.
- Source: https://docs.dataminer.services/connector/doc/Imagine_Communications_Selenio_TCIP1.html
- Source: https://docs.dataminer.services/connector/doc/Imagine_Communications_Selenio_ENC2.html

## Harmonic ProView 7100

- PEN: stored Harmonic NSG9000 MIB uses 1563, IANA Harmonic Lightwaves. The ProView 7100 guides checked do not print an enterprise number. Confirm the enterprise on a walk before assigning 1563.
- Notes: The ProView 7100 Release 4.0.3 and 4.1 user guides say the unit supports up to five trap listeners. Each listener has an IP address, UDP port, community name, and description, under Administration, SNMP. The checked guide text does not print factory read or write communities, a MIB filename, or numeric OIDs. The older ProView 7000/7100 version 2.7 guide says up to five trap destinations can be set, with default SNMP timeout 20000 ms and 2 retries. The DataMiner Proview PVR7000 connector uses SNMP port 161 on ranges up to 4.2.0.x, with connector defaults get `public` and set `private`. From range 4.2.1.x that connector uses HTTP only. Those connector defaults are not labeled in the ProView 7100 user guide as factory communities.
- Source: https://www.harmonicinc.com/hubfs/product-docs/ProView_7100_4_0_3_UserGuide_RevA.pdf
- Source: https://manualzz.com/doc/73338832/harmonic-proview-7100-4.1-user-guide
- Source: http://affiliate.digitalglue.com/pdf/ProView7000_UserManual.pdf
- Source: https://docs.dataminer.services/connector/doc/Harmonic_Proview_PVR7000.html

## Haivision Makito X4

- PEN: 25433.
- Model OID: existing catalog value `haiHdcSysType` `1.3.6.1.4.1.25433.2.1.1.1.1.1.0`.
- Serial OID: existing catalog value `haiHdcSysSerialNumber` `1.3.6.1.4.1.25433.2.1.1.1.1.2.0`.
- Firmware OID: existing catalog value `haiHdcSysFirmwareRev` `1.3.6.1.4.1.25433.2.1.1.1.1.3.0`.
- SNMP versions: the Makito X4 Encoder User's Guide v1.4.2 says the Makito X Series uses Net-SNMP 5.7.3 and supports SNMP v1, v2c, and v3.
- Notes: The same guide lists default communities `admin` with read and write permission from the local network and local host, and `public` with read-only permission from the local network. Proprietary MIBs are `HAI-VISION-MIB.txt`, `HAI-AVT-STREAM-MIB.txt`, and `HAI-HDC-MIB.txt`. The encoder capability MIB is `HAI-MAKITO-X4-ENC-CAPS.txt`. The decoder capability MIB is `HAI-MAKITO-X4-DEC-CAPS.txt`. The guide says the MIBs download from the unit at `/usr/share/snmp/mibs/HAI-*.txt`. The Haivision documentation site returned a login page from this search host. The PDF attachment was retrieved. No public copy of the HAI MIB files was found. The identity OIDs above remain the Zabbix-documented values already in `AV-DISCOVERY/Haivision.md`.
- Source: https://doc.haivision.com/__attachments/34373715/Makito%20X4%20Encoder%20User%27s%20Guide-v1.4.2.pdf?inst-v=374153a9-7fc0-4069-aa39-73f93c331015
- Source: https://doc.haivision.com/MakitoX4Enc/1.9/supported-mibs

## Telos Alliance xNode community field

- PEN: 42463.
- Notes: The xNode Installation and User's Guide manual revision 2.0 and revision 2.2.2 say the System page has an SNMP community name field. Neither checked revision prints a factory community string. The RaBe Zabbix Livewire template uses community `public` as a template default, and its walk example uses `-c public`. That template default is not labeled as an xNode factory default. Pull request #14 now stores `T/Telos Alliance/TLS-SMI.mib` and `TLS-LIVEWIRE-MIB.mib`, so this branch does not change Telos files. The older copies under `N/Nortel` were left unchanged.
- Source: https://cdn2.hubspot.net/hubfs/319226/Axia-xNode-Manual-v2.0.pdf?t=1463770110685
- Source: https://radiorabe.github.io/rabe-zabbix/Templates/Network_devices/SNMPv2_Livewire/3.0/

## Comrex ACCESS NX

- PEN: 32690.
- Notes: The ACCESS NX Portable manual appendix for IT managers lists incoming services SSH, HTTP, TLS HTTP, firmware upload, BRIC, CrossLock, SIP, and RTP. UDP 161 is not in that list. The appendix does not mention SNMP. This does not change the existing Comrex row that says the support page does not publish a MIB.
- Source: https://www.comrex.com/wp-content/uploads/2017/04/ACCESS-NX-Manual.pdf

## Solid State Logic Live recheck

- PEN: 28174. IANA lists Solid State Logic. PEN 38064 is SSL Corp, a different registrant.
- Notes: The Live Network Options help page says the SNMP agent is configured with username, authentication, and privacy fields, and that the console exports a MIB. The page says the console reports Connectivity, Dante Primary, and Dante Secondary network status. It does not print numeric OIDs or a community string. The existing Live console row already records this help page. No public Live MIB was found in this recheck.
- Source: https://livehelp.solidstatelogic.com/Help/OptionsNetwork.html

## ServiceNow use

Classify TITAN Live from PEN 27338 and `productName` after a walk confirms subtree `1.3.6.1.4.1.27338.40`. Classify a Makito X4 with the existing Haivision identity OIDs and the X4 community defaults above. Do not invent a Platinum IP3 or ProView 7100 sysObjectID. Do not change Harris, Telos Alliance, or Crystal Vision files while pull request #14 updates them.
