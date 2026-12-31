# Codec and transmitter follow-ups

SNMP identification notes for ServiceNow Discovery. Every statement below is taken from the cited source. Empty OID fields mean the checked source did not publish that value.

## Prodys

- PEN: 24873, Procesamiento Digital y Sistemas, S.L. IANA also lists 25007 as Precesamiento Digital y Sistemas S.L., with the Prodys contact address.
- Notes: The ProntoNet family support page lists `ProntoNet SNMP MIB File v6.0.5.mib` at `https://www.prodys.net/download/2143/`. That URL returned HTTP 404 on 2026-12-31. The IP family manuals say the SNMP community can be set, alarm traps are SNMPv1, and SNMP uses UDP port 161. No public copy of the MIB file was retrieved, so no private OIDs were indexed.
- Source: https://www.prodys.net/support/prontonet-family/
- Source: https://0201.nccdn.net/4_2/000/000/008/486/Prodys-IP-Family-User-Manual-Rev6.0.1.pdf
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## Digigram

- PEN: 23901
- sysObjectID: IQOYA X/LINK firmware notes say `sysObjectID` gives the root OID `.1.3.6.1.4.1.23901.1.5` for X/LINK-DUAL.
- sysDescr pattern: the same notes say `sysDescr` gives a full device description, with example `DIGIGRAM IQOYA X/LINK-DUAL`.
- SNMP versions: IQOYA manuals document SNMPv2c and SNMPv3, SET, GET, and traps to up to 5 supervisors. The SNMP service must be activated.
- Notes: The MIB downloads from the codec. Older *LINK manuals say `IqoyaLink_SNMP_Mib.txt` is in the FTP `CONFIG` folder. Newer manuals say the MIB downloads from Preferences > Services > SNMP. No public MIB file was found.
- Source: https://www.digigram.com/wp-content/uploads/2026/06/IQOYA-X_LINK_Firmware_release_notes_June2026.pdf
- Source: https://www.manualslib.com/manual/1456710/Digigram-Iqoya-Link.html
- Source: https://www.manualsdir.com/manuals/854567/digigram-software-for-iqoya-serv_link-88-upgrades-from-8-codecs-to-16.html?page=42

## AEQ

- PEN: 41314, A.E.Q. Aplicaciones Electrónicas Quasar
- Notes: Phoenix Mercury and Phoenix Venus manuals say the MIB downloads from the unit web interface under Maintenance > SNMP > Download MIB. Named objects include `phxCh1Status`, `phxCh1OnAir`, `phxCh1Synced`, and channel audio alarms. Numeric OIDs were not printed. Up to 3 SNMP clients can be configured. No public MIB file was found.
- Source: https://res.cloudinary.com/de1uq20xy/image/upload/v1776945311/aeq-users-manual-mercury-eng-web_a4lfsb.pdf
- Source: https://res.cloudinary.com/de1uq20xy/image/upload/v1778499955/aeq-users-manual-phoenix-venus-web_u8hasl.pdf
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## Haivision

- PEN: 25433
- Notes: Makito X, X4, and FX documentation still says proprietary MIBs `HAI-VISION-MIB`, `HAI-AVT-STREAM-MIB`, and `HAI-HDC-MIB` are stored on the unit at `/usr/share/snmp/mibs/HAI-*.txt`. GitHub code search for `HAI-VISION-MIB DEFINITIONS` returned no file. Existing identification OIDs remain in `AV-DISCOVERY/Haivision.md`.
- Source: https://doc.haivision.com/MakitoX4Dec/1.6/supported-mibs

## Rohde & Schwarz

- PEN: 2566
- Notes: The repository already stores `RS-COMMON-MIB`, `RS-XX8000-*`, and `RS-XX9-*` under `R/RS/`. The Tx9 operating manual says SNMP requires an option key, supports SNMPv1 and SNMPv2c, and serves `mibs.zip` from the TCE900 web GUI. The manual example uses read community `public` and set community `broadcast`. IRT transmitter MIBs are already stored in the same folder.
- Source: https://fccid.io/m/53d37188d0c43c831a48dd50782117c582c15640b49effc7764c717d6daeaee9.pdf

## Orban

- PEN: 41877
- Notes: `ftp://ftp.orban.com/` lists a directory named `Optimod SNMP MIB files`. A later listing showed product directories `orban5500`, `orban5518`, `orban5700`, `orban6300`, `orban6585`, `orban8500s`, `orban8600`, `orban8600s`, `orban8685`, `orban8700`, and `orban9400`. Later data connections from this host returned FTP 425 Bad IP connecting, so the MIB files were not downloaded. Existing 8700 OIDs from the Zabbix community template remain in `OID/O/Orban/OIDS.csv`. Manuals say SNMP is disabled by default and the MIB ships with PC Remote.
- Source: ftp://ftp.orban.com/
- Source: https://github.com/zabbix/community-templates/tree/main/Unsorted/template_orban_8700i

## RVR Elettronica

- PEN: 13963
- MAC OID: `mac-address` `1.3.6.1.4.1.13963.1.4`, confirmed by the public RVR-MAIN-MIB copy and the Zabbix template label `RVR: MAC address` at `.1.4.0`.
- Other useful OIDs: manufacturer `company-name` `1.3.6.1.4.1.13963.3.1.1`. The Zabbix FM template labels `.1.3.6.1.4.1.13963.3.1.10.0` as `RVR: Model`. The public MIB copy names that object `company-comment`, so the model label is recorded as a template label only.
- SNMP versions: TELINK manuals say SNMP v2.
- Notes: The TELINK-SNMP1 manual says the user cannot freely distribute the MIB without written authorization. The public copy in `DgekStr/zabbix-tpl` also contains hyphenated identifiers, which SMI does not allow. The MIB file was not committed. Objects were indexed as web-documented rows. Default telemetry address in the MIB description is `192.168.0.244/24`.
- Source: https://github.com/DgekStr/zabbix-tpl/blob/main/mib/rvr_fm_template.mib
- Source: https://github.com/DgekStr/zabbix-tpl/blob/main/rvr_fm_template.xml
- Source: https://device.report/m/517f9291122534edfbd9fdcecfda43cf4c651ebda04662c8c595845ca5e30106_optim.pdf

## DB Elettronica

- PEN: 35305
- Other useful OIDs: Mozart manual Release 1.6 prints `measTxForwardPower` `1.3.6.1.4.1.35305.1.1.1.11`, `measTxReflectedPower` `.1.1.1.12`, `measExcFrequency` `.1.1.2.3`, `measExcRFTemperature` `.1.1.2.12`, and `measAmpRFTemperature` `.1.1.3.16`.
- SNMP versions: SNMPv2c, with traps or informs to 2 destinations.
- Notes: The manual says the MIB can be requested from assistance, or the IRT FM single-transmitter MIB can be loaded. Commands are accepted only in remote mode. No public MIB file was retrieved. Printed OIDs were indexed as web-documented rows.
- Source: https://broadcaststoreeurope.com/upload_dir/shop/DB-Mozart-30-500-Manual.pdf

## Microtec, Vigintos, and OKB Alpha

- Microtec PEN: 31735, ZAO NPK Microtec. Product pages say TF100/TF250 transmitters support Ethernet, web, and SNMP. The public Zabbix template polls `1.3.6.1.4.1.31735.3.1.0`, `.3.2.0`, and `.3.4.0`. No public MIB file was found.
- Vigintos PEN: 27993. The repository already stores `V/Vigintos/VEL-MIB.mib` and `V/Vigintos/VEL-HOST2-MIB.mib`. `host2Name` is `1.3.6.1.4.1.27993.5.1` and `host2Version` is `1.3.6.1.4.1.27993.5.2`. The public Zabbix template polls those objects and also reads parameter-table values such as `1.3.6.1.4.1.27993.5.9.1.3.2.2`. The template labels do not match the MIB object names, so the MIB names are the ones used here.
- OKB Alpha PEN: 57170. The public Zabbix template labels software version `1.3.6.1.4.1.57170.0.1.2` and temperature `.0.2.30`. The repository README says an OKB Alfa MIB is included, but the guessed raw paths returned HTTP 404. No MIB file was committed.
- Source: https://github.com/DgekStr/zabbix-tpl
- Source: https://www.microtec.ru/shop/rv-peredatchiki/product/mikrotek-ttud10-50-100-monoblok1
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## Screen Service and ElectroLink

- Screen Service PEN: 21678. SSBT catalogues say transmitters include an SNMP server, SNMP is version 1 compliant, and MIB files are included on CD. The SDT ARK-1 ATSC manual names MIB files `SCREENSERVICE-SCB-BROADCASTING-MIB.my` and `ark1atsc_0_6.MY`, says SNMP versions 1 and 2 were tested, and prints the system OID `1.3.6.1.4.1.21678.186`. Serial is `ark1atsc_SystemInfoSerialNumber` `1.3.6.1.4.1.21678.186.1.8`. UC firmware is `ark1atsc_VersionUc` `1.3.6.1.4.1.21678.186.1.9.1`. The ARK-6 manual says SNMP versions 1 and v2c were tested and prints additional objects under `1.3.6.1.4.1.21678.303`. Printed OIDs were indexed. No public MIB file was retrieved.
- ElectroLink PEN: 35401. Product pages say FM transmitters support remote control and monitoring via SNMP and web. The DataMiner connector uses SNMPv2 on port 161 and reads system name, version, MAC address, forward power, reflected power, and heat-sink temperature. Numeric OIDs were not printed. No public MIB file was retrieved.
- Source: https://www.optelex.com/SSBT/sites/default/files/downloads/SSBT_ISDBT_2013_3Q.pdf
- Source: https://www.manualslib.com/products/Screen-Service-Broadcasting-Technologies-Sdt-500ub-Ark-1-Atsc-8926879.html
- Source: https://docs.dataminer.services/connector/doc/Electrolink_FM_Transmitter_Technical.html
- Source: https://electrolink.com/digital-fm-transmitters-from-15w-up-to-30kw/

## APT / WorldCast codecs

- PEN: 5299
- Notes: The Horizon NextGen manual says SNMP is enabled as standard, supports SNMPv1 and SNMPv2c, and ships a common company MIB plus a unit MIB with the firmware. Community Get and Community SET are configurable. Traps can be SNMPv1, SNMPv2c, or informs. The Ecreso FM manual says the SNMP Agent page downloads `mibs.zip`, which includes the Ecreso MIB and the IRT MIBs. No public APT MIB file was retrieved.
- Source: https://broadmax.hu/wp-content/uploads/2016/07/APT_IP_Codec_manual.pdf
- Source: https://www.crownbroadcast.com/wp-content/uploads/2021/02/Ecreso-750-2000-manual_1.6_en.pdf

## Plisch, Syes, and Comark

- Plisch PEN: 6902. S5K release notes document private MIB updates, SNMPv3 from firmware 3125, and MIB download from the device. `https://dl.plisch.com/` did not return a public directory listing in this pass. No public MIB file was retrieved.
- Syes: PCM and SLIM datasheets say SNMP v2c and v3 are provided. The DataMiner SILM5 connector uses SNMPv3 on port 161 and reads system name, description, and object ID. Numeric private OIDs were not printed. No Syes PEN was found in the IANA file search.
- Comark: E-Compact manuals say the SNMP page downloads `CMLinearMIB.zip`. Defaults shown are read community public, write community private, SNMP v2c, port 161. Hitachi Kokusai / Kokusai Denki PEN 3347 is already indexed. No public Comark MIB file was retrieved.
- Source: https://dl.plisch.com/release_hist_S5K_en.txt
- Source: https://syes.eu/wp-content/uploads/04.300W-DAB-TRANSMITTER.pdf
- Source: https://docs.dataminer.services/connector/doc/SYes_SILM5-03_DAB_TX-PCM_VHF_Transmitter_Technical.html
- Source: https://fccid.io/m/500fa0154ab9d6cb747c6c8961c7fb00e4cdea4f70f8284bbc773ffdca903eff.pdf

## Stagetec NEXUS XCI

- PEN: 40085, Stage Tec GmbH
- Firmware OID: Companion maps `projectRevision` to `1.3.6.1.4.1.40085.1.1.1.1.2`. The Companion help text calls `projectRevision` the firmware revision.
- Other useful OIDs: `projectName` `1.3.6.1.4.1.40085.1.1.1.1.1`, `moduleVersion` `1.3.6.1.4.1.40085.1.1.1.3.1.4`, base-device `cpuTemperature` column `1.3.6.1.4.1.40085.1.1.1.2.1.7`.
- SNMP versions: NEXUS manual says SNMPv1/v2c. Objects are read-only. Agent port is normally 161.
- Notes: The manual says NEXUS objects start at `1.3.6.1.4.1.40085.1.1` and that `matrix5.mib` is supplied by Stagetec. The public downloads page does not list the MIB. The MIT-licensed Companion module publishes the OID map used here. The MIB file was not retrieved.
- Source: https://www.stagetec.com/fileadmin/user_upload/stagetec/content/Datasheets/NEXUS_modular_-_Operators_Manual_-_V_5.7__1_.pdf
- Source: https://github.com/bitfocus/companion-module-stagetec-xci/blob/main/src/mib.ts
- Source: https://bitfocus.io/connections/stagetec-xci

## Lynx DATV

- Notes: The GPL-licensed `LYNX-MIB.txt` passed `smilint -l 3` in the earlier pass. The current file LAST-UPDATED `202612121300Z` adds a `lynxRx` branch. The MIB comment says objects sit on Net-SNMP experimental branch `1.3.6.1.4.1.8072.9999` until the project has its own IANA PEN. `lynx` is `{ netSnmpExperimental 1 }`. Transmit frequency is `lynxTxFrequency` `1.3.6.1.4.1.8072.9999.1.1.6`. Software versions are `lynxDeckVersion` `.1.3.19`, `lynxEdgeVersion` `.1.4.9`, and `lynxRxVersion` `.1.2.24`. The Deck README says SNMP is read-only v2c with community `lynx`. The MIB file was not committed because it uses the net-snmp experimental enterprise branch rather than a PEN assigned to this project. LYNX Technik AG PEN 14755 is a different organization.
- Source: https://github.com/G8YTZ/Lynx-DATV-Tx/blob/main/mibs/LYNX-MIB.txt
- Source: https://github.com/G8YTZ/lynx-deck

## Pebble Beach Systems

- PEN: 37104, Pebble Beach System Ltd
- Notes: The DataMiner Pebble Beach EMS connector used SNMP on port 161 with default communities public and private in versions before 2.1.0.x. Version 2.1.0.x notes say SNMP support was decommissioned and the connector uses HTTP only. No public MIB file or published sysObjectID was found.
- Source: https://catalog.dataminer.services/details/4e981957-aad5-4312-b956-54302a9e8745
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## Florical Systems

- PEN: 22429, Florical Systems, Inc.
- Notes: oidref records the enterprise root created 2005-02-18. No public Florical MIB or published product OID was found.
- Source: http://oidref.com/1.3.6.1.4.1.22429
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## ENCO Systems

- PEN: 37490, ENCO Systems, Inc.
- Notes: The DAD user manual checked does not mention SNMP. No public ENCO MIB was found.
- Source: https://ncmhub.org/wp-content/uploads/2017/08/ENCO-DAD-Radio-Automation-Software-Manual.pdf
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## Crispin

- Notes: No Crispin Corporation PEN was found in the IANA enterprise-numbers file. The only IANA contact named Crispin is unrelated. No public Crispin MIB was found.
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers
- Source: https://www.crispincorp.com/products/playout/webrpx/

## WideOrbit

- Notes: No WideOrbit PEN was found in the IANA enterprise-numbers file. WideOrbit integration documentation describes a REST data API. No public WideOrbit MIB was found.
- Source: https://go.wideorbit.com/rs/452-FEE-166/images/wo-traffic-data-api-guide.pdf
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## Trilogy Gemini

- PEN: 32161, Trilogy Communications Ltd
- Notes: The Gemini implementation guide documents SNMPv2 status and optional traps, and says the MIB is available from Trilogy Technical Support. The guide lists named status parameters without numeric OIDs. No public Gemini MIB was found. Clear-Com PEN 42656 is a separate registration.
- Source: https://clearcom.com/DownloadCenter/manuals/Trilogy/Trilogy_Gemini_UserGuide-70090620v3.4a.pdf
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## Pixel Power

- PEN: 18049, Pixel Power Ltd
- Notes: No public Pixel Power MIB or published product OID was found.
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## PlayBox Technology

- PEN: 33587, PlayBox Technology Ltd.
- Notes: A 2010 PlayBox note says AlarmBox can send alarms by email, SMS, SNMP, or GPI. A DataMiner discussion shows the AirBox driver reading standard `sysUpTime` `1.3.6.1.2.1.1.3.0`. No public PlayBox MIB file was found.
- Source: https://playboxtechnology.com/2010/03/playbox-showcases-its-expanding-range-of-products/
- Source: https://community.dataminer.services/question/dataminer-playbox-airbox-protocol-dms-drv-6836-and-system-uptime/
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## Eyeheight

- PEN: 14952, Eyeheight Ltd.
- Notes: No public Eyeheight MIB was found.
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## Aveco

- PEN: 33858, Aveco s.r.o.
- Notes: The Aveco External Database sheet says an external monitoring system can track malfunctions via SNMP. The Aveco document download center returned HTTP 401, so the SNMP integration PDF was not retrieved. No numeric OIDs were indexed.
- Source: https://www.aveco.com/en/download/21/aveco-external-database
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## ServiceNow use

Use the sourced `sysObjectID` only for Digigram X/LINK-DUAL. For Ecreso, use the model string in `Ecreso.md`. For the other manufacturers in this note, classify from PEN plus a private object only after a walk confirms the object exists.
