# Hy-Gain, XOR Media, Terayon, Harris routing, and carrier-monitor follow-ups

SNMP identification notes for ServiceNow Discovery. Numeric OIDs are recorded only when a checked source published them. Pull request #14 head `2310d395` was current at the start of this pass. That commit updates Harris MIB and OID files, including `H/Harris/HARRIS-TRANSMISSION-SMI.mib`, so this branch did not change those files. PESA and the earlier intercom, router, optical, and facility notes were already on the remote branch in `2a3f07e1`.

## Hy-Gain DCU-1

- PEN: no IANA registration named Hy-Gain or Hy-gain was found in the 2026-12-29 enterprise-numbers file.
- Notes: Grass Valley iControl lists the Hy-gain DCU-1 with plug-in `SERIAL — Hygain DCU1`, added in iControl 4.10. The fetched iControl page does not list an SNMP plug-in for that controller. The HAM-V / HAM-VX manual says the DCU-1 is controlled over RS-232 at 4800 baud, 8 data bits, no parity, 1 stop bit. The checked manual text does not mention SNMP.
- Source: https://www.manualsdir.com/manuals/795995/grass-valley-icontrol-supported-devices-v2.html?page=39
- Source: https://static.dxengineering.com/global/images/instructions/hgn-ham-vii.pdf

## XOR Media

- PEN: 41622. The IANA enterprise search lists XOR Media, Inc. The earlier SeaChange row remains under PEN 1971, SeaChange International.
- Notes: The 2019 iControl supported-device guide lists XOR Media as formerly SeaChange Broadcast Division. BML servers use plug-in `SNMP — Seachange BML`, order `IC-SNMP-011.1`. MCL codec servers use `SNMP — Seachange MCL`. The VOD server uses `SNMP — Seachange VOD`. The checked guide pages do not print a MIB filename or numeric OID. No public XOR Media MIB was found. A walk that returns enterprise 41622 should be classified as XOR Media. A walk that returns enterprise 1971 remains the SeaChange registration already recorded.
- Source: https://www.iana.org/assignments/enterprise-numbers/?q=XOR+Media
- Source: https://www.manualsdir.com/manuals/795995/grass-valley-icontrol-supported-devices-v2.html?page=84
- Source: https://device.report/m/0af677b649dd3a66e8e77b59169533bc9df794985ecb6a64a88fdb82715d256c

## Terayon CherryPicker

- PEN: 1456. IANA lists Terayon Corp.
- Other useful OIDs: a 2005 DaniWeb post prints a partial CP-7600 enterprise tree: `terayon` 1456, `videoProducts` 20, `dvsSouth` 3, `cp7600` 3, `snmpControl` 1, `communityString` 1, and `trapConfig` 2. From those printed assignments, `cp7600` is `1.3.6.1.4.1.1456.20.3.3`, `communityString` is `1.3.6.1.4.1.1456.20.3.3.1.1`, and `trapConfig` is `1.3.6.1.4.1.1456.20.3.3.1.2`. The post says the printed tree is only a small section and does not show scalar instances. No vendor manual confirming those child assignments was found, so they are recorded as a forum tree and were not indexed as vendor OIDs.
- Notes: Grass Valley iControl lists the DM6400 CherryPicker as formerly Terayon DM6400, under Motorola. The fetched iControl page describes the DM6400 and does not print a DM6400 MIB point on that page. No public Terayon CherryPicker MIB file was retrieved. Do not classify a DM6400 from Motorola cable PEN 4981 or from RiverDelta product identifiers.
- Source: https://www.iana.org/assignments/enterprise-numbers.txt
- Source: https://www.daniweb.com/programming/software-development/threads/25136/script-needed-to-check-oid-values
- Source: https://www.manualsdir.com/manuals/795995/grass-valley-icontrol-supported-devices-v2.html?page=58

## Harris IconStation, NetPlus, NetVX, and Panacea

- PEN: 290. IANA lists L3Harris Corporation. Pull request #14 already updates Harris MIB and OID files, so this branch did not change those files.
- Notes: Grass Valley iControl lists `SNMP — Harris IconStation`, order `IC-SNMP-148`, for IconStatus channel branding. NetPlus M400 uses `IC-SNMP-156`. NetVX uses `IC-SNMP-157`. Panacea uses `IC-SNMP-096`. The checked iControl pages name `readCommunity` and do not print numeric OIDs for these products. No public IconStation, NetPlus, NetVX, or Panacea MIB was found in this pass. The stored Harris transmission modules on pull request #14 cover transmitter products and were not copied here.
- Source: https://www.manualsdir.com/manuals/795995/grass-valley-icontrol-supported-devices-v2.html?page=37

## VC1800 carrier monitor

- PEN: no source checked assigned an enterprise number to the VC1800. IANA lists 15918 as the MORROW group. That registration was not used, because no checked source ties it to Morrow Technologies or the VC1800.
- Notes: Grass Valley iControl lists plug-in `SNMP — Tampa Microwave VC 1800`, order `IC-SNMP-120`, and describes the unit as formerly Tampa Microwave and later Thales Defense & Security. A 2006 product note says SNMP is optional and that the monitor can generate an SNMP alert when carrier parameters go out of specification. The checked notes do not print a MIB filename or numeric OID. The existing Tampa Microwave row covers ManPack and TerraNet terminals and does not cover this carrier monitor.
- Source: https://www.manualsdir.com/manuals/795995/grass-valley-icontrol-supported-devices-v2.html?page=81
- Source: https://www.mwrf.com/technologies/test-measurement/article/21840272/system-monitors-satellite-carriers

## Ericsson Television CE host controller

- PEN: 1773. The stored `ETV-BASE-MIB` assigns `mibEricssonTelevision` to `{ enterprises 1773 }`.
- Model OID: the existing Tandberg Television row already records `cfgProductName` `1.3.6.1.4.1.1773.1.1.1.7`.
- Serial OID: the existing row already records `cfgBoardSerialNumber` column `1.3.6.1.4.1.1773.1.1.3.1.8`.
- Firmware OID: the existing row already records `cfgSoftwareVersion` column `1.3.6.1.4.1.1773.1.1.3.1.4`.
- Notes: The 2019 iControl guide lists `SNMP — ETV CE Host Controller Card`, order `IC-SNMP-260`, and names `ETV-CONFIGURATION-MIB.mib` and `ETV-ALARMTRAP-MIB.mib`. Those modules are already stored under `T/Tandberg Television/`. The 2018 guide prints plug-in defaults poll interval 30 seconds, retries 1, timeout 3 seconds, read community `public`, and write community `public` in the ETV encoder parameter table. Those are plug-in defaults. This pass did not change the stored ETV MIB files.
- Source: https://device.report/m/9d6b22a8335d56b020b08d3978cf21dcc229cb49fd2223a2d39f24789d8dd45e.pdf
- Source: T/Tandberg Television/ETV-BASE-MIB.mib
