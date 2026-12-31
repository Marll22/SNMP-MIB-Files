# IgniteNet, Cambium PTP 820, Spectracom, Perle, Lantronix, Opengear, UTStarcom, Plura, and Schneider

SNMP identification notes for ServiceNow Discovery. Modules named here are already stored. Pull request #14 adds `OID/U/UTStarcom/OIDS.csv`, so this branch does not add or change that index.

## IgniteNet HeliOS

- PEN: 47307, IgniteNet. IANA lists 47307 as IgniteNet.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.47307`. A published MetroLinq walk recorded sysObjectID `.1.3.6.1.4.1.47307` and an empty sysDescr.
- Model OID: `model` `1.3.6.1.4.1.47307.1.1.1`. LibreNMS reads instance `.0`. `snmptranslate` resolved `IGNITENET-MIB::model.0` to that instance.
- Firmware OID: `fwVersion` `1.3.6.1.4.1.47307.1.1.3`. LibreNMS reads instance `.0`.
- Hardware version OID: `hwVersion` `1.3.6.1.4.1.47307.1.1.2`.
- Serial OID: the stored `IGNITENET-MIB` does not define a serial object.
- Other useful OIDs: local RSSI column `mlRadioInfoRSSILocal` `1.3.6.1.4.1.47307.1.4.2.1.10`. Remote RSSI column `mlRadioInfoRSSIRemote` `1.3.6.1.4.1.47307.1.4.2.1.11`.
- Notes: `I/IgniteNet/IGNITENET-MIB.mib` and `OID/I/IgniteNet/OIDS.csv` are already stored.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/helios.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/helios.yaml
- Source: https://github.com/librenms/librenms/issues/5085

## IgniteNet FusionSwitch

- PEN: 259. IANA lists 259 as ACCTON Technology. LibreNMS labels the OS IgniteNet FusionSwitch.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.259.6.10.120`.
- Model OID: `swModelNumber` `1.3.6.1.4.1.259.6.10.120.1.1.3.1.14`. LibreNMS reads instance `.1`. `snmptranslate` resolved `ES4552BH2-MIB::swModelNumber.1` to that instance.
- Serial OID: `swSerialNumber` `1.3.6.1.4.1.259.6.10.120.1.1.3.1.10`. LibreNMS reads instance `.1`.
- Firmware OID: `swOpCodeVer` `1.3.6.1.4.1.259.6.10.120.1.1.3.1.6`. LibreNMS reads instance `.1`.
- Other useful OIDs: optical receive power column `portOpticalMonitoringInfoRxPower` `1.3.6.1.4.1.259.6.10.120.1.2.11.1.6`.
- Notes: stored module `E/Edgecore/ES4552BH2-MIB.mib`. The Edgecore OID index uses CRLF.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/fusion.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/fusion.yaml

## Cambium PTP 820 and PTP 850

- Enterprise used by the product guide and stored CeraOS modules: 2281. The stored `CERAGON-MIB` assigns `ceragon` to `{ enterprises 2281 }`. The IANA enterprise-numbers file checked in this pass lists 2281 as Giganet Ltd. Cambium Networks is IANA 17713.
- sysObjectID: Cambium PTP 820 and PTP 850 MIB Reference Guide Release 13.3 lists PTP 820 products as `1.3.6.1.4.1.2281.1.20`. Documented product values include PTP 820N 1RU `1.3.6.1.4.1.2281.1.20.1.1`, PTP 820A 1RU `.1.1.2`, PTP 820C `.2.2`, PTP 820C-HP `.2.2.8`, PTP 820S `.2.2.2`, PTP 820V `.2.4.1`, PTP 850C `.2.2.12`, PTP 850E `.2.2.10`, PTP 850CX `.2.2.16`, PTP 850EX `.2.2.15`, PTP 850GP `.1.5.1`, and PTP 850GPX `.1.5.2`.
- Serial OID: the same guide lists `genEquipInventorySerialNumber` `1.3.6.1.4.1.2281.10.1.2.10.1.1.6`. Stored `MWRM-UNIT-MIB` defines that column. `snmptranslate` resolved the column OID.
- Firmware OID: stored CeraOS module defines `genEquipMngSwIDUVersionsRunningVersion` `1.3.6.1.4.1.2281.10.4.1.13.1.1.4`. LibreNMS CeraOS discovery uses that object for Ceragon radios on the same enterprise tree.
- Other useful OIDs: receive level column `genEquipRfuStatusRxLevel` `1.3.6.1.4.1.2281.10.5.1.1.2`. Mean square error column `genEquipRadioStatusMSE` `1.3.6.1.4.1.2281.10.7.1.1.2`.
- Notes: LibreNMS CeraOS detection matches prefix `1.3.6.1.4.1.2281`. PTP 650 and PTP 670 use Cambium enterprise 17713 and are documented separately. CeraOS modules and `OID/C/CeraOS/OIDS.csv` are already stored.
- Source: https://brandcentral.cambiumnetworks.com/asset/6b271a8f-3af3-48f6-b885-c512c02a117e/PTP-820-and-PTP-850-Series-MIB-Reference-Guide.pdf
- Source: OID/C/CeraOS/OIDS.csv
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/ceraos.yaml

## Spectracom SecureSync

- PEN: 18837. IANA lists 18837 as Safran Trusted 4D Inc. Earlier product documents use the Spectracom name.
- sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.18837.3`. The SecureSync 2400 manual shows default SysObjID `1.3.6.1.4.1.18837.3.2` and says that value is editable. Micro Focus documents SecureSync as `1.3.6.1.4.1.18837.3.2` and an NTP Linux appliance as `1.3.6.1.4.1.18837`.
- Model OID: a Spectracom OID note uses sysDescr `1.3.6.1.2.1.1.1.0` as the model number.
- Serial OID: `ssSysStaSerial` `1.3.6.1.4.1.18837.3.2.2.1.16`. LibreNMS reads instance `.0`. The Spectracom note says the serial is available from software 5.2.1.
- Firmware OID: `ssSysStaVersion` `1.3.6.1.4.1.18837.3.2.2.1.11`. LibreNMS reads instance `.0`.
- Other useful OIDs: sync state `ssSysStaSyncState` `1.3.6.1.4.1.18837.3.2.2.1.5`. Values are sync(1) and nosync(2).
- SNMP versions: the manual documents SNMP enablement and says current SecureSync 2400 software requires SFTP for MIB download. MIB files are stored on the unit under `/home/spectracom/mibs`.
- Notes: Spectracom modules and `OID/S/Spectracom/OIDS.csv` are already stored. `snmptranslate` resolved the serial, version, and sync-state instances.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/orolia-securesync.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/orolia-securesync.yaml
- Source: https://assets.toyo.co.jp/files/user/img/faq/ict/pdf/SCM_SNMP_OIDinfo.pdf
- Source: https://safran-navigation-timing.com/wp-content/uploads/2026/07/SecureSync2400_UserManual_PN_2400-5000-0050_r13.1.pdf

## Perle

- PEN: 1966, Perle Systems Limited.
- sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.1966`. A second rule matches sysDescr `Perle MCR-MGT`. A published IOLAN SCS walk recorded sysObjectID `.1.3.6.1.4.1.1966.12`.
- sysDescr pattern: the same walk recorded `SCS48, 4.9.G3 (Tue Apr 18 09:37:42 EDT 2017)`.
- Model OID: LibreNMS reads MCR `chassisModelName` `1.3.6.1.4.1.1966.21.1.1.1.1.1.1.2` instance `.1`.
- Serial OID: stored `PERLE-IOLAN-SDS-MIB` defines chassis serial `adminChassisSerialNumber` `1.3.6.1.4.1.1966.12.1.1.21`. The stored MIB uses `Description` in later objects, so `snmptranslate` did not load the module. The numeric OID is taken from the stored OID index and the MIB assignment `{ adminInfo 21 }`. The SCS walk used the first Ethernet MAC as the device serial on firmware 4.9.
- Notes: Perle modules and `OID/P/Perle/OIDS.csv` are already stored. The IOLAN guide says SNMP version 3 uses a user and versions 1 and 2 use a community, and that the unit must be rebooted after those settings change.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/perle.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/perle.yaml
- Source: https://github.com/librenms/librenms/issues/9847
- Source: OID/P/Perle/OIDS.csv

## Lantronix SLC

- PEN: 244, Lantronix.
- sysObjectID: LibreNMS SLC detection matches `1.3.6.1.4.1.244.1.1`.
- Model OID: `slcSystemModel` `1.3.6.1.4.1.244.1.1.6.1`. LibreNMS reads instance `.0`. Model string `slcSystemModelString` `1.3.6.1.4.1.244.1.1.6.28`.
- Serial OID: `slcSystemSerialNo` `1.3.6.1.4.1.244.1.1.6.2`. LibreNMS reads instance `.0`.
- Firmware OID: `slcSystemFWRev` `1.3.6.1.4.1.244.1.1.6.3`. LibreNMS reads instance `.0`.
- Notes: Lantronix modules and `OID/L/Lantronix/OIDS.csv` are already stored. `snmptranslate` resolved the model, serial, and firmware instances. LibreNMS also has a Lantronix UDS rule for sysObjectID `1.3.6.1.4.1.1723.2.1`. The IANA file checked in this pass lists 1723 as Pronet GmbH, so that UDS value is recorded only as the LibreNMS match.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/lantronix-slc.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/lantronix-slc.yaml
- Source: OID/L/Lantronix/OIDS.csv

## Opengear

- PEN: 25049, Opengear Inc.
- sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.25049.1` and excludes Lighthouse `1.3.6.1.4.1.25049.1.42`. Lighthouse detection matches `1.3.6.1.4.1.25049.1.42`. Stored `OG-PRODUCTS-MIB` registers product identities under `1.3.6.1.4.1.25049.1`, including CM4001 `.1`, CM71xx `.11`, IM72xx `.61`, ACM700x `.90`, and OM22xx `.120`.
- Model OID: LibreNMS hardware discovery uses `OG-PRODUCTS-MIB` and regex `/og(?<hardware>\S+)/`.
- Serial OID: `ogSerialNumber` `1.3.6.1.4.1.25049.17.1.2`. `snmptranslate` resolved instance `.0`. Operations Manager fallback `ogOmSystemSerialNumber` `1.3.6.1.4.1.25049.10.19.1.2`.
- Firmware OID: `ogFirmwareVersion` `1.3.6.1.4.1.25049.17.1.1`. Operations Manager fallback `ogOmSystemFirmwareVersion` `1.3.6.1.4.1.25049.10.19.1.3`. Lighthouse firmware is `ogLhVersion.0`. LibreNMS records sibling `ogLhNodesTotal` as `1.3.6.1.4.1.25049.18.1.1.2.1.0`. The stored Lighthouse MIB assigns `ogLhVersion` to `{ ogLhStatus 1 }` and `ogLhNodes` to `{ ogLhStatus 2 }`, which places `ogLhVersion` at `1.3.6.1.4.1.25049.18.1.1.1`. The stored `OG-SMI-MIB` does not define `ogSpecific`, so `snmptranslate` could not load `OG-LIGHTHOUSE-MIB`.
- Notes: Opengear modules and `OID/O/Opengear/OIDS.csv` are already stored. The Opengear OID index uses CRLF.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/opengear.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/opengear.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/opengear-lighthouse.yaml
- Source: OID/O/Opengear/OIDS.csv

## UTStarcom

- PEN: 1949, UTStarcom, Inc.
- sysObjectID: stored `UTS-BBS-COMMON-MIB` registers ONU system identities `utBBSEponOnuSysId200A` `1.3.6.1.4.1.1949.1.3.10.2.100.1`, `utBBSEponOnuSysId2024` `.2`, and `utBBSEponOnuSysId2004` `.6`. BBS 4000 product identity `utBBS4000` is `1.3.6.1.4.1.1949.1.3.10.2.3`. GEPON BBS 4000 identity `utsGeponBBS4000` is `1.3.6.1.4.1.1949.1.3.10.200.6`. Cisco ANA documents AN-2000 as `1.3.6.1.4.1.1949.1.3.3`.
- Serial OID: board serial column `utsEponModuleBoardSerialNumber` `1.3.6.1.4.1.1949.1.3.10.200.6.2.1.1.1.1.23`. The MIB describes slots 1-12 as service cards, 13 as CSM A, and 14 as CSM B.
- Firmware OID: board software column `utsEponModuleBoardSwVer` `1.3.6.1.4.1.1949.1.3.10.200.6.2.1.1.1.1.12`. The MIB says the software version applies to the whole box and belongs to the GSM board.
- Notes: UTStarcom modules are already stored under `U/UTStarcom`. Pull request #14 adds the UTStarcom OID index, so this branch does not add that file. `snmptranslate` resolved the ONU identities and the board serial and software columns.
- Source: U/UTStarcom/UTS-BBS-COMMON-MIB.mib
- Source: U/UTStarcom/UTEPON4000CONF-MIB.mib
- Source: https://docstore.mik.ua/univercd/cc/td/doc/product/rtrmgmt/ana/4_0/vneref/utstar.htm

## Plura

- PEN: 22629, Plura Europe GmbH.
- sysObjectID: the TCC70XS leaflet lists OID `.1.3.6.1.4.1.22629.101` and SNMP version 1. The RUBIDIUM SNMP manual lists base OID `.1.3.6.1.4.1.22629.100`.
- Notes: both documents say the MIB file is generated by the Rubidium Config or TCC70 Config program. Default communities in the RUBIDIUM manual are read `public` and write `private`. No public MIB file was retrieved, so serial and firmware OIDs are not recorded.
- Source: https://plurainc.com/files/downloads/timing-solutions/datasheet/deTCC70XSleaflet.pdf
- Source: https://plurainc.com/files/downloads/timing-solutions/manual/eRUBSNMPmanual.pdf

## Schneider Electric

- PEN: 3833, Schneider Electric. Stored SNAP switch modules use enterprise 179. IANA lists 179 as Schneider & Koch & Co, Datensysteme GmbH.
- Model OID: PM8ECC meter model column `midModelNumber` `1.3.6.1.4.1.3833.1.7.255.15.1.4.1.1.4`.
- Serial OID: SNAP switch serial `sk602xSysSerialno` `1.3.6.1.4.1.179.2.2.1.1`. `snmptranslate` resolved instance `.0`. PM8ECC meter serial column `midSerialNumber` `1.3.6.1.4.1.3833.1.7.255.15.1.4.1.1.2`. The MIB syntax of that meter serial is INTEGER.
- sysObjectID: stored SNAP switch index registers `skSnapSwitch6020` `1.3.6.1.4.1.179.1.5`.
- Notes: Schneider Electric modules and `OID/S/Schneider Electric/OIDS.csv` are already stored. These power and switching objects are recorded because AV racks use the same SNMP inventory sources.
- Source: OID/S/Schneider Electric/OIDS.csv
- Source: S/Schneider Electric/SNAP-SWITCH-MIB.mib
- Source: S/Schneider Electric/PM8ECCMIB.mib

## ServiceNow use

Classify IgniteNet HeliOS on sysObjectID `1.3.6.1.4.1.47307` and read model and firmware from the product scalars. Classify FusionSwitch on `1.3.6.1.4.1.259.6.10.120` and read model, serial, and firmware from instance `.1`. Classify PTP 820 and PTP 850 on the documented `1.3.6.1.4.1.2281.1.20` values. Classify SecureSync on prefix `1.3.6.1.4.1.18837.3`, and do not assume the default sysObjectID if the unit was reconfigured. Classify Opengear on prefix `1.3.6.1.4.1.25049.1`, with a separate Lighthouse rule for `.1.42`.
