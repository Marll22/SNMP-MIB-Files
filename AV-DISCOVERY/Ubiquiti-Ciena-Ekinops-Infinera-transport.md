# Ubiquiti, Ciena, Ekinops, Infinera, Andrew, and ADVA transport

SNMP identification notes for ServiceNow Discovery. MIB modules named below are already stored in this repository. Numeric OIDs come from those modules or from the cited LibreNMS detection and discovery files.

## Ubiquiti AirFiber, AirFiber 60, AirFiber LTU, and AirOS

- PEN: 41112, Ubiquiti Networks. AirFiber detection also matches sysObjectID `1.3.6.1.4.1.10002.1`, which is the Frogfoot/UCD enterprise root stored in `FROGFOOT-RESOURCES-MIB`, not PEN 41112.
- AirFiber sysObjectID: LibreNMS matches `.1.3.6.1.4.1.10002.1` with sysDescr `Linux`, then requires `fwVersion.1` to be present.
- AirFiber model OID: LibreNMS reads `IEEE802dot11-MIB::dot11manufacturerProductName.5`, numeric `1.2.840.10036.1.1.1.9.5`.
- AirFiber firmware OID: `fwVersion` column `1.3.6.1.4.1.41112.1.3.2.1.40`. LibreNMS reads instance `.1`.
- AirFiber serial OID: not defined in `UBNT-AirFIBER-MIB`.
- AirFiber 60: LibreNMS matches sysObjectID `.1.3.6.1.4.1.10002.1` or `.1.3.6.1.4.1.41112`, then requires `af60FirmwareVersion.1`. Model `af60DevModel` `1.3.6.1.4.1.41112.1.11.1.2.2`. Firmware `af60FirmwareVersion` `1.3.6.1.4.1.41112.1.11.1.2.4`. MAC `af60Mac` `1.3.6.1.4.1.41112.1.11.1.2.1`. The stored `UBNT-MIB` revision 20140227 does not define `uiAF60`. The numeric parent `1.3.6.1.4.1.41112.1.11` is the LibreNMS `af60Role` OID parent. Newer AF60 firmware may stop returning a useful sysObjectID, so classify on the AF60 model and firmware objects.
- AirFiber LTU: LibreNMS matches the net-snmp sysObjectID `1.3.6.1.4.1.8072.3.2.10` with sysDescr `Linux`, then requires `afLTUFirmwareVersion.0`. Do not classify LTU on PEN 8072 alone. Model `afLTUDevModel` `1.3.6.1.4.1.41112.1.10.1.3.2`. Firmware `afLTUFirmwareVersion` `1.3.6.1.4.1.41112.1.10.1.3.4`.
- AirOS: LibreNMS matches sysObjectID `.1.3.6.1.4.1.10002.1` or `.1.3.6.1.4.1.41112.1.4` with sysDescr `Linux`, and excludes a successful AF60 role read.
- Notes: Repository stores `U/Ubiquiti/UBNT-AIRFIBER-MIB.mib`, `UI-AF60-MIB.mib`, `UI-AF60-MIB-REV1.mib`, `UBNT-AFLTU-MIB.mib`, and `UBNT-AIRMAX-MIB.mib`. `UI-AF60-MIB` imports `uiAF60` from a newer `UBNT-MIB` than the 2014 file stored here, so `snmptranslate` did not resolve AF60 names against the stored root.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/airos-af.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/airos-af60.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/airos-af-ltu.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/airos.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/airos-af.yaml

## Ciena Waveserver and 6500 RLS

- PEN: 1271, Ciena Corporation.
- Waveserver sysObjectID: LibreNMS matches `1.3.6.1.4.1.1271.3`.
- Waveserver model OID: `cwsChassisChassisidentificationModel` column `1.3.6.1.4.1.1271.3.4.6.3.1.2`. LibreNMS hardware discovery reads `cwsChassisChassisidentificationDescription.0` `1.3.6.1.4.1.1271.3.4.6.3.1.3.0`.
- Waveserver firmware OID: `cwsSoftwareStatusActiveVersion` column `1.3.6.1.4.1.1271.3.4.14.3.1.5`. LibreNMS reads instance `.0`.
- Waveserver serial OID: LibreNMS Waveserver discovery does not name a private serial object. Probe ENTITY-MIB `entPhysicalSerialNum` `1.3.6.1.2.1.47.1.1.1.1.11` when the chassis populates it.
- 6500 RLS sysObjectID: LibreNMS matches `1.3.6.1.4.1.1271.1.2.12`.
- 6500 RLS firmware OID: LibreNMS reads `CIENA-PRO-SOFTWARE-MIB::cienaProSoftwareRunningVersion.0`. `snmptranslate` resolved that instance as `1.3.6.1.4.1.1271.30.2.1.13.0` after loading the LibreNMS `CIENA-SMI`, which defines `cienaPro` as `{ ciena 30 }`. The stored `CIENA-SMI` still omits that parent arc, so the committed Ciena files were not changed.
- Ciena SAOS sysObjectID: LibreNMS matches `1.3.6.1.4.1.562.68.11` or a sysDescr containing `Version saos-`. PEN 562 is the former Nortel enterprise number used by SAOS, not PEN 1271.
- Notes: Waveserver, RLS, and SAOS modules are already stored under `C/Ciena`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/ciena-waveserver.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/ciena-waveserver.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/ciena-rls.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/ciena-rls.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/ciena-saos.yaml

## Ekinops 360

- PEN: 20044, Ekinops SAS.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.20044`.
- Model OID: `mgnt2RinvHwPlatform` `1.3.6.1.4.1.20044.7.6.1`. The stored MIB marks this object read-write.
- Serial OID: `mgnt2RinvBackpanel` `1.3.6.1.4.1.20044.7.6.8` is the backplane inventory string. Confirm on a walk whether the platform stores the chassis serial there.
- Firmware OID: `mgnt2RinvSoftwarePackage` `1.3.6.1.4.1.20044.7.6.2`.
- Other useful OIDs: slot status `mgnt2SlotStatus` `1.3.6.1.4.1.20044.7.1.2.1.1.10`.
- Notes: `EKINOPS-MGNT2-MIB` is already stored under `E/Ekinops`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/ekinops.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/ekinops.yaml
- Source: OID/E/Ekinops/OIDS.csv

## Infinera, Groove, XTM, and Coriant TNMS

- Infinera DTN PEN: 21296. Chassis serial `chassisInstalledSerialNumber` `1.3.6.1.4.1.21296.2.2.2.1.13.1.1.5`.
- Groove sysObjectID: LibreNMS matches `1.3.6.1.4.1.42229.1.2`. A second rule matches net-snmp sysObjectID `1.3.6.1.4.1.8072.3.2.10` only when `softwareloadSwloadProduct.1` contains `Groove`. Product object `1.3.6.1.4.1.42229.1.2.9.2.1.1.5`. PEN 42229 is IANA Nokia, formerly Coriant R&D GmbH.
- Infinera PON sysObjectID: LibreNMS matches regex `^.1.3.6.1.4.1.42229$`.
- Infinera PON firmware OID: LibreNMS reads `1.3.6.1.4.1.42229.1801.3.4.0`. PON discovery does not name a serial object.
- XTM sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.8708`. IANA currently lists 8708 as Nokia, formerly Lumentis AB. LibreNMS labels the OS Infinera XTM.
- XTM model OID: LibreNMS hardware discovery reads `invPhysDescr.100000000` `1.3.6.1.4.1.8708.2.3.2.1.1.1.2.100000000`.
- XTM serial OID: `invPhysSerialNum` column `1.3.6.1.4.1.8708.2.3.2.1.1.1.11`.
- XTM firmware OID: `sysNodeVersion` `1.3.6.1.4.1.8708.2.2.2.2.14`. LibreNMS reads instance `.0`.
- Coriant TNMS sysObjectID: LibreNMS matches `1.3.6.1.4.1.42229.6.22`.
- Notes: Infinera, LUM, Groove, and TNMS modules are already stored under `I/Infinera`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/infinera-groove.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/infinera-xtm.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/infinera-pon.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/coriant.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/infinera-xtm.yaml

## Andrew Wireless Systems AIMOS

- PEN: 6408. IANA lists 6408 as Mikom GmbH. The stored AIMOS module uses that enterprise root for Andrew in-building RF systems.
- Serial OID: master serial `aimosMasterSerialNo` column `1.3.6.1.4.1.6408.201.3.5.2.1.5`. Subrack serial `aimosSubRackSerialNo` `1.3.6.1.4.1.6408.201.3.5.3.1.5`. Remote serial `aimosRemoteSerialNo` `1.3.6.1.4.1.6408.201.3.5.4.1.5`.
- sysObjectID: not published in the sources checked.
- Notes: AIMOS modules and `OID/A/Andrew Wireless Systems/OIDS.csv` are already stored. No LibreNMS OS detection file named andrew was found.
- Source: OID/A/Andrew Wireless Systems/OIDS.csv

## ADVA FSP 3000 and AOS

- PEN: 2544, ADVA AG Optical Networking. IANA also lists 1671 as ADVA Optical Networking Ltd.
- FSP 3000 ALM sysObjectID: LibreNMS matches `1.3.6.1.4.1.2544.1.14` and labels the OS Adtran ALM.
- ALM model OID: `inventoryType` `1.3.6.1.4.1.2544.1.14.2.1.9`. LibreNMS reads instance `.0`.
- ALM serial OID: `serialNumber` `1.3.6.1.4.1.2544.1.14.2.1.5`. LibreNMS reads instance `.0`.
- ALM firmware OID: `firmwarePackageRev` `1.3.6.1.4.1.2544.1.14.2.1.2`. LibreNMS reads instance `.0`.
- AOS sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.2544.1.20.2`.
- AOS serial OID: LibreNMS reads ENTITY-MIB `entPhysicalSerialNum.1` `1.3.6.1.2.1.47.1.1.1.1.11.1`.
- AOS hardware OID: LibreNMS reads `entPhysicalName.1` and `entPhysicalHardwareRev.1`.
- AOS version OID: LibreNMS reads `1.3.6.1.2.1.16.19.2.0`, the RMON `probeSoftwareRev` object.
- FSP R7 serial OID: `neDatabaseSerialNumber` `1.3.6.1.4.1.2544.1.11.2.2.1.17`.
- Notes: ADVA modules are already stored under `A/ADVA`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/adva-alm.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/adva-alm.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/adva-aos.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/adva-aos.yaml

## ServiceNow use

Classify Ubiquiti AirFiber on the AirFiber firmware object, not on sysObjectID `1.3.6.1.4.1.10002.1` alone. Classify AirFiber LTU on `afLTUFirmwareVersion`, not on the net-snmp sysObjectID. Classify Waveserver on `1.3.6.1.4.1.1271.3` and 6500 RLS on `1.3.6.1.4.1.1271.1.2.12`. Classify Ekinops on PEN 20044, Groove on `1.3.6.1.4.1.42229.1.2`, XTM on PEN 8708, and ADVA ALM on `1.3.6.1.4.1.2544.1.14`.
