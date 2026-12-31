# DM240XR, DCH-4000P, and BNP follow-ups

SNMP identification notes for ServiceNow Discovery. Numeric OIDs are recorded only when a checked source published them, when a stored MIB assignment was resolved with snmptranslate, or when a manual printed the parent assignments and the dotted form was computed from those assignments. Pull request #14 head `3fbb5c3b` was current before this commit. The MTM400 notes were already on the remote branch in `1a47610b`.

## Comtech EF Data DM240XR

- PEN: 2591. The DM240XR manual says Radyne Corporation’s private enterprise number is 2591. IANA still lists 2591 as Radyne Corporation. Comtech EF Data rows already in this catalog use PEN 6247 for CDM-570 and CDM-625. Do not classify a DM240XR from PEN 6247.
- sysObjectID: not published in the pages checked. The manual says the SNMPv3 public context allows a host to see only the sysoid of the unit.
- Serial OID: not published as a chassis serial. `radUnitID` is described as a user-entered Tx unit identifier of up to 15 characters. The manual assigns it `{ radSNMPModNVStatus 73 }`. The printed parents are `radyne ::= { enterprises 2591 }`, `dvb3030 ::= { radyne 1 }`, and `radSNMPModNVStatus ::= { dvb3030 1 }`. Those assignments compute `1.3.6.1.4.1.2591.1.1.73`. Do not treat that object as a factory serial.
- Firmware OID: `radRevisionNumber` is described as the M&C revision number and assigned `{ radSNMPModStatus 7 }`. The printed parent `radSNMPModStatus ::= { dvb3030 2 }` computes `1.3.6.1.4.1.2591.1.2.7`.
- Other useful OIDs: `radCarrierControl` is assigned `{ radSNMPModNVStatus 1 }`, which computes `1.3.6.1.4.1.2591.1.1.1`. The printed MIB text is marked preliminary and adapted from the 3030/3030L user MIB. No standalone MIB file was retrieved, so no `.mib` file was committed.
- SNMP versions: the manual lists SNMP version choices `V1 & V2` and `V3`. The default SNMP version is `V1 & V2`. Trap version default is `V1`. Trap authorization default is `TRAPS OFF`.
- Notes: The web-browser SNMP parameter table prints read community `public` and read/write community `public`. The configuration page prints read community default `{Public}` and read/write community default `{Public}`. Grass Valley iControl lists DM240XR. The checked iControl table of contents does not print a DM240XR numeric OID.
- Source: https://www.manualsdir.com/manuals/761314/comtech-ef-data-dm240xr.html?page=62
- Source: https://www.manualsdir.com/manuals/761314/comtech-ef-data-dm240xr.html?page=95
- Source: https://www.manualsdir.com/manuals/761314/comtech-ef-data-dm240xr.html?page=108
- Source: https://www.manualsdir.com/manuals/761314/comtech-ef-data-dm240xr.html?page=110
- Source: https://www.manualsdir.com/manuals/761314/comtech-ef-data-dm240xr.html?page=148
- Source: https://www.manualsdir.com/manuals/761314/comtech-ef-data-dm240xr.html?page=150

## PBI DCH-4000P

- PEN: 1070. IANA assigns 1070 to DMH Software. The stored PBI modules place `pbi` at that enterprise. Later PBI modulators in this catalog use PEN 38295. A DCH-4000P walk should be checked before choosing 1070 or 38295.
- Serial OID: stored `PBI-MGSYSTEM-MIB` defines `serialNumber` as `{ basicInfo 2 }`. `snmptranslate` resolved that object to `1.3.6.1.4.1.1070.3.1.1.2`. The scalar instance is `.0`.
- Firmware OID: `mcuVersion` `1.3.6.1.4.1.1070.3.1.1.4`. The DCH-4000P manual says the front-panel properties page shows FPGA version and main software version. It does not print those as SNMP OIDs.
- MAC OID: `macAddress` `1.3.6.1.4.1.1070.3.1.1.5`. The manual says the MAC address is factory-set and unique.
- Model OID: `deviceType` `1.3.6.1.4.1.1070.3.1.1.13`. The stored MIB says `4000p = 4444`.
- Other useful OIDs: `snmptranslate` resolved `tunerLock` to `1.3.6.1.4.1.1070.3.1.1.104.1.1.1`. The product branch is `p4000-p5000` `1.3.6.1.4.1.1070.3.1.1.104`. Grass Valley iControl polls `tunerLock`, `tunerBER`, `asiLock`, and related names, and does not print their numeric OIDs.
- Notes: The DCH-4000P user manual says LAN control uses TCP/IP, SNMP, and HDMS. Factory default unit name is `DCH-4000P`. One manual prints factory default IP `168.192.1.21`. A later version-D manual shows IP `10.10.70.111`. The checked manual pages do not print an SNMP community default. iControl plug-in `SNMP — PBI DCH4000P Receiver`, order `IC-SNMP-240`, prints read community default `public`. That is a plug-in default. A LibreNMS pull request recorded `unitName` values that included a trailing number on some DCH-4000P units. Use `serialNumber` for the serial, and confirm a walk before parsing `unitName`.
- Source: P/PBI/PBI-MGSYSTEM-MIB.mib
- Source: P/PBI/PBI-4000P-5000P-MIB.mib
- Source: https://snr.systems/site/data-files/PBI/Manuals/DCH-4000_Series/User%20Manual%20of%20DCH-4000P_eng.pdf
- Source: https://device.report/m/0af677b649dd3a66e8e77b59169533bc9df794985ecb6a64a88fdb82715d256c

## RGB Networks / Imagine Selenio BNP

- PEN: 19601. IANA lists RGB Networks, Inc.
- Serial OID: not published as an SNMP object in the sources checked. The BNP 3.7.1 user guide says the chassis tab shows chassis serial number, and that the serial number is the same as the 100-BaseT port MAC address. That is a front-panel or GUI statement, not a published OID.
- Notes: The same guide says SNMP MIBs are available from the BNP home page, that configuration can be performed through SNMP, and that up to eight trap addresses can be set. Read and write community strings are configurable. The checked guide pages do not print the factory community values. Changing a community string requires a reboot. iControl lists `SNMP — RGB Networks Broadcast Network Processor`, order `IC-SNMP-191`. No public BNP MIB file was retrieved.
- Source: https://infiniumnet.com/PublicDocs/RGB%20Networks/BNP%20Docs/selenio_bnp_user_guide_3.7.1_20151218.pdf
- Source: https://device.report/m/0af677b649dd3a66e8e77b59169533bc9df794985ecb6a64a88fdb82715d256c

Classify a DM240XR from PEN 2591 only after a walk confirms the `dvb3030` branch. Do not use `radUnitID` as a factory serial. Classify a DCH-4000P from PEN 1070 only after a walk returns `serialNumber` or `deviceType` 4444. Do not invent a BNP serial OID from the GUI statement that the chassis serial equals the management MAC.
