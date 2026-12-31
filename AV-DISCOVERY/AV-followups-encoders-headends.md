# Encoder, IRD, and cable-headend follow-ups

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source or from a MIB already stored in this repository. Empty cells mean the source did not publish that value.

## Sumavision EMR3.0

- PEN: 32285
- Firmware OID: `softwareVersion` `1.3.6.1.4.1.32285.2.2.1.1.1.19.1.2`
- MAC OID: `macAddress` `1.3.6.1.4.1.32285.2.2.1.1.1.6.1.10`
- Other useful OIDs: hardware version `harewareVersion` `1.3.6.1.4.1.32285.2.2.1.1.1.19.1.1`. The public `EMR3-C132-MIB` places the C132 card at `emr30 5030`. C132 hardware version is `1.3.6.1.4.1.32285.2.2.1.5030.100.1.1`. C132 software version is `1.3.6.1.4.1.32285.2.2.1.5030.100.1.2`. C132 board serial `boardSN` is `1.3.6.1.4.1.32285.2.2.1.5030.100.1.6`.
- Notes: Public files were downloaded from `https://snr.systems/site/data-files/site/data-files/Sumavision/Software/EMR3.0/MIB%20files/`, including `EMR30-MIB_V1.2.mib`, `EMR3-C132-MIB.mib`, and two RAR packs of card MIBs. `EMR30-MIB` failed `smilint -l 3` because it mixes SMIv1 `ACCESS` and `mandatory` with SMIv2 imports, and `Integer32` is not imported. Card modules showed the same mixed SMIv1/SMIv2 pattern, missing imports, or syntax errors. No module was committed. The identity objects above were indexed as web-documented rows. `EMR30-MIB` does not name a chassis serial object. The EMR3.0 platform guide gives default web login `Admin` and does not print SNMP communities. A `TANTRAX-MIB` in the same pack places `vector` at enterprises 11195. IANA assigns 11195 to VECTOR sp. z o.o. That module also failed `smilint` and was not committed.
- Source: https://snr.systems/site/data-files/site/data-files/Sumavision/Software/EMR3.0/MIB%20files/
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## Sumavision TopVision

- PEN: 32285
- sysObjectID: LibreNMS records `1.3.6.1.4.1.32285.11.1.1.1.4.1` for a CC8800D-E and detects the OS by prefix `1.3.6.1.4.1.32285.11`.
- sysDescr pattern: recorded walk `CC8800D-E;hardware version:V2.2.4;software version:V2.3.0.54-C.BT;...`
- Serial OID: `1.3.6.1.4.1.32285.11.1.1.2.1.1.1.16`
- Other useful OIDs: hardware version `1.3.6.1.4.1.32285.11.1.1.2.1.1.1.18`
- Notes: LibreNMS uses the Sumavision enterprise number for TopVision CMTS discovery. No TopVision MIB file was found in this pass.
- Source: https://github.com/librenms/librenms/blob/master/includes/definitions/topvision.yaml
- Source: https://github.com/librenms/librenms/commit/38cdf31c8e0f5174fbd7ad43bc63c0e4f47b1afa

## Teleste

- PEN: 3715
- Serial OID: Luminato `hwSerialNumber` `1.3.6.1.4.1.3715.17.1.10`. Common module serial `moduleHwSerialNumber` `1.3.6.1.4.1.3715.99.2.1.2.1.7`.
- Firmware OID: Luminato `swVersion` `1.3.6.1.4.1.3715.17.1.13`
- Model OID: common `moduleName` `1.3.6.1.4.1.3715.99.2.1.1.1.2`
- Other useful OIDs: Luminato `hwVersion` `1.3.6.1.4.1.3715.17.1.12`. Root tree `headEnd` is `1.3.6.1.4.1.3715.100.20`.
- Notes: `T/Teleste/` already stores `TELESTE-ROOT-MIB`, `TELESTE-COMMON-MIB`, `TELESTE-LUMINATO-MIB`, `TELESTE-LUMINATO-MIB2`, and `SCTE-ROOT`. The LibreNMS Teleste directory lists the same four Teleste modules. The snr.systems WISI folder checked in this pass contained receiver manuals, and the Teleste modules were already in the repository.
- Source: https://github.com/librenms/librenms/tree/master/mibs/teleste

## WISI Tangram

- PEN: 7465
- sysObjectID: LibreNMS detection uses `1.3.6.1.4.1.7465` together with module name `GT01`.
- Model OID: `gtModuleName` `1.3.6.1.4.1.7465.20.2.9.1.2.1.3.1.2`
- Serial OID: `gtModuleSerNo` `1.3.6.1.4.1.7465.20.2.9.1.2.1.3.1.5`
- Firmware OID: `gtModuleFWID` `1.3.6.1.4.1.7465.20.2.9.1.2.1.3.1.4`
- Other useful OIDs: `gtModuleHWID` `1.3.6.1.4.1.7465.20.2.9.1.2.1.3.1.3`. Tangram branch `1.3.6.1.4.1.7465.20.2.9`.
- Notes: Stored modules under `W/WISI/` match the five LibreNMS WISI modules, plus older INCA modules already in the repository. Temperature, fan, and power sensors are polled from `WISI-GTSENSORS-MIB`.
- Source: https://github.com/librenms/librenms/blob/master/mibs/wisi/WISI-ROOT-MIB
- Source: https://mibs.librenms.org/vendors/wisi/

## RGB Networks

- PEN: 19601. IANA assigns 19601 to RGB Networks, Inc. PEN 49379 is RGB Spectrum and is a different manufacturer.
- SNMP versions: SEP 48 manual documents SNMP v1/v2. BNP release notes document SNMPv2 monitoring, configuration, and traps.
- Default community: SEP 48 manual says the original read and write community was `public`, and the write community can be changed to `publicw` or another string.
- Notes: The SEP 48 Element Manager launch page downloads the SNMP MIB and system configuration. BNP notes also mention Time Warner Mystro MIB support. Grass Valley iControl lists SNMP plug-ins IC-SNMP-095 for SEP 48, IC-SNMP-191 for BNP, and IC-SNMP-192 for MMC. No public RGB Networks MIB file was retrieved. Later BNP documentation is published under Imagine Communications.
- Source: https://infiniumnet.com/PublicDocs/RGB%20Networks/237416792-RGBSEP48-Install-and-Config.pdf
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## Motorola / CommScope SE-6000 and DSR

- PEN: 1166 is the General Instrument / Arris enterprise used by the stored `DSR4410MD-MIB`.
- Firmware OID: a SolarWinds note polls `1.3.6.1.4.1.1166.7.1.7.0` and reports the text `Rel_5.1-xx` from Motorola video equipment. The note does not name the product model.
- SNMP versions: SE-6000 documentation checked here describes SNMPv2 traps.
- Notes: Grass Valley iControl monitors the SE-6000, SE-4000/4010, SE-5000/5010, SE-2000, OM-1000, and SmartStream products with the Motorola DSR-4530 SNMP plug-in. Separate plug-ins exist for DSR-4530, DSR-4550, DSR-6000, and related IRDs. `A/Arris/DSR4410MD-MIB.mib` is already on `main`, and PR #14 also changes Arris files, so this branch did not modify `A/Arris` or `OID/A/Arris/OIDS.csv`. The stored DSR MIB header restricts reproduction without written permission.
- Source: https://www.manualsdir.com/manuals/795995/grass-valley-icontrol-supported-devices-v2.html?page=57
- Source: https://thwack.solarwinds.com/discussion/58762/custom-mib-poller-for-motorola-video-equipment

## SeaChange

- PEN: 1971
- Notes: Grass Valley iControl lists SNMP plug-ins for SeaChange BML servers, MCL codec servers, VOD servers, MediaServer 1200, and SPOT. No public SeaChange MIB file was found.
- Source: https://oid-base.com/get/1.3.6.1.4.1.1971
- Source: https://www.manualsdir.com/manuals/795995/grass-valley-icontrol-supported-devices-v2.html?page=84

## Kathrein

- PEN: 6437. IANA assigns 6437 to Kathrein Werke K.G.
- SNMP versions: UFW 800 lists SNMPv1, SNMPv2c, and SNMPv3.
- Notes: UFW 800 is a licensed SNMP option for UFOcompact plus with UFX 800 and for the UFO 19-inch series. The agent runs on the base unit. Standard MIBs listed are SNMPv2-MIB and the SNMPv3 USM MIB. The proprietary UFOcompact plus MIB is made available when the option is ordered. The Kathrein download center did not yield a public MIB file. DataMiner documents a separate Kathrein FSKMTS 10 connector on SNMP port 161 with communities public and private.
- Source: https://www.kathrein-ds.com/en/produkt/ufw-800/
- Source: https://docs.dataminer.services/connector/doc/Kathrein_FSKMTS_10.html

## Wellav

- Notes: DataMiner monitors Wellav UMH 160 IP over SNMP port 161. The UMH 160 IP connector lists community `public` for read and write. The UMH160R-IP connector lists read `public` and write `private`. The DMP900 datasheet lists SNMP for monitoring only. No Wellav PEN was found in the IANA enterprise file checked, and no public Wellav MIB file was retrieved.
- Source: https://catalog.dataminer.services/details/8354dbe4-6c14-49ae-aae0-2056998b659e
- Source: https://catalog.dataminer.services/details/89a1d151-ad16-416b-8442-32e63d7a5d29
- Source: https://www.wellav.com/uploadfile/attachment/4f291b35dc4ed20edb9193ab1a9e67f1.pdf

## Thomson Video Networks NetProcessor

- PEN: 38124. IANA currently assigns 38124 to Harmonic France, formerly Thomson Video Networks. The Harmonic OID index already records that enterprise root.
- SNMP versions: NetProcessor 9030/9040 release 4.0 manual documents an SNMPv2c agent.
- Notes: The manual says the MIB has three parts: MIB-II system group, Thomson Video Networks General MIB, and Thomson Video Networks NFP MIB. The agent manages SysDescr, SysObjectId, SysUpTime, SysContact, SysName, and SysLocation. Up to 10 trap receivers can be registered, and trap destinations are set through the MIB. The manual excerpt checked here does not print numeric private OIDs. `ftp.grassvalley.com/modular/MIB/` did not list files from this environment in the earlier search. No public NetProcessor MIB file was retrieved.
- Source: https://pdfcoffee.com/intrausermanualm9030-9040v40e-02-8566216e-01-pdf-free.html
- Source: https://oid-base.com/get/1.3.6.1.4.1.38124

## Scopus / Harmonic Video Network

- PEN: 4466. IANA assigns 4466 to Harmonic Video Network, formerly Tadiran Scopus.
- Default community: IRD-2900 DataMiner connector uses read `public` and write `private` on port 161.
- Other useful OIDs: IRD-2900 sensor OIDs under `1.3.6.1.4.1.4466.1.2.10` are already indexed in `OID/H/Harmonic/OIDS.csv`.
- Notes: The CODICO E-1710 manual documents SNMP configuration, a private MIB table, and agent traps. Oracle Unified Assurance lists `scopusRoot` and `SCOPUS-COMMON-NOTIFICATIONS-MIB`. GitHub code search for `SCOPUS-COMMON-NOTIFICATIONS-MIB` returned no file. The existing Harmonic catalog row for Scopus IRDs remains the identification row; this note records the encoder and IRD sources checked in this pass.
- Source: https://docs.dataminer.services/connector/doc/Scopus_Network_Technologies_IRD-2900.html
- Source: https://oid-base.com/get/1.3.6.1.4.1.4466
- Source: https://docs.oracle.com/en/industries/communications/unified-assurance/6.1/device-support/device-support-overview.html

## MediaKind

- Notes: RX8200 identity objects are already covered by the stored Tandberg Television ETV modules and the existing MediaKind catalog row. This pass did not find a newer public MediaKind MIB beyond those stored modules.
- Source: AV-DISCOVERY/Tandberg-Television.md

## Blankom DRD700

- PEN: 16744
- sysObjectID: `1.3.6.1.4.1.16744.2.45`
- sysDescr pattern: recorded walk `BDOS`
- Model OID: hardware `1.3.6.1.4.1.16744.2.45.1.1.1.0`. Recorded value `DRD700 4xDVB-S/S2 75`.
- Serial OID: `1.3.6.1.4.1.16744.2.45.1.2.13.0`. Recorded value `L300665`.
- Firmware OID: `1.3.6.1.4.1.16744.2.45.1.2.2.0`. Recorded value `3.66 (24.08.14 18:54:46)`.
- MAC OID: IF-MIB `ifPhysAddress` was present in the recorded walk.
- Notes: The DRD700 manual says the SNMP agent is built in and the MIBs download from the unit under SNMP-MIBs. AMA 299 manual says the MIB downloads from the device web page and the agent supports SNMPv2c. LibreNMS pull request 11935 included `BLANKOM-DRD700-MIB`, but reviewers reported underscore identifiers and the pull request was closed without merge. The MIB file was no longer in the published diff, and the raw fork path returned HTTP 404. The identity OIDs above were indexed from the pull request discovery and polling files.
- Source: https://www.blankom.de/assets/downloads/DRD700-Manual-EN-Rev-H_548D13500002.pdf
- Source: https://github.com/librenms/librenms/pull/11935

## Envivio

- PEN: 10613
- sysObjectID: Check_MK plugin treats a device as Envivio when sysObjectID starts with `1.3.6.1.4.1.10613`.
- Other useful OIDs: alarms `1.3.6.1.4.1.10613.1.3.1`, CPU `1.3.6.1.4.1.10613.10.1`, memory `1.3.6.1.4.1.10613.10.2`.
- Notes: The 4Sight manual says `ENVIVIO-COMMON-MIB.txt` and `ENVIVIO-4SIGHT-MIB.txt` are installed in `C:\Envivio\snmp\mibs`. Grass Valley iControl lists SNMP plug-ins for 4Caster C4 and 4Manager. The public check plugin repository did not include the MIB files. No public Envivio MIB file was retrieved.
- Source: https://git.mbirth.uk/welttv/check_mk-plugins
- Source: https://envivio.manymanuals.com/servers/4sight/user-manual-26846/69

## Elemental Technologies

- PEN: 37086
- Firmware OID: `version` `1.3.6.1.4.1.37086.7.0`
- Other useful OIDs: `serviceStatus` `1.3.6.1.4.1.37086.1.0`. Live event table `1.3.6.1.4.1.37086.5.1.1`.
- SNMP versions: AWS Elemental Live guide says use SNMPv2c.
- Default community: read `elemental_snmp`, write `elemental_snmp_write`.
- Notes: MIBs are installed on the appliance and published at `https://<server_ip>/mib/ELEMENTAL_MIB.txt` and `ELEMENTAL_LIVE_MIB.txt`. Kentik notes that some Elemental Live devices use the generic net-snmp sysObjectID `1.3.6.1.4.1.8072.3.2.10` and a Linux sysDescr, so classification needs the private version OID. No public MIB file was retrieved.
- Source: https://docs.aws.amazon.com/elemental-onprem/latest/pdf/live_api.pdf
- Source: https://github.com/kentik/snmp-profiles/blob/main/profiles/kentik_snmp/elemental/elemental-device.yml

## Televes

- PEN: 23180. IANA assigns 23180 to TELEVES S.A.
- sysObjectID: LibreNMS fourth-series detection uses `1.3.6.1.4.1.23180.2.1.1`.
- Serial OID: `serialNumber` `1.3.6.1.4.1.23180.2.1.1.2.1.6.2`
- Firmware OID: `softwareVersion` `1.3.6.1.4.1.23180.2.1.1.2.1.6.3`
- Notes: `T/TRedess/` already stores `TREDESS-FS-MIB` and `TREDESS-DVBT-MIB`. The existing TRedess catalog row covers earlier transmitters. This row records the Televes enterprise assignment used by those stored modules.
- Source: https://github.com/librenms/librenms/blob/master/mibs/tredess/TREDESS-FS-MIB

## Casa Systems

- PEN: 20858
- sysObjectID: `casa2200System` `1.3.6.1.4.1.20858.2.20`
- Other useful OIDs: registered modem count `1.3.6.1.4.1.20858.10.12.1.1.1.2`. IPQAM CPU utilization `1.3.6.1.4.1.20858.10.13.1.1.1.4`.
- Notes: Eight Casa modules are already stored under `C/Casa Systems`, including `CASA-ID-MIB` and `CASA-ENTITY-EXT-MIB`. The 2013 Casa SNMP guide says enterprise MIBs are supplied in the Casa FTP archive `casa-mibs-rel` and describes `casaHostSerialNo` in `casa-host-ext-mib`. That host MIB is not in the stored set. No newer public Casa MIB pack was retrieved.
- Source: https://mibs.observium.org/mib/CASA-ID-MIB/
- Source: https://www.scribd.com/document/508649953/SNMP-Gd-7-01-2013

## Fracarro

- PEN: 20414
- Notes: The 2024 catalogue says XDG 8S2-8T supports SNMP and GALAXIA supports SNMP and HTTP. No public Fracarro MIB file or numeric private OID was found.
- Source: https://www.satshop-heilbronn.de/mediafiles/Sonstiges/Fracarro_Catalogue.pdf

## Ikusi

- PEN: 65892. IANA assigns 65892 to Trebide (IKUSI S.L).
- Notes: TNS-101 and SNS-101 manuals say the streamer MIB downloads from Settings, SNMP, and the SNMP agent can be enabled there. The manuals do not print numeric OIDs. The Flow installation guide documents web configuration and shows module serial, hardware version, and firmware version in the web UI. The Flow guide checked here does not document SNMP. No public Ikusi MIB file was retrieved.
- Source: https://www.manualslib.com/manual/1381218/Ikusi-Tns-101.html
- Source: https://www.sciteq.com.au/wp-content/uploads/2022/06/Installation-and-Setting-Ikusi-Flow-Headend-guide_en.pdf

## Dexin

- Notes: DataMiner monitors Dexin NDS3975 over SNMP. The Dexin software download page points SNMP/NMS software at a Baidu share. The NDS399X brochure lists NMS with SNMP and TCP/IP. No Dexin Digital Technology PEN was confirmed, and no public MIB file was retrieved. IANA 34700 is Beijing Hongdexin Information Technology and was not treated as Dexin.
- Source: https://catalog.dataminer.services/details/7b718b84-fa0d-4425-8253-a99e2b252a32
- Source: https://english.dsdvb.com/news.php?act=show&classid=18&id=245&module=download

## Vecima

- PEN: 27427 and 2750. IANA assigns both to Vecima Networks. 2750 was formerly WaveCom Electronics.
- Notes: The Entra Legacy QAM Adapter datasheet lists SNMP MIBs and traps. No public Vecima MIB file was retrieved.
- Source: https://vecima.com/broadband-access/legacy-qam-adapter/
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## Scientific Atlanta / Cisco PowerVu

- PEN: 1429. IANA assigns 1429 to Scientific-Atlanta, Inc.
- sysObjectID: LibreNMS Cisco satellite receiver detection uses `1.3.6.1.4.1.1429.2.2.6.5`.
- Model OID: `boardID` `1.3.6.1.4.1.1429.2.2.5.7.2.1.1.3`
- Serial OID: `boardSerialNum` `1.3.6.1.4.1.1429.2.2.5.7.2.1.1.6`. LibreNMS discovery uses `1.3.6.1.4.1.1429.2.2.5.42.2.1.1.6.1`.
- Firmware OID: `swVersion` `1.3.6.1.4.1.1429.2.2.5.7.2.3.1.5`. LibreNMS version OID is `1.3.6.1.4.1.1429.2.2.5.1.1.1.0`.
- Other useful OIDs: hardware `1.3.6.1.4.1.1429.2.2.5.1.1.4.0`
- Notes: The D9850 datasheet lists SNMP for setup, control, and monitoring. Stored modules under `C/Cisco/` include `CISCO-DMN-DSG-ROOT-MIB`, `CISCO-DMN-DSG-ABOUT-MIB`, tuning, diagnostics, and related DSG modules. The ABOUT serial and software columns were resolved from those stored modules and added to the Scientific Atlanta OID index. Cisco community posts say later D98xx platform and feature MIBs were distributed through a Cisco file exchange that later broke. Those product MIBs were not retrieved.
- Source: https://satellitedish.com/d-9850.pdf
- Source: C/Cisco/CISCO-DMN-DSG-ABOUT-MIB.mib

## Concurrent MediaHawk

- PEN in the stored MIB: 1457. IANA currently assigns 1457 to CyberGuard Corporation. The stored `MEDIAHAWK-MIB` names `concurrentComputerCorporation` at enterprises 1457. IANA 136 is Concurrent Computer Corporation.
- Other useful OIDs: `mediaHawkVideoServer` `1.3.6.1.4.1.1457.1`. Video name `mhvsVPVideoName` `1.3.6.1.4.1.1457.1.2.1.2.1.2`.
- SNMP versions: DataMiner Mediahawk 4500 connector uses SNMPv2.
- Default community: read `public`, write `private`. Port 161.
- Notes: `M/Mediahawk/MEDIAHAWK-MIB.mib` and its OID index are already in the repository. The stored MIB does not name a chassis serial object.
- Source: https://docs.dataminer.services/connector/doc/Concurrent_Mediahawk_4500.html
- Source: M/Mediahawk/MEDIAHAWK-MIB.mib

## Triax TDX

- PEN: 41359. The Triax SNMP document says 41359 is the IANA number registered to Triax. IANA assigns 41359 to Triax AS.
- Other useful OIDs: HeadEnd `1.3.6.1.4.1.41359.1`. TDX `1.3.6.1.4.1.41359.1.4`. `tdxSystemMIB` `1.3.6.1.4.1.41359.1.4.1`. Event MIB `1.3.6.1.4.1.41359.1.2`. The SNMP document lists `triaxInputOKTrap` at `1.3.6.1.4.1.41359.1.0.17`. A printed trap example uses varbinds under `1.3.6.1.4.1.41359.1.1.2.1.1`.
- SNMP versions: support article says SNMP version 2 and read commands only.
- Default community: support article example community `TDX`.
- Notes: SNMP requires a purchased license. The support article names `TRIAX-EVENT-MIB.mib`. The historical download URL `http://www.triax.com/Helpdesk/Headends/~/media/Software/Headends/SNMP/TRIAX-EVENT-MIB.mib` returned HTTP 404. The public SNMP PDF names the MIB but does not include the MIB text. Printed OIDs were indexed. The TDX user manual prints some trap OIDs under `1.3.6.1.4.1.41359.1.1.1`, which does not match the SNMP document trap prefix.
- Source: http://www.wisat.pl/files/492090%20SNMP%20V%201%20001%20-%20Release%201.pdf
- Source: https://triax.freshdesk.com/en/support/solutions/articles/12000024505-configuring-and-using-snmp

## Promax

- PEN: 22759
- Default community: DataMiner Promax Neo connector lists read `public` and write `private`.
- Notes: PROWATCH Neo pages say the system is SNMP compatible and that PROMAX can provide MIB files. No public Promax MIB file or numeric private OID was retrieved.
- Source: https://www.promaxelectronics.com/ing/products/monitoring-systems/prowatch-neo-plus/monitoring-system/
- Source: https://catalog.dataminer.services/details/c591bff8-c52d-42d3-a861-dd24e0d9de97

## Cisco DCM

- PEN: 9
- Notes: DataMiner monitors Cisco DCM D9900, D9901, and D9902 and can add an SNMP trap destination. A Cisco community reply says the DCM SNMP MIB is proprietary. HOST-RESOURCES CPU and memory OIDs returned no such object in a published walk. No public DCM MIB file was retrieved. `CISCO-DIGITAL-MEDIA-SYSTEMS-MIB` is a different Digital Media System module.
- Source: https://docs.dataminer.services/connector/doc/CISCO_DCM.html
- Source: https://community.cisco.com/t5/other-collaboration-subjects/dcm-9900-snmp-monitoring/td-p/2098225

## Harmonic ProStream

- PEN: 1563
- Other useful OIDs: an OpenNMS post decoded ProStreamX trap varbinds `trapSysUpTime` `1.3.6.1.4.1.1563.10000.1.3.1.1.0`, `trapOID` `.2.0`, `trapAlarmID` `.3.0`, `trapSeverity` `.6.0`, `trapInfoString` `.7.0`, and `trapAlarmState` `.9.0`. The post names those objects as `HARMONIC-PROSTREAMX-MIB`.
- Default community: the posted trap used community `public`.
- Notes: The ProStream 4000 guide says MIB files download from Platform, SNMP Configuration, Download mibs. DataMiner monitors ProStream 1000 over SNMP and receives ProStream 9000 traps. GitHub code search for `HARMONIC-PROSTREAMX-MIB` returned no file. The stored Harmonic MIB remains `HARMONIC-INC-NSG9000-MIB`.
- Source: https://opennms.discourse.group/t/trap-decode-problem-vendor-harmonic-inc/4382
- Source: https://www.yumpu.com/en/document/view/11677549/prostream-4000-user-guide-v-3300-harmonic-inc
- Source: https://docs.dataminer.services/connector/doc/Harmonic_Prostream_1000.html

## Volicon

- PEN: 23522
- Model OID: `volEncoderName` `1.3.6.1.4.1.23522.1.2`
- Other useful OIDs: `volEncoderHostname` `1.3.6.1.4.1.23522.1.3`. Alert trap `trapEncAlerts` `1.3.6.1.4.1.23522.1.12`. Alert name `1.3.6.1.4.1.23522.1.11.6`. Severity `1.3.6.1.4.1.23522.1.11.15`.
- SNMP versions: admin guide documents SNMP v2 traps.
- Notes: The guide says `EncoderTraps_v2.mib` is installed on the Volicon server under `Program Files\Volicon\docs`. Printed OIDs were indexed. No public MIB file was retrieved.
- Source: https://docs.snapstream.com/volicon-8.2-admin-guide/volicon-8.2-admin-guide-snmp-mib-variables.html
- Source: https://docs.snapstream.com/volicon-9.1-admin-guide/volicon-9.1-admin-guide-snmp-mib-example.html

## MediaKind AVP

- SNMP versions: AVP family reference guide says SNMP v1 and v2c are supported, primarily for alarm traps.
- Default community: guide lists default SNMP read community `public`.
- Notes: The guide says the General MediaKind Television MIB is supported and that remote control is HTTP, not SNMP. Up to five trap destinations can be set. No public AVP MIB file was retrieved. RX8200 notes remain in the Tandberg Television discovery file.
- Source: https://www.mediakind.com/pdf/AVP-Family-Reference-Guide.pdf

## Digital Rapids

- Notes: Broadcast Manager and Transcode Manager datasheets list SNMP support so error conditions can be monitored by an SNMP manager. No Digital Rapids PEN was found in the IANA file checked, and no public MIB file was retrieved.
- Source: https://www.digital-rapids.com/files/products/individualproducts/_/media/pdfs/digital_rapids_broadcast_manager.pdf

## Alcad and Triax compact headends

- Notes: A search for an Alcad enterprise MIB did not find a public file. The Alcadon TDcH and TDmH manual says the MIB downloads from the headend at `http://<headend-IP>/mib` as `TRIAX-TDCH_MIB.txt`. Those compact headends are Triax products and use the Triax SNMP notes above. The device-hosted MIB was not retrieved.
- Source: https://www.alcadon.com/PDF/PDF2019/Brukermanual_TDcH_og_TDmH_Alcadon.pdf

## Synamedia

- PEN: 1482. IANA assigns 1482 to Synamedia.
- Model OID: `adminModelNumber` `1.3.6.1.4.1.1482.20.1.6.2`
- Serial OID: `adminSerialNumber` `1.3.6.1.4.1.1482.20.1.6.3`
- Other useful OIDs: `adminVendor` `1.3.6.1.4.1.1482.20.1.6.1`. `adminState` `1.3.6.1.4.1.1482.20.1.6.7`. Message table `1.3.6.1.4.1.1482.20.1.2.1.4`.
- Notes: The repository already stores `SAEUROPE-ROOT-MIB`, `SAEUROPE-ADMINISTRATION-MIB`, `SAEUROPE-DCM-MIB`, `SAEUROPE-MESSAGES-MIB`, and `SAEUROPE-TRAPCONTROL-MIB` under `S/Synamedia/`. Those modules had no OID index. The index was generated from the stored files. Model and serial resolved with smidump. A pysnmp copy of the administration MIB adds a Scientific-Atlanta Europe header that forbids reproduction without consent, so the stored copy was retained.
- Source: S/Synamedia/SAEUROPE-ADMINISTRATION-MIB.mib

## VideoServer

- PEN: 3011. IANA assigns 3011 to VideoServer, Inc.
- sysDescr pattern: draft H320MCU-MIB describes the Series 2000 Multimedia Conference Server.
- Firmware OID: draft `sysSoftwareVersion` `1.3.6.1.4.1.3011.1.2.1.2`
- Other useful OIDs: draft `sysDescr` `1.3.6.1.4.1.3011.1.2.1.1`. Stored H.323 objects sit under `1.3.6.1.4.1.3011.2.2`.
- Notes: `MC-MIB` and `MP-MIB` are already stored and indexed. The draft H.320 MIB failed smilint and was indexed as web-documented rows only.
- Source: https://oidref.com/static/mibdepot/videoserver/H320MCU-MIB-kajos-00.txt

## Nielsen Media Research

- PEN: 1125. IANA assigns 1125 to Nielsen Media Research.
- Serial OID: notification text names the monitor serial number. A numeric OID was not printed.
- SNMP versions: equipment manual documents SNMPv2c with read-only attributes and alarm traps.
- Default community: read community `nielsen1220monitor`. Default notification community `EM1220Notifications`.
- Notes: MCEM 1000-1220 and 1000-1222 download `NIELSEN-1220-ENCODINGMONITOR-MIB` and `NIELSEN-1220-MONITOR-NOTIFICATIONS-MIB` from the monitor web UI. The Nielsen engineering portal lists manuals and firmware, not a MIB file. GitHub code search for `NIELSEN-1220-ENCODINGMONITOR-MIB` returned no file.
- Source: https://www.manualslib.com/manual/4598452/Nielsen-1000-1220.html?page=32
- Source: https://engineeringportal.nielsen.com/wiki/Radio

## Japan Radio Co.

- PEN: 182. IANA assigns 182 to Japan Radio Co.
- Notes: JRC facility-monitoring pages say the monitoring system uses SNMP. JUK-ZERO 18 GHz FWA radios list SNMP and a private MIB. No public JRC MIB file or numeric private OID was retrieved.
- Source: https://www.jrc.co.jp/product/facility_monitoring_device
- Source: https://www.jrc.co.jp/product/18ghz_fwa

## Technicolor COM3000

- PEN: 46366 Technicolor and 18262 Technicolor Media Asset Management.
- Notes: The 2026 COM3000 integrator manual describes chassis web access, multicast, and IGMP. The manuals checked do not document an SNMP agent or print private OIDs. No COM3000 MIB file was retrieved. Cable-modem SNMP under other Technicolor registrations was not treated as a COM3000 module.
- Source: https://www.vantiva.com/app/uploads/2025/10/2026-COM3000-Integrators-Manual.pdf

## IRT transmitter control

- PEN in the published modules: 19831. IANA currently assigns 19831 to rbb Rundfunk Berlin Brandenburg.
- Other useful OIDs: DVB-T active-reserve transmitter op mode `dvbARTransmitterOpMode` `1.3.6.1.4.1.19831.1.1.1.2.1.5`. FM single-transmitter op mode `fmSTTransmitterOpMode` `1.3.6.1.4.1.19831.1.1.3.1.1.1`.
- Notes: Stored IRT-TC modules under `R/RS` include single, active-reserve, dual-drive, and n+1 modules for DVB-T, DAB, and FM. The RS OID index previously listed only the SMI, common varbinds, and DVB-T single-transmitter modules. Objects from the other eleven stored modules were added to that index. EBU Tech 3323 also names passive-reserve modules. Those files were not retrieved. The SMI comments assign `dvbPassiveReserve` `1.3.6.1.4.1.19831.1.1.1.3`, `dabPassiveReserve` `1.3.6.1.4.1.19831.1.1.2.3`, and `fmPassiveReserve` `1.3.6.1.4.1.19831.1.1.3.3`. Those comment assignments were indexed as web-documented branch OIDs only.
- Source: R/RS/IRT-DVBT-ACTIVERESERVE-MIB.mib
- Source: https://tech.ebu.ch/publications/tech3323

## TASCAM Sonicview

- PEN: 61986. IANA assigns 61986 to TEAC Corporation.
- Model OID: `modelType` `1.3.6.1.4.1.61986.1.1.1.1.1.22`
- Firmware OID: `systemVersion` `1.3.6.1.4.1.61986.1.1.1.1.1.19`
- Other useful OIDs: `fanRpm` `1.3.6.1.4.1.61986.1.1.1.1.1.16`. Error string column `errorString` `1.3.6.1.4.1.61986.1.1.1.1.2.1.2`.
- SNMP versions: reference manual documents SNMPv1 and SNMPv2. SNMP starts at firmware 2.0.0.
- Notes: Official zip `https://www.tascam.eu/en/docs/Sonicview16-24_SNMP-Private-MIB_v300.zip` contains `TEAC-MIB` and `TEAC-SONICVIEW24-MIB`, LAST-UPDATED `202608240000Z`. The same files are published on the TASCAM Japan support page. Both modules passed `smilint -l 3`, mibdump, and `snmptranslate`. No serial object is defined. The MIB files contain no redistribution restriction.
- Source: https://www.tascam.eu/en/downloads/current/Sonicview%2B24
- Source: https://www.tascam.eu/en/docs/Sonicview16-16dp-24-24dp_RM_RevB.pdf

## SNR IPQAM

- PEN in the published files: 28810 for DX332 and 55117 for Q2000. IANA assigns 28810 to Desai Electronic Technology (Sichuan) Co., Ltd. and 55117 to Beijing bravo technology Co.,Ltd.
- sysObjectID: NEODS system object `1.3.6.1.4.1.28810.2.100.1.2`
- Model OID: Q2000 `deviceName` `1.3.6.1.4.1.55117.1.1.6.1`
- Firmware OID: Q2000 `softVersion` `1.3.6.1.4.1.55117.1.1.6.3`
- MAC OID: NEODS `sysDevMac` `1.3.6.1.4.1.28810.2.100.1.10`
- Other useful OIDs: Q2000 `hardVersion` `1.3.6.1.4.1.55117.1.1.6.2`. Q2000 `fpgaVersion` `1.3.6.1.4.1.55117.1.1.6.4`. DX332 `sysTemperature` `1.3.6.1.4.1.28810.2.1003.3.1`.
- Notes: snr.systems publishes `332_mib_20220225.rar` and `BWSC_Q2000_MIB.mib`. `NEODS-ID-REC-MIB` failed `smilint` because a textual convention is used from an SMIv1 module. `NEODS-SYSTEM-MIB` and `DX332-MIB` miss a revision clause. `BWSC_Q2000_MIB` has syntax errors. The files were not committed. Identity objects were resolved with smidump and indexed as web-documented rows. Existing SNR modules under PEN 40418 were left unchanged.
- Source: https://snr.systems/site/data-files/SNR%20CaTV/SNR-IPQAM/MIBs/
- Source: https://snr.systems/site/data-files/SNR%20CaTV/SNR-IPQAM/Old%20MIB/MIB%20%28for%202.3.1b%20version%29/BWSC_Q2000_MIB.mib
- Notes: snr.systems also publishes `2500C_mib.rar` for the SNR-IPPAL modulator. `IP_TO_ANALOG_MOLATOR-MIB` failed `smilint` because identifiers contain underscores. Software version `1.3.6.1.4.1.28810.2.1006.1.1`, hardware version `1.3.6.1.4.1.28810.2.1006.1.2`, and `sysVersion` `1.3.6.1.4.1.28810.2.1006.1.3` were indexed as web-documented rows. The archive reuses the same NEODS root and system modules as the DX332 pack.
- Source: https://snr.systems/site/data-files/SNR%20CaTV/SNR-IPPAL/MIBs/

## Kylone

- PEN in the published MIB: 51009. IANA assigns 51009 to Skylone Technology Ltd.
- sysDescr pattern: monitoring guide walk prints `productName` `Kylone Headend EE`. A sysDescr string was not printed.
- Model OID: `productName` `1.3.6.1.4.1.51009.1.1`
- Firmware OID: `productVersion` `1.3.6.1.4.1.51009.1.2`. Build string `productBuild` `1.3.6.1.4.1.51009.1.3`.
- MAC OID: peer table column `peerMacAddr` `1.3.6.1.4.1.51009.14.2.1.3`. The MIB description text for that column says lock status, while the monitoring guide lists the column as the peer MAC address.
- Other useful OIDs: `engTemperature` `1.3.6.1.4.1.51009.15.8`. Module identity `kylone` `1.3.6.1.4.1.51009.100`.
- SNMP versions: monitoring guide documents SNMPv1, SNMPv2c, and SNMPv3. Polling only. The headend sends no traps.
- Notes: The repository already stores `SKYLONE-MIB` revision `201811252137Z` under `S/Skylone Technology/`. That stored module passed `smilint -l 3`. The LibreNMS copy differs only by blank lines and was not substituted. `productName`, `productVersion`, `productBuild`, and `peerMacAddr` are already in the Skylone OID index. Public file `https://kylone.com/doc/KYLONE-MIB.mib` is revision 2.3, LAST-UPDATED `202610132300Z`. `smilint -l 3` reported that MODULE-IDENTITY is not the first declaration, that `inpBitrate` is redefined, and that SEQUENCE `InpEntry` is missing columnar object `inpBitrate`. The later file was not committed. `engTemperature` and module identity `kylone` from revision 2.3 were added to the existing Skylone OID index as web-documented rows. The guide says the default SNMP read scope is the system group only. Walk examples use community `public`; that example was not treated as a confirmed factory default.
- Source: https://kylone.com/monitoring
- Source: https://kylone.com/doc/KYLONE-MIB.mib

## ATX Networks

- PEN: 30294 for DLA-HUB and 16668 for HFC access. IANA assigns 30294 to ATX Networks Corp. and 16668 to ATX Networks Inc.
- Model OID: `atxDLAHUBChassisModel` `1.3.6.1.4.1.30294.11003.1.1.1.4`
- Serial OID: `atxDLAHUBChassisSerial` `1.3.6.1.4.1.30294.11003.1.1.1.5`. Module serial column `atxDLAHUBModuleSerial` `1.3.6.1.4.1.30294.11003.2.1.1.5`.
- Firmware OID: `atxDLAHUBChassisSwVer` `1.3.6.1.4.1.30294.11003.1.1.1.3`
- Other useful OIDs: `atxDLAHUBChassisHwVer` `1.3.6.1.4.1.30294.11003.1.1.1.7`. HFC access root `atxHFCaccess` `1.3.6.1.4.1.16668.101.10`.
- Notes: ATX publishes custom MIBs on the HFC optical access downloads page. The zip filenames differ from the module names. Committed files use the module names `ATX-DLA-HUB-MIB` and `ATX-HFCACCESS-MIB`. Both modules import SCTE HMS types. With the stored SCTE modules on `SMIPATH`, `smilint -l 3` was clean, mibdump compiled both modules, and `snmptranslate` resolved the chassis serial, model, software, and hardware columns. The ATX SCTE HMS zip contains 2005 and 2007 modules already stored under `C/Cisco` and `T/Teleste`, so those files were not added again. The DLA MIB header says Copyright ATX 2021 and does not forbid redistribution.
- Source: https://atx.com/services-support/resources/software-downloads/hfc-access-optical-products/
- Source: https://atx.com/wp-content/uploads/ATX-DLA-HUBS-MIB.mib_.zip
- Source: https://atx.com/wp-content/uploads/ATX-HFCACCESS.mib_.txt.zip

## Terra mo418L and mo428L

- PEN: 30631
- Serial OID: `infBaseSerNum` `1.3.6.1.4.1.30631.1.3.4.1`
- Firmware OID: `infBaseVersion` `1.3.6.1.4.1.30631.1.3.4.2`
- Other useful OIDs: `measTempr` `1.3.6.1.4.1.30631.1.3.1.7`
- SNMP versions: the Terra catalogue says the L-option transmitters support SNMPv2c.
- Notes: The official zip `https://www.terraelectronics.com/uploads/pdf/mo428lmib.zip` contains `MO4x8-1xx-TERRA-MIB`. The module failed `smilint -l 3` and was not committed. The Terra OID index was left unchanged because PR #14 already modifies that file. Stored Terra streamer MIBs remain the committed Terra modules.
- Source: https://www.terraelectronics.com/uploads/pdf/mo428lmib.zip
- Source: https://www.terraelectronics.com/uploads/pdf/Catalogue%202019_2020%20en.pdf

## Blankom A-LINE modules

- Notes: VMA 191, AMA 299, and EMA 308/708 manuals say the MIB downloads from the device web interface. The EMA manual names the generated file `ME.mib` and says it must be downloaded again after a configuration change. The public Blankom downloads page says firmware is available by request. No public Blankom MIB file was retrieved in this pass. The existing DRD700 identity row remains the Blankom identification row.
- Source: https://www.blankom.de/assets/downloads/Manual_vma_191.pdf
- Source: https://www.blankom.de/assets/downloads/917x.x1_ema308_708_eng_jh4.pdf
- Source: https://www.blankom.de/downloads.html

## Eddystone Broadcast

- PEN: 35496, Interface Devices Ltd.
- Serial OID: iRMU `irmuSerial` `1.3.6.1.4.1.35496.3.1.1.1.1`. E2023 `E2023_Serial` `1.3.6.1.4.1.35496.3.2.1.1.1`.
- Firmware OID: iRMU `irmuFirmware` `1.3.6.1.4.1.35496.3.1.1.1.5`.
- Notes: See `AV-DISCOVERY/Eddystone-Broadcast.md`. The public MIB files failed `smilint -l 3` and were indexed only.
- Source: https://www.eddystone-broadcast.com/downloads/

