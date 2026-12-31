# DragonWave Horizon, Volius, XKL, GWD, cnPilot, and related venue devices

SNMP identification notes for ServiceNow Discovery. Modules named here are already stored unless noted. Pull request #14 updates the Cambium PMP MIB and Cambium OID index, and the Grandstream and Liebert OID indexes, so this branch does not change those files. Numeric OIDs below are from the stored indexes, LibreNMS discovery files, and `snmptranslate` where noted.

## DragonWave Horizon Compact, Duo, and Quantum

- PEN: 7262, DragonWave.
- Horizon Compact sysObjectID: LibreNMS matches `1.3.6.1.4.1.7262.2.2`.
- Horizon Compact serial OID: `hzOduUnitSerialNo` `1.3.6.1.4.1.7262.2.2.1.3.1.1`. LibreNMS reads instance `.0`.
- Horizon Compact model OID: `hzOduUnitAssemblylNo` `1.3.6.1.4.1.7262.2.2.1.3.1.2`.
- Horizon Compact firmware OID: `hzOduSystemOmniVersionNo` `1.3.6.1.4.1.7262.2.2.1.3.2.1`.
- Horizon Duo sysObjectID: LibreNMS matches `1.3.6.1.4.1.7262.2.3`.
- Horizon Duo serial OID: `hzIduUnitSerialNo` `1.3.6.1.4.1.7262.2.3.1.6.1.2`.
- Horizon Duo model OID: `hzIduUnitAssemblylNo` `1.3.6.1.4.1.7262.2.3.1.6.1.3`.
- Horizon Duo firmware OID: `hzIduSwInvSystemOmniVersionNo` `1.3.6.1.4.1.7262.2.3.1.6.2.1`.
- Horizon Quantum sysObjectID: LibreNMS matches `1.3.6.1.4.1.7262.2.4`.
- Horizon Quantum serial OID: `hzQtmUnitSerialNo` `1.3.6.1.4.1.7262.2.4.1.5.1.2`.
- Horizon Quantum model OID: `hzQtmUnitAssemblylNo` `1.3.6.1.4.1.7262.2.4.1.5.1.3`.
- Horizon Quantum firmware OID: `hzQtmSwInvAppOmniVersionNo` `1.3.6.1.4.1.7262.2.4.1.5.2.1`.
- Horizon Compact Plus sysObjectID: LibreNMS matches `1.3.6.1.4.1.7262.2.5`. Serial remains `hzCpUnitSerialNo` `1.3.6.1.4.1.7262.2.5.1.3.1.2`. Firmware column `hzCpSwInvOmniRelease` is `1.3.6.1.4.1.7262.2.5.1.3.2.1.1.3`. LibreNMS reads bank-A.
- Notes: The stored DragonWave modules and OID index already define these objects. Compact Plus and Harmony serials were already recorded.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/horizon-compact.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/horizon-duo.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/horizon-quantum.yaml
- Source: OID/D/DragonWave/OIDS.csv

## Volius optical receivers, amplifiers, switches, and transmitters

- PEN: 34652. IANA lists 34652 as IPF Technology Ltd. LibreNMS labels the OS Volius.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.34652`.
- Model OID: `vlsModelName` `1.3.6.1.4.1.34652.2.10.1`. LibreNMS reads instance `.0`.
- Serial OID: `vlsSerialNumber` `1.3.6.1.4.1.34652.2.10.2`. LibreNMS reads instance `.0`.
- Firmware OID: `vlsFirmwareVersion` `1.3.6.1.4.1.34652.2.10.3`. LibreNMS reads instance `.0`.
- Notes: The stored Volius modules and OID index already define these objects. `smilint -l 3` still reports revision and index-range warnings on the stored copies, so this pass did not replace those files.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/volius.yaml
- Source: OID/V/Volius/OIDS.csv

## XKL DXM optical transport

- PEN: 21150, XKL, LLC.
- sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.21150.`.
- Firmware OID: `xklSysOs` `1.3.6.1.4.1.21150.1.1.1`. LibreNMS reads instance `.0`.
- Serial OID: LibreNMS DXM discovery does not name a chassis serial object. The stored index records transport serial column `xklTransportSerialNumber` `1.3.6.1.4.1.21150.1.1.3.1.6`, power serial column `xklPowerSerialNumber` `1.3.6.1.4.1.21150.1.1.9.1.3`, and EDFA serial column `xklEDFASerialNum` `1.3.6.1.4.1.21150.1.1.17.1.15`.
- Notes: `XKL-MIB` is already stored under `X/XKL`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/dxmos.yaml
- Source: OID/X/XKL/OIDS.csv

## GWD EPON

- PEN: 10072, GW Technologies Co., Ltd.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.10072.2.20`.
- Model OID: LibreNMS hardware discovery reads `deviceHardWareVersion.1.1` `1.3.6.1.4.1.10072.2.20.1.1.1.1.1.9.1`.
- Serial OID: LibreNMS reads `boardSerialNo.1.1` `1.3.6.1.4.1.10072.2.20.1.1.2.1.1.18.1`.
- Firmware OID: LibreNMS reads `deviceSoftWareVersion.1.1` `1.3.6.1.4.1.10072.2.20.1.1.1.1.1.8.1`.
- Notes: The stored GW-EPON modules failed a clean `snmptranslate` load in this pass because of syntax errors, so the numeric OIDs are taken from the stored GWD index and the LibreNMS discovery file.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/gwd.yaml
- Source: OID/G/GWD/OIDS.csv

## Cambium cnPilot access points and routers

- PEN: 17713, Cambium Networks Limited.
- cnPilot AP sysObjectID: LibreNMS matches `1.3.6.1.4.1.17713.22`.
- cnPilot AP serial OID: `cambiumAPSerialNum` column `1.3.6.1.4.1.17713.22.1.1.1.4`. LibreNMS reads instance `.0`.
- cnPilot AP model OID: `cambiumAPModel` column `1.3.6.1.4.1.17713.22.1.1.1.5`. LibreNMS hardware discovery reads `cambiumAPHWType` column `1.3.6.1.4.1.17713.22.1.1.1.10` instance `.0`.
- cnPilot AP firmware OID: `cambiumAPSWVersion` column `1.3.6.1.4.1.17713.22.1.1.1.8`.
- cnPilot router sysDescr pattern: LibreNMS matches `cnPilot R` followed by three digits.
- cnPilot router identity: the LibreNMS cnPilot router MIB uses enterprise 41010. IANA lists 41010 as FlyingVoice Technology Ltd. That MIB names `productName` `1.3.6.1.4.1.41010.1.1.1`, `hardwareVersion` `.1.1.4`, `firmwareVersion` `.1.1.5`, and `serialNumber` `.1.1.6`. LibreNMS reads those scalars at instance `.0`, and uses `hardwareVersion` as the version object. The LibreNMS copy failed a clean `snmptranslate` load, so the MIB file was not committed.
- Notes: Pull request #14 updates the Cambium OID index, so this branch did not change that index.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/cnpilote.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/cnpilotr.yaml
- Source: OID/C/Cambium/OIDS.csv

## Vertiv ITA2 UPS and DCS

- PEN: 13400. IANA lists 13400 as Vertiv Tech Co.,Ltd., formerly Emerson Network Power Co.,Ltd.
- ITA2 sysObjectID: LibreNMS matches `1.3.6.1.4.1.13400.2.54`.
- ITA2 model OID: `identModel` `1.3.6.1.4.1.13400.2.54.1.2`. LibreNMS reads instance `.0`.
- ITA2 serial OID: LibreNMS reads `identIndex` `1.3.6.1.4.1.13400.2.54.1.3` instance `.0`. The stored index types that object as Integer32, so confirm on a walk whether the live agent returns a serial string or an index.
- DCS detection: LibreNMS matches sysObjectID `1.3.6.1.4.1.2021.250.10` only when `systemLoaction.0` `1.3.6.1.4.1.13400.3.1.1.0` exists. The stored index spells that object `systemLoaction`.
- Notes: Pull request #14 updates the Liebert OID index, so this branch did not change that index. `VERTIV-ITA2-MIB` and `DCS-MIB` are already stored under `L/Liebert`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/vertiv-ita2.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/vertiv-dcs.yaml
- Source: OID/L/Liebert/OIDS.csv

## Socomec Net Vision

- PEN: 4555, Socomec Sicon Ups.
- sysObjectID: LibreNMS matches net-snmp `1.3.6.1.4.1.8072.3.2.10` only when UPS-MIB `upsIdentAgentSoftwareVersion.0` starts with `Net Vision`.
- Model OID: LibreNMS reads `dpduIdentModel.0` `1.3.6.1.4.1.4555.2.30.1.2` or `upsIdentModel.0` `1.3.6.1.4.1.4555.1.1.1.1.1.1`.
- Serial OID: LibreNMS reads `dpduIdentSerialNumber.0` `1.3.6.1.4.1.4555.2.30.1.3` or `upsIdentSerialNumber.0`. The stored Socomec UPS index records `upsIdentUpsSerialNumber` `1.3.6.1.4.1.4555.1.1.1.1.1.4`.
- Firmware OID: LibreNMS reads `dpduIdentPDUFirmwareVersion.0` `1.3.6.1.4.1.4555.2.30.1.4` or `upsIdentAgentSoftwareVersion.0` `1.3.6.1.4.1.4555.1.1.1.1.1.3`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/netvision-rfc.yaml
- Source: OID/S/Socomec/OIDS.csv

## Exeltech transfer switch, TimeMachines TM2000A, and Icotera

- Exeltech PEN: 30320. LibreNMS detects the transfer switch when `batV.0` `1.3.6.1.4.1.30320.1.0.0.1.0` exists. The stored MIB does not define a serial object.
- TimeMachines PEN: 54414, TimeMachines Inc. LibreNMS matches sysDescr starting `Linux am335x-evm` only when `tmiNTPCount.0` `1.3.6.1.4.1.54414.1.1.1.0` exists. The stored `TMI-COMMON-SMI` does not define a serial object.
- Icotera PEN: 29865, Icotera A/S. LibreNMS matches `1.3.6.1.4.1.29865.11`. The stored Icotera modules and OID index do not define a chassis serial object. LibreNMS discovery reads transceiver DDM values.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/exeltech-xfersw.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/timemachines.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/icotera.yaml

## ZyXEL IES DSLAMs

- PEN: 890, ZyXEL Communications Corp.
- IES sysDescr pattern: LibreNMS matches sysObjectID prefix `1.3.6.1.4.1.890.` and sysDescr `IES`, excluding IES-5000 sysObjectIDs `1.3.6.1.4.1.890.1.5.13.7` and `.1.5.13.10`.
- IES firmware OID: `accessSwitchFWVersion` `1.3.6.1.4.1.890.1.5.1.1.13`. `snmptranslate` resolved instance `.0`.
- IES-5000 serial OID: LibreNMS reads `chassisSerialNumber` `1.3.6.1.4.1.890.1.5.13.5.6.2.1.3` instance `.0`.
- IES-5000 firmware OID: LibreNMS reads `slotModuleFWVersion` column `1.3.6.1.4.1.890.1.5.13.5.6.3.1.4` instances `.0.1` and `.0.6`.
- IES MSAN sysObjectID: LibreNMS matches `1.3.6.1.4.1.890.1.5.13.13`, `.15`, and `.16`.
- IES MSAN model OID: `sysProductDescr` `1.3.6.1.4.1.890.1.5.13.13.16.12.2`. `snmptranslate` resolved instance `.0`.
- IES MSAN serial OID: `sysSerialNumber` `1.3.6.1.4.1.890.1.5.13.13.16.12.5`. `snmptranslate` resolved instance `.0`.
- IES MSAN firmware OID: `sysBootupFwVersion` `1.3.6.1.4.1.890.1.5.13.13.16.1`. `snmptranslate` resolved instance `.0`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/ies5000.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/ies52xxM.yaml
- Source: OID/Z/ZyXEL/OIDS.csv

## Siklu MultiHaul, PowerDsine, and Moxa NPort

- Siklu MultiHaul sysObjectID: LibreNMS matches `1.3.6.1.4.1.31926.35`. Serial, model, and firmware use ENTITY-MIB `entPhysicalSerialNum.1`, `entPhysicalModelName.1`, and `entPhysicalSoftwareRev.1`.
- PowerDsine PEN: 7428. LibreNMS matches sysObjectID prefix `1.3.6.1.4.1.7428.1.1.1.`. Serial, model, and firmware are parsed from sysDescr regex `Unit S/N=` and `App Ver=`.
- Moxa NPort sysObjectID: LibreNMS matches `1.3.6.1.4.1.8691.2.7` or `1.3.6.1.4.1.8691.2.8`. Hardware is the whole sysDescr. LibreNMS NPort discovery does not name a serial object.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/siklu-mhtg.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/microsemipdsine.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/moxa-nport.yaml

## Ciena 6500 RLS and Infinera PON firmware

- Ciena 6500 RLS firmware OID: `snmptranslate` resolved `cienaProSoftwareRunningVersion.0` as `1.3.6.1.4.1.1271.30.2.1.13.0` after loading the LibreNMS `CIENA-SMI`, which defines `cienaPro` as `{ ciena 30 }`. The stored `CIENA-SMI` still omits that parent arc.
- Infinera PON firmware OID: LibreNMS reads `1.3.6.1.4.1.42229.1801.3.4.0`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/ciena-rls.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/infinera-pon.yaml

## QSC CXD DataPort amplifier status

- PEN: the stored QSC MIB uses 1536. IANA lists 1531 as QSC Audio Products.
- Amplifier status table: the stored index records `deviceMonitorAmpStatusTable` `1.3.6.1.4.1.1536.1.2.2.2.3`. Amp model column `asAmpID` is `1.3.6.1.4.1.1536.1.2.2.2.3.1.4`.
- Serial OID: `serialNumber` `1.3.6.1.4.1.1536.1.1.1` remains the chassis serial object. The CXD user manual shows the amplifier serial on the front-panel Amp ID screen and does not publish a separate CXD SNMP serial OID.
- Source: OID/Q/QSC/OIDS.csv
- Source: https://www.qsys.com/resource-files/productresources/dn/dpm/q_dn_dpm_managementinformationbase.mib

## Grandstream GXW sysDescr

- sysObjectID: LibreNMS matches net-snmp `1.3.6.1.4.1.8072.3.2.10` only when sysDescr starts with `Linux GXW` and a digit.
- Serial OID: LibreNMS reads `partNo.0.0`. The stored index records `partNo` as scalar `1.3.6.1.4.1.42397.1.1.1`. The GXW MIB does not define a separate serial object.
- Firmware OID: LibreNMS combines `versionCore` `1.3.6.1.4.1.42397.1.1.3.2` and `versionBase` `1.3.6.1.4.1.42397.1.1.3.3`.
- Notes: Pull request #14 updates the Grandstream OID index, so this branch did not change that index.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/grandstream-gxw.yaml

## Zixi, StreamHub, Focusrite, MOTU, Lexicon, vMix, and Quicklink

- Zixi PEN: 38369, ZiXi, LLC. The Broadcaster SNMP page documents trap OIDs under `1.3.6.1.4.1.38369.1.1.1`, including input-stream alert `1.3.6.1.4.1.38369.1.1.1.0.58`. The page says the root MIB and Broadcaster MIB are downloaded from the Broadcaster UI, and that SNMP is deprecated in later Broadcaster releases. No public MIB file or serial OID was retrieved. The older documentation URL returned HTTP 404 in this pass; the search snippet still listed those trap OIDs.
- Haivision StreamHub: StreamHub 4.4 documentation says SNMP health monitoring uses SuperDoctor on HTTPS port 8444 and must be activated by support. DataMiner monitors StreamHub through the REST API. No StreamHub private serial OID was published in the sources checked. Makito identity OIDs remain in `AV-DISCOVERY/Haivision.md`.
- Focusrite RedNet: the RedNet Control 2.4 manual describes device control and does not mention SNMP. No Focusrite PEN was found in the IANA list checked.
- MOTU AVB: MOTU documents OSC and HTTP control. No MOTU enterprise number was found in the IANA list checked.
- Lexicon PCM96: the PCM96 manual documents Ethernet control on TCP/UDP 3804 and does not mention SNMP. IANA lists 58136 as Lexicon Pharmaceuticals, which is a different organization.
- vMix: the vMix HTTP API returns state XML on port 8088. Forum posts request SNMP statistics. No vMix MIB or PEN was found.
- Quicklink TX: a 2017 product note says the TX Quad high-availability option can send SNMP alerts. No Quicklink MIB or serial OID was found.
- ClearOne recheck: `https://www.clearone.com/all-documents-zip-file` returned HTTP 404 in this pass. No CONVERGE MIB file was retrieved.
- Lightware PEN: IANA lists 66014 as Lightware Zrt. PEN 60652 is LibreNMS, not Lightware.
- Source: https://docs.zixi.com/zixi-broadcaster-zec-v17/configuring-snmp-deprecated
- Source: https://doc.haivision.com/StreamHub/4.4/monitoring-the-system-health
- Source: https://fael-downloads-prod.focusrite.com/customer/prod/s3fs-public/downloads/RedNet%20Control%202.4%20User%20Manual.pdf
- Source: https://motu.com/techsupport/technotes/avb
- Source: https://video.vmix.com/help30/DeveloperAPI.html

## ServiceNow use

Classify DragonWave Horizon radios on the sysObjectID prefixes above and read the matching serial scalar. Classify Volius on `1.3.6.1.4.1.34652` and read `vlsSerialNumber.0`. Classify cnPilot APs on `1.3.6.1.4.1.17713.22` and walk the AP serial column. Classify ZyXEL IES MSAN on the IES5206 sysObjectID values and read `sysSerialNumber.0`. Use the Ciena RLS firmware OID only after confirming the agent returns `cienaProSoftwareRunningVersion`.
