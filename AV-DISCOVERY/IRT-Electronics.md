# IRT Electronics

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source.

## 4000-series frames and Eurocards

- PEN: 16557
- sysObjectID: product registry nodes under 1.3.6.1.4.1.16557.1 identify the card or frame type. DVS-4040 is `irtDVS4040` 1.3.6.1.4.1.16557.1.2. Product objects sit under 1.3.6.1.4.1.16557.3.
- sysDescr pattern: not published in the sources checked
- Model OID: slot inventory is provided by the frame MIB. The DVS-4040 product node is 1.3.6.1.4.1.16557.3.11.
- Serial OID: not published in the sources checked
- Firmware OID: `irtGenFpgaVersion` 1.3.6.1.4.1.16557.2.6. DVS-4040 does not define a separate firmware object in `IRT4040DVS-MIB`.
- MAC OID: not published in the sources checked
- Other useful OIDs: `irtGenInputSelected` 1.3.6.1.4.1.16557.2.3; DVS-4040 `irt4040InputsPresent` 1.3.6.1.4.1.16557.3.11.2 and `irt4040InputSelected` 1.3.6.1.4.1.16557.3.11.3.
- SNMP versions: SNMPv1
- Notes: The frame is the SNMP agent when fitted with a CDM-xxxx controller. Cards need the SMU-4000 plug-in. Official MIB zips linked from the IRT software page returned HTTP 404. The committed modules are the public oidref copies of those `.my` files. `sysName` imports were moved from `RFC1213-MIB` to `SNMPv2-MIB`, missing `DisplayString` imports were added, and trailing commas in enumerations were removed so the files pass `smilint -l 3`. Six public modules were not committed: `IRT4620DDT-MIB` has a syntax error, `IRT4624DDR-MIB` has a SEQUENCE type mismatch, `IRT4660MEM-MIB` and `IRT4760MEM-MIB` import `PhysAddress` from `RFC1213-MIB`, and `IRT4880DMM-MIB` and `IRT4880DMX-MIB` use descriptors that start with an uppercase letter. `IRT4690DDR-MIB.mib` declared module name `IRT4620DDR-MIB`, which collided with the DDR-4620 module and left the DDR-4690 objects out of the OID index. The committed copy changes that module name to `IRT4690DDR-MIB`. After that change the module passed `smilint -l 3` and compiled with pysmi. `snmptranslate` resolved `firmwareVer` to `1.3.6.1.4.1.16557.3.76.7`. `softwareVer` is `1.3.6.1.4.1.16557.3.76.8`.
- Source: https://www.irtcommunications.com/IRT/Content/Content_Software.html
- Source: https://oidref.com/static/mibdepot/irtelectronics/IRT-MIB.my.txt
- Source: https://www.irtcommunications.com/IRT/Archive/User_Manuals/4040-DVS_ib_Rev1.pdf

## ServiceNow use

Classify IRT frames from PEN 16557 and the slot product identifiers in the frame MIB. Use `irt4040InputSelected` only after a walk confirms the DVS-4040 product node is present.
