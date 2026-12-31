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
- Notes: `ftp://ftp.orban.com/` lists a directory named `Optimod SNMP MIB files`. Directory listing from this search host failed with FTP 425 Bad IP connecting, so the MIB files were not retrieved. Existing 8700 OIDs from the Zabbix community template remain in `OID/O/Orban/OIDS.csv`. Manuals say SNMP is disabled by default and the MIB ships with PC Remote.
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

- Screen Service PEN: 21678. SSBT catalogues say transmitters include an SNMP server, SNMP is version 1 compliant, and MIB files are included on CD. The SDT 500UB ARK-1 manual table of contents lists an SNMP section and an ARK1 ATSC MIB browser figure. No public MIB file was retrieved.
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

## ServiceNow use

Use the sourced `sysObjectID` only for Digigram X/LINK-DUAL. For Ecreso, use the model string in `Ecreso.md`. For the other manufacturers in this note, classify from PEN plus a private object only after a walk confirms the object exists.
