# JDSU, Infortrend, QLogic, Dot Hill, and remaining storage follow-ups

SNMP identification notes for ServiceNow Discovery. Numeric OIDs are recorded only when a checked source published them. Pull request #14 head `2310d395` was current at the start of this pass. That commit changes `OID/J/Jds/OIDS.csv` and HP MIB and OID files, so this branch did not modify those files. PESA and the earlier intercom, router, optical, and facility notes were already on the remote branch in `66772dc9`.

## JDSU and VIAVI ONMSi

- PEN: 35873. IANA lists JDS Uniphase Corporation.
- sysObjectID: `JDSU-ONMSI-MIB` defines `jdsuOnmsiProductObjectID` as the vendor identification of the managed product. The stored module places that object at `1.3.6.1.4.1.35873.5.1.1.1.1.2`. A live sysObjectID sample was not published in the sources checked.
- Firmware OID: `jdsuOnmsiOtuEntrySoftwareVersion` column `1.3.6.1.4.1.35873.5.1.1.1.3.7.1.1.1.7`.
- Serial OID: `jdsuOnmsiOtuEntrySerialNumber` column `1.3.6.1.4.1.35873.5.1.1.1.3.7.1.1.1.6`.
- Other useful OIDs: `jdsuOnmsiProductName` `1.3.6.1.4.1.35873.5.1.1.1.1.4`; `jdsuDigitalVideoTest` `1.3.6.1.4.1.35873.4` is a branch with no child objects in `JDSU-SMI-MIB`.
- SNMP versions: the ONMSi SNMP API manual uses SNMPv2c in its test procedure. The community is the ONMSi user login. The manual does not print a factory community.
- Notes: The repository already stores `J/Jds/JDSU-SMI-MIB.mib` and `J/Jds/JDSU-ONMSI-MIB.mib`. The ONMSi manual says a MIB zip is available for download and names those two modules. Pull request #14 already updates the JDSU OID index, so this branch did not change that file. The numeric OIDs above are taken from the stored MIB assignments.
- Source: J/Jds/JDSU-SMI-MIB.mib
- Source: J/Jds/JDSU-ONMSI-MIB.mib
- Source: https://www.viavisolutions.com/sites/default/files/support/ONMSi%20SNMP%20API_Ver280.pdf

## VIAVI MVP-200

- PEN: 35873 is the JDSU enterprise. The MVP-200 sources checked do not print an MVP-200 sysObjectID.
- Notes: The VIAVI MVP-200 data sheet says the probe supports SNMP trap generation and an XML API. The configuration-tool screenshot includes an SNMP column on monitoring-profile rows. Grass Valley iControl lists plug-in `SNMP — JDSU MVP-200`, order `IC-SNMP-162`. The same iControl page says the communication alarm is raised when the device does not respond to an HTTP request. DataMiner documents a serial connection for MVP-200. No public MVP-200 MIB or numeric trap OID was found. Do not classify an MVP-200 from the ONMSi product objects.
- Source: https://www.viavisolutions.com/en-us/products/discontinued/mvp-200-mpeg-video-probe-discontinued
- Source: https://www.manualsdir.com/manuals/795995/grass-valley-icontrol-supported-devices-v2.html?page=45
- Source: https://catalog.dataminer.services/details/faea4924-4c99-4356-a5ab-dfbfce1c30d5

## Infortrend RAID

- PEN: 1714. IANA lists Infortrend Technology, Inc.
- Serial OID: `serialNum` `1.3.6.1.4.1.1714.1.1.1.1.10`. The stored MIB gives SYNTAX Integer32. Secondary controller serial is `serialNumSec` `1.3.6.1.4.1.1714.1.1.1.1.17`.
- Firmware OID: `fwMajorVersion` `1.3.6.1.4.1.1714.1.1.1.1.4` and `fwMinorVersion` `.1.5`.
- Other useful OIDs: `ctlrName` `1.3.6.1.4.1.1714.1.1.1.1.11`.
- Notes: The repository already stores `I/Infortrend/IFT-SNMP-MIB.mib` and indexes those objects in `OID/I/Infortrend/OIDS.csv`. Grass Valley iControl lists SAN storage under Infortrend. No factory community was printed in the MIB header.
- Source: I/Infortrend/IFT-SNMP-MIB.mib
- Source: OID/I/Infortrend/OIDS.csv

## QLogic SANbox

- PEN: 1663. IANA lists Ancor Communications. The QLogic SMI text says most QLogic SNMP support used the Ancor enterprise number.
- sysObjectID: the SANbox 5000 series interface manual `show setup snmp` example prints `ObjectID 1.3.6.1.4.1.1663.1.1.1.1.17`. That line is an example from the manual, not a confirmed identifier for every SANbox model.
- Model OID: the SANbox SNMP reference prints Fibre Alliance `connUnitProduct` `1.3.6.1.3.94.1.6.1.7`.
- Serial OID: the same reference prints `connUnitSn` `1.3.6.1.3.94.1.6.1.8` and says it returns the chassis serial number.
- Other useful OIDs: stored `QLOGIC-MIB` defines `fcQxPortPhysOperStatus` column `1.3.6.1.4.1.1663.1.3.10.1.1.4`.
- Notes: The SANbox 5000 series manual shows SNMP enabled by default. The setup example prints read community `public`, write community `private`, and trap community `public`. The SANbox2-8c/16 manual says those read and write defaults are factory settings and that SNMP is enabled by default. The repository already stores `Q/QLogic/QLOGIC-MIB.mib`. `QLOGIC-SMI` and `QLOGIC-PRODUCTS-MIB` were not added in this pass.
- Source: https://www.manualzz.com/doc/o/izz1c/qlogic-sanbox-5000-series-interface-manual-section-13-simple-network-management-protocol-configuration-
- Source: https://manualsdump.com/en/manuals/q-logic-sanbox-sanbox2/125034/94
- Source: Q/QLogic/QLOGIC-MIB.mib

## Dot Hill and Seagate AssuredSAN

- PEN: IANA lists 2294 and 6520 as Dot Hill Systems. IANA lists 347 as Seagate Technology. The printed `dhtraps.mib` assigns `dothill` to `{ enterprises 347 }` and comments that the name was formerly Box Hill.
- sysObjectID: the AssuredSAN Storage Management Guide G222 says the system object identifier for AssuredSAN storage systems is `1.3.6.1.4.1.11.2.347`. That value is under Hewlett-Packard enterprise 11, not under 2294 or 6520. Pull request #14 already updates HP MIB and OID files, so this branch did not add an HP OID row.
- Serial OID: the guide says AssuredSAN uses Fibre Alliance MIB 2.2. The checked guide text does not print a Dot Hill serial OID.
- SNMP versions: SNMPv2c or SNMPv3. When SNMPv3 is enabled, SNMPv2c can still read MIB-II system information.
- Notes: The G222 CLI reference restore-defaults table prints SNMP disabled, trap notification `none`, read community `public`, and write community `private`. The management guide prints `dhtraps.mib` with traps `dhEventInfoTrap` `::= 1`, `dhEventWarningTrap` `::= 2`, `dhEventErrorTrap` `::= 3`, and `dhEventCriticalTrap` `::= 4` under enterprise `dothill`. The printed listing is SMIv1 and was not committed as a `.mib` file. Grass Valley iControl lists plug-in `SNMP — Dothill SAN Controller`, order `IC-SNMP-198`.
- Source: https://www.seagate.com/files/dothill-content/support/documentation/Assured_SAN_Storage_Management_Guide_G222_83_00006360_12_01_A.pdf
- Source: https://www.seagate.com/content/dam/seagate/migrated-assets/dothill-content/support/documentation/G222_CLI_83-00006922-10-01-A.pdf
- Source: https://www.manualsdir.com/manuals/795995/grass-valley-icontrol-supported-devices-v2.html?page=25

## EGT encoders

- PEN: 17535. IANA lists EGT Inc.
- Notes: A public project note says EGT Orchestra Element Manager used SNMP and custom MIB files to monitor and configure EGT MPEG encoders. The note does not print a MIB filename or numeric OID. Grass Valley iControl lists EGT under Arris. No public EGT MIB was found. Do not use Arris PEN 4115 for an EGT encoder unless a walk returns that enterprise.
- Source: https://robertweatherford.com/resume/projects/element_manager.htm
- Source: https://oid-base.com/get/1.3.6.1.4.1.17535

## Pinnacle Data Systems DS130

- PEN: 5479. IANA lists Pinnacle Data Systems Inc (PDSi). Do not use PEN 4984, which is Pinnacle Systems.
- Notes: Grass Valley iControl lists plug-in `SNMP — Pinnacle`, order `IC-SNMP-003`, for the DS130 storage system. The checked guide pages do not print a MIB filename, community, or numeric OID. No public DS130 MIB was found.
- Source: https://www.manualsdir.com/manuals/795995/grass-valley-icontrol-supported-devices-v2.html?page=65
- Source: https://oid-base.com/get/1.3.6.1.4.1.5479

## Discovery use

Classify ONMSi from `jdsuOnmsiProductObjectID` and read OTU serial `jdsuOnmsiOtuEntrySerialNumber` only after a walk returns the `1.3.6.1.4.1.35873.5.1.1` tree. Classify an Infortrend controller from `serialNum` `1.3.6.1.4.1.1714.1.1.1.1.10`. Read a SANbox chassis serial from `connUnitSn` and treat the printed ObjectID `1.3.6.1.4.1.1663.1.1.1.1.17` as a manual example until a walk confirms it. Classify AssuredSAN from the guide sysObjectID `1.3.6.1.4.1.11.2.347` only after a walk returns that value, and do not use Dot Hill PENs 2294 or 6520 as the AssuredSAN sysObjectID. Do not classify MVP-200, EGT, or DS130 from a sysObjectID that the checked sources did not print.
