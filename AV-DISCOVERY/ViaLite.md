# ViaLite

SNMP identification notes for ServiceNow Discovery. Numeric OIDs for the stored ViaLiteHD modules were confirmed with `snmptranslate`. The stored files already live under `V/Vialite/` on `main`.

## ViaLiteHD controller

- PEN: 31225, Pulse Power and Measurement Ltd.
- sysObjectID: the handbook places the chassis at `1.3.6.1.4.1.31225.1.1`. A recorded sysObjectID instance was not published.
- sysDescr pattern: not published in the sources checked
- Model OID: `productModel` `1.3.6.1.4.1.31225.1.1.1.1`
- Serial OID: `snmpSerialNumber` `1.3.6.1.4.1.31225.1.1.1.13`. Per-slot module serial column `modSN` `1.3.6.1.4.1.31225.1.1.4.1.1.6`.
- Firmware OID: `snmpSWversion` `1.3.6.1.4.1.31225.1.1.1.11`
- MAC OID: `snmpMACaddress` `1.3.6.1.4.1.31225.1.1.1.12`
- Other useful OIDs: `snmpHWrevision` `1.3.6.1.4.1.31225.1.1.1.10`; `snmpTemp` `.1.1.1.20`; `snmpVoltage` `.1.1.1.21`; `snmpPartNumber` `.1.1.1.36`; module part-number column `modPN` `1.3.6.1.4.1.31225.1.1.4.1.1.3`.
- SNMP versions: HRC-3 handbook says SNMP v1 and v2c are enabled by default. SNMP v3 is supported from HRC-3 software v1.4.0.
- Notes: The repository already stores `PPM-ORG-MIB`, `PPM-IGNIS-MIB` LAST-UPDATED `202207121300Z`, and `PPM-IGNIS-V1TRAPS-MIB`. Those stored files fail `smilint -l 3`. `snmptranslate` still resolved `snmpSerialNumber`, `snmpSWversion`, `snmpMACaddress`, `productModel`, `snmpHWrevision`, and `snmpTemp`. The vendor bundle dated 24 July 2026 contains `PPM-IGNIS-MIB` LAST-UPDATED `202607011300Z`, `PPM-ORG-MIB` LAST-UPDATED `202601271300Z`, and traps revision v1.10. Those newer files also fail `smilint -l 3` and were not substituted. Identity OIDs above are unchanged between the stored 2022 module and the 2026 module for the objects checked. This MIB is incompatible with the ViaLite Classic MIB.
- Source: https://www.vialite.com/downloads/software/
- Source: https://www.vialite.com/wp-content/uploads/2026/07/ViaLiteHD_MIBS_Bundle_01_07_26.zip
- Source: https://www.vialite.com/wp-content/uploads/2026/07/ViaLiteHD-Monitoring-Control-Module-and-Embedded-Site-Controller-HRC-3-HB-9.pdf

## Optical switch, amplifier, and splitter

- PEN: 31225
- Model OID: optical switch `oswModelNumber` `1.3.6.1.4.1.31225.1.3.1.1`; optical amplifier and lossless splitter `oaModelNumber` `1.3.6.1.4.1.31225.1.9.1.1`
- Serial OID: `oswSerialNumber` `1.3.6.1.4.1.31225.1.3.1.2`; `oaSerialNumber` `1.3.6.1.4.1.31225.1.9.1.2`
- Firmware OID: `oswFirmwareRevision` `1.3.6.1.4.1.31225.1.3.1.4`; `oaFirmwareRevision` `1.3.6.1.4.1.31225.1.9.1.4`
- Notes: Public zips `Optical-Switch-MIB-files.zip`, `Optical-Amplifier-MIB-files.zip`, and `Lossless-Splitter-MIB-files.zip` were downloaded from the ViaLite software page. `OSWMIB`, `OAMIB`, and `PPM-GLOBAL-REG` fail `smilint -l 3` because descriptors start with an uppercase letter. The files were not committed. Legacy `optical switch.mib` and `EDFA.MIB` use NSCRTV root `1.3.6.1.4.1.17409` and were not committed.
- Source: https://www.vialite.com/wp-content/uploads/2025/09/Optical-Switch-MIB-files.zip
- Source: https://www.vialite.com/wp-content/uploads/2025/09/Optical-Amplifier-MIB-files.zip
- Source: https://www.vialite.com/wp-content/uploads/2025/09/Lossless-Splitter-MIB-files.zip

## ServiceNow use

Classify a ViaLiteHD controller only after a walk confirms `1.3.6.1.4.1.31225.1.1`. Use `snmpSerialNumber` for the serial value and `snmpSWversion` for firmware. Use `productModel` to separate controller families. For the optical switch and amplifier products, use the serial and firmware OIDs above only after the matching product subtree answers.
