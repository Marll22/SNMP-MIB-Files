# Satcom and microwave follow-ups

SNMP identification notes for ServiceNow Discovery. Empty cells mean the checked source did not publish that value.

## SpaceBridge

- PEN: 3965, Spacebridge Networks Corporation
- Notes: MCR receiver specifications list SNMP versions 1, 2, and 3. NMS NG lists SNMP among the southbound protocols. No public SpaceBridge MIB file or numeric product OID was found.
- Source: https://spacebridge.com/wp-content/uploads/2025/12/MCR8-20251208.pdf
- Source: https://spacebridge.com/wp-content/uploads/2026/07/DS-NMSNG-20260707-R02.pdf

## CPI Satcom

- PEN: 1414, Communications & Power Industries, Satcom Division
- Notes: The IMM-SNMP datasheet says the module converts SNMP to the CPI serial protocol and that the MIB contains only objects equivalent to the serial commands for the listed HPAs. The datasheet directs readers to contact CPI. No public MIB file was found. DataMiner documents a CPI HPA SNMP connector and lists model, serial, tube model, and tube serial on the System page. Those connector labels are not numeric OIDs.
- Source: https://www.cpii.com/docs/datasheets/288/mkt412.pdf
- Source: https://docs.dataminer.services/connector/doc/CPI_HPA_SNMP.html

## Actia Telecom

- PEN: 9153, ACTIA Telecom
- Notes: The Actia Satcom download page lists amplifier brochures. The sat-nms Actia Sodielec DNT driver checked here uses a serial protocol, not SNMP. No public Actia MIB file or numeric OID was found.
- Source: https://satcom.actia.com/telechargement/
- Source: https://satservicegmbh.de/files/satnms/doc/MNC/drv-manual/device-driver-descriptions-actia-sodielec-dnt-hpa.html

## Gilat

- PEN: 7352, Gilat Satellite Networks
- Notes: DataMiner TotalNMS receives alarm traps over SNMPv2 on port 162. The connector default communities are `public` and `private`. No public Gilat MIB file or product serial OID was found.
- Source: https://github.com/SkylineCommunications/dataminer-docs-connectors/blob/main/connector/doc/Gilat_Satellite_Networks_TotalNMS.md

## Hughes Network Systems

- PEN: 18468 is listed by the NMIS enterprise list as hughes network systems. The IANA text file checked in this pass did not show that row in a plain search, so confirm the registration before using it as a classifier. Hughes LAN Systems 26 is a different registration and is already stored under `H/Hughes LAN Systems`.
- sysDescr pattern: public Shodan SNMP banners show `Hughes Network Systems Multimedia VSAT` and contact `Hughes Network Systems MMV SNMP Manager`. Those banners also show SNMP versions 1 and 3.
- Notes: HN System manuals say Vision monitors hub and remote components with SNMP and that traps are documented in the component MIB definitions. No public Hughes VSAT MIB file was found.
- Source: https://firstwave.com/snmp/
- Source: https://www.shodan.io/search?query=Hughes+Network+Systems+Multimedia+VSAT
- Source: https://manuals.plus/m/c8060a6ff409cd044bbea3e33436a5f17f06af9cd389e5a4726baace1426c67b.pdf

## TeamCast

- PEN: 34186, TEAMCAST. IANA 7523 AccessNet lists a teamcast.com contact and is a separate registration.
- Notes: Neptune and CID receiver DataMiner connectors use SNMP on port 161. The CID connector lists default communities `public` and `private`. TWISTER and VORTEX product notes say the exciters support SNMP. No public TeamCast MIB file or numeric product OID was found.
- Source: https://www.iana.org/assignments/enterprise-numbers
- Source: https://catalog.dataminer.services/details/4df838ec-470b-47c2-b9b2-89c1ed68fa52

## Comtech CDM-625 and CDM-625A

- PEN: 6247
- Notes: The CDM-625 manual names MIB files `FW-0000083*.mib`, traps `FW-0000084*.mib`, and distant-end `FW-0000165*.mib`. Default communities are read `public`, write `private`, and trap `comtech`. The agent supports SNMPv1 and SNMPv2c. The CDM-625A manual names `FW-0020742*.mib` and prints SNMPv2 notification OIDs including `cdm625aUnitAlarm` `1.3.6.1.4.1.6247.80.2.0.1`. The Comtech download center is password-protected. Those MIB files were not retrieved. Stored Comtech modules remain CDM-570, CDM-570L, CDD-564, CSAT-5060, KST-2000AB, and the IP controller.
- Source: https://www.manualsdir.com/manuals/761291/comtech-ef-data-cdm-625.html?page=194
- Source: https://sky-brokers.com/wp-content/uploads/2020/10/Operations-Maintenance-Manual-Comtech-EFData-Advanced-Satellite-Modem-CDM-625A.pdf

## DragonWave

- PEN: 7262
- Serial OID: Horizon Compact Plus `hzCpUnitSerialNo` `1.3.6.1.4.1.7262.2.5.1.3.1.2`. Harmony `mwrUnitSerialNo` `1.3.6.1.4.1.7262.4.5.2.4.1.3`. Both are already indexed from the stored modules under `D/DragonWave`.
- Horizon Compact, Duo, and Quantum sysObjectIDs and serial OIDs are recorded in `AV-DISCOVERY/DragonWave-Volius-XKL-GWD-venue.md`.
- Notes: The repository already stores the DragonWave MIB set and OID index. This pass confirmed the public support article files were not needed because the modules are already present.
- Source: OID/D/DragonWave/OIDS.csv
- Source: https://mibs.librenms.org/object/dragonwave/DRAGONWAVE-HCP-MIB/hzCpUnitSerialNo/

## NEC PASOLINK

- PEN: 119, NEC Corporation
- sysObjectID: BMC Discovery records PASOLINK NEO and Pasolink-NEO-STD as `1.3.6.1.4.1.119.2.3.69`, and iPASOLINK models as `1.3.6.1.4.1.119.2.3.69.502`.
- Model OID: `ipeSysEquipmentType` `1.3.6.1.4.1.119.2.3.69.5.1.1.1.11`
- Firmware OID: `ipeSysInvSoftwareVersion` `1.3.6.1.4.1.119.2.3.69.5.1.2.1.3`
- MAC OID: `ipeSysMacAddress` `1.3.6.1.4.1.119.2.3.69.5.1.1.1.9`
- Notes: Those numeric OIDs follow the assignments in the stored `N/NEC/IPE-SYSTEM-MIB.mib`: `radioEquipment` is `{ necProductDepend 69 }`, `system5` is `{ radioEquipment 5 }`, and the inventory objects sit under `ipeSystemGroup`. `smilint -l 3` on the stored file reports unresolved types including `InterfaceIndex`. The stored file was left unchanged. `OID/N/NEC/OIDS.csv` was not edited because pull request #14 already changes that file. The IPE objects are also absent from the current NEC OID index.
- Source: N/NEC/IPE-SYSTEM-MIB.mib
- Source: https://docs.helixops.ai/bin/IT-Operations-Management/Discovery/BMC-Discovery/Configipedia/What-you-can-discover/Supported-SNMP-Devices/NEC-Corporation/

## Ericsson MINI-LINK

- PEN: 193
- sysObjectID: `ptDeviceType` `1.3.6.1.4.1.193.223.2.1` is defined as the same value as sysObjectID.
- Serial OID: `xfSdcOduSerialNumber` `1.3.6.1.4.1.193.81.3.4.3.1.10.1.8` is already indexed from the stored XF radio MIB. The MIB description says this object is the ODU serial number associated with the current calibration value.
- Notes: MINI-LINK and PT modules are already stored under `E/Ericsson`.
- Source: OID/E/Ericsson/OIDS.csv
- Source: E/Ericsson/PT-MIB.mib

## Ceragon and SIAE

- Ceragon PEN 2281. Stored `CERAGON-MIB` indexes IDU serial `gnGenCfgIDUSerialNumber` `1.3.6.1.4.1.2281.2.1.8.1.14` and ODU serial `.1.3.6.1.4.1.2281.2.1.8.1.13`. Stored CeraOS `MWRM-UNIT-MIB` indexes `genEquipUnitIDUSerialNumber` `1.3.6.1.4.1.2281.10.1.2.1` and running version `genEquipMngSwIDUVersionsRunningVersion` `1.3.6.1.4.1.2281.10.4.1.13.1.1.4`.
- SIAE PEN 3373. Stored `SIAE-UNIT-MIB` indexes `unitParentSerialNumber` `1.3.6.1.4.1.3373.1103.6.2.1.13`.
- Source: OID/C/Ceragon/OIDS.csv
- Source: OID/C/CeraOS/OIDS.csv
- Source: OID/S/SIAE Microelettronica/OIDS.csv

## Itelco recheck

The Broadcast Electronics exciter MIB downloads match the files already stored under `I/Itelco`. `ESSV700_1_0.mib` still fails `smilint -l 3`. Pull request #14 already adds `I/Itelco/ESSV700-1-0-MIB.mib`, so that file was not added here.

## ServiceNow use

Add a sysObjectID classifier only for the PASOLINK values that BMC recorded. For the other vendors in this note, classify from the enterprise PEN only after a walk confirms the private tree, and leave serial collection blank until a product OID is confirmed.
