# Kula, Masterpiece, Carbonite, AV-HS6000, XVS, and remaining robotics notes

SNMP identification notes for ServiceNow Discovery. Numeric OIDs are recorded only when a checked source published them. Pull request #14 head `90a9dd09` was current at the start of this pass. This branch does not change Ross MIB or OID files, because pull request #14 already updates those files. Vega 30 serial and MAC OIDs were already indexed from the printed MIB listing and were rechecked in this pass.

## Grass Valley Kula and Masterpiece

- PEN: 4947. IANA lists Grass Valley USA, LLC.
- The Kula user manual Status menu shows the mainframe serial number, software versions, and IP addresses. Status Monitor can send diagnostic output to a SysLog server. The checked Kula user-manual text and the Kula installation manual do not mention SNMP.
- The Masterpiece user manual Status menu shows the mainframe serial number. Status Monitor can send diagnostic output to a SysLog server. The checked Masterpiece user-manual text does not mention SNMP.
- Do not apply the Karrera licensed SNMP notes to Kula or Masterpiece until a Kula or Masterpiece source publishes that agent.
- Source: https://manualzz.com/doc/65926083/grass-valley-kula-user-manual
- Source: https://www.manualslib.com/manual/1963896/Grass-Valley-Kula.html
- Source: https://www.manualslib.com/manual/2969130/Grass-Valley-Masterpiece.html

## Ross Carbonite

- PEN: 27399. IANA lists Ross Video Limited.
- The Carbonite 15.7 user manual lists network ports FTP 21, SSH 22, DashBoard 5253, SLP 427, web server 80, and RossTalk 7788. The default frame IP address is `192.168.0.123`. The checked manual text does not mention SNMP and does not list UDP port 161.
- openGear frame SNMP remains on the existing Ross openGear row. Do not classify a Carbonite frame from the openGear serial OIDs.
- Pull request #14 already changes Ross MIB and OID files. This branch does not change those files.
- Source: https://documentation.rossvideo.com/files/Manuals/Production%20Switchers/Carbonite/Manuals/Carbonite-Manual(4802DR-110).pdf

## Panasonic AV-HS6000

- PEN: 258. Existing Panasonic rows already use this enterprise number.
- The AV-HS6000 external interface protocol uses TCP and UDP. The factory IP address is `192.168.0.5`. The factory receive port is 62000. The checked Panasonic support page lists AV-HS6000 protocol documents and lists MIB files for PTZ cameras. It does not list an AV-HS6000 MIB.
- The checked protocol documents do not mention SNMP.
- Source: https://eww.pass.panasonic.co.jp/pro-av/support/dload/hs6000_3ext/AV-HS6000%20external%20IF_protocol-E.pdf
- Source: https://eww.pass.panasonic.co.jp/pro-av/support/content/guide/EN/top.html

## Sony XVS switchers

- PEN: 122 is the Sony enterprise number already used by existing Sony rows.
- The XVS-9000 service manual table of contents lists "Setting the SNMP Function" under the ST2110 IP video interface boards. The checked table of contents does not print a community name, a MIB filename, or a numeric OID.
- Optional SNMP agent software is sold as XZS-C91SN for XVS-9000 and XZS-C81SN for XVS-7000 and XVS-8000. Those product pages describe ST2110 SNMP agent software and do not print OIDs.
- Do not classify an XVS switcher from the projector or HDCU SNMP notes.
- Source: https://www.manualslib.com/products/Sony-Xvs-9000-10747180.html
- Source: https://www.visuals.ch/shop/gb/post-production-software/1027066-sony-xzs-c91sn-st2110-snmp-agent-software-for-xvs-9000-switcher.html
- Source: https://www.visuals.ch/shop/gb/post-production-software/1027065-sony-xzs-c81sn-st2110-snmp-agent-software-for-xvs-7000-8000-switchers.html

## MediaKind RX8200

- PEN: 1773. IANA lists Tandberg Television. MediaKind has no separate IANA enterprise number in the file checked.
- The RX8000 reference guide says the IRD supports SNMP versions 2C and 3. SNMP remote control is enabled by default. The guide says to configure trap, read-write, and read-only communities as public or private to match the manager. It does not print a factory community string.
- The same guide prints base SNMP node `1.3.6.1.4.1.1773.1.3.208.2.8`. MIBs download from the unit Save/Load tab. Older zip files may use password `Stoneham`.
- Serial and firmware OIDs already recorded on the Tandberg Television row remain the identity objects from the public LibreNMS MIB zip. This pass did not change those MIB files.
- Source: https://www.mediakind.com/wp-content/uploads/2020/10/RX8200-Reference-Guide.pdf

## Robotics and replay

- Telemetrics: IANA lists 56321 as Telemetrics, Inc. IANA 1284 is Network Telemetrics Inc, a different organization. The PT-HP-S4 manual describes RS-232, RS-422, and RJ45 Ethernet. Ross documents Telemetrics robotic heads over RS-422. The checked pages do not mention SNMP. No public Telemetrics MIB was found.
- Shotoku: TR-XPTZ uses DigiPort protocol interfaces. xECI connects over TCP/IP to the TR-T computer. The checked pages do not mention SNMP. No Shotoku enterprise number was found.
- SimplyLive: the AMP support page describes TCP text commands and points to the SimplyLive Connect REST API and gRPC device plugins. The checked page does not mention SNMP. No SimplyLive enterprise number was found. Riedel Communications GmbH holds PEN 23056, already used for MediorNet.
- Source: https://www.easymanua.ls/telemetrics/pt-hp-s4/manual
- Source: https://help.rossvideo.com/acuity-device/Topics/Devices/Robo-Cam/Telemetrics.html
- Source: https://www.shotoku.co.uk/products/digiport-intelligent-protocol-adaptor/
- Source: https://www.shotoku.co.uk/wp-content/uploads/xECI.pdf
- Source: https://manuals.riedel.net/simplylive/2.2/simplylive-advanced-media-protocol-amp-support

## Vega 30 recheck

- The printed Vega 30 MIB listing still assigns `versionMacAddress` as `{ statusVersion 31 }` and `versionSerialNumber` as `{ statusVersion 32 }`. Those objects remain `1.3.6.1.4.1.6419.1.1.4.1.1.31` and `1.3.6.1.4.1.6419.1.1.4.1.1.32`.
- The SAM MIB download host `s-a-m.com` failed certificate verification in this pass. The MIB files were not committed.
- Source: https://www.manualslib.com/manual/1411242/Snell-Advanced-Media-Vega-30.html?page=261

## ServiceNow use

Do not classify Kula, Masterpiece, Carbonite, AV-HS6000, Telemetrics, Shotoku, or SimplyLive from an SNMP System OID row in this catalog. Classify an RX8200 from the existing Tandberg Television identity OIDs after a walk shows enterprise 1773. Classify an XVS switcher from SNMP only after a walk shows the installed ST2110 agent, and do not invent a serial OID that the checked sources did not print.
