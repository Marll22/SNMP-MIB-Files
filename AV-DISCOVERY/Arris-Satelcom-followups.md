# Arris, General Instrument, and Satelcom follow-ups

SNMP identification notes for ServiceNow Discovery. Arris modules and the OID index are already stored under `A/Arris`.

## Arris and General Instrument

- PEN: 1166, General Instrument. IANA also lists 4115 as Arris Interactive LLC.
- BCS model OID: `identUnitModel` `1.3.6.1.4.1.1166.7.1.15`.
- BCS serial OID: `identSerialNumber` `1.3.6.1.4.1.1166.7.1.1`. Chassis number `identChassisNumber` `1.3.6.1.4.1.1166.7.1.2`.
- BCS firmware OID: `identSoftwareVersion` `1.3.6.1.4.1.1166.7.1.7`. Hardware version `identHardwareVersion` `1.3.6.1.4.1.1166.7.1.4`.
- DSR4410MD model OID: `identUnitModel` `1.3.6.1.4.1.1166.1.621.14.2`. The stored DSR identification group lists MIB version and unit model. A DSR serial object was not found in that group.
- Apex serial: power supply serial column `apexPsStatusVersionsSerialNumber` `1.3.6.1.4.1.1166.1.31.4.2.3.1.3`. QAM module serial column `apexQamModuleSerialNumber` `1.3.6.1.4.1.1166.1.31.8.2.3.1.2`.
- D5 SFP serial column: `d5SfpSerialNumber` `1.3.6.1.4.1.4115.1.8.1.13.1.1.8`.
- Source: OID/A/Arris/OIDS.csv
- Source: https://github.com/Poil/MIBs/blob/master/arris/DSR4410MD-MIB

## Satelcom

- PEN: the stored `SATELCOM-MIB` uses enterprise 397. IANA lists 397 as MegaPAC. Do not treat PEN 397 as a confirmed Satelcom registration without a device walk.
- Firmware OID: `baseVersion` `1.3.6.1.4.1.397.2.1`.
- Serial OID: not defined in the stored index.
- Source: OID/S/Satelcom/OIDS.csv

## Site Sentinel recheck

- The public file `http://www3.nautel.com/pub/SNMP_MIBs/SiteSentinel16.mib` was downloaded again on 2026-12-31. After line-ending normalization it matches the copy already stored on this branch. Pull request #14 has a different Site Sentinel 16 file, so this branch did not replace that module.
- The MIB header still says version 1.3, dated 7 June 2011. No serial object is defined.

## ServiceNow use

Classify General Instrument and Arris BCS devices on PEN 1166 and read `identSerialNumber` and `identSoftwareVersion`. Classify DSR4410MD receivers from `identUnitModel` under `1.3.6.1.4.1.1166.1.621`. Use PEN 4115 for Arris D5 SFP inventory. Confirm Satelcom enterprise identity on the device before classifying on PEN 397.
