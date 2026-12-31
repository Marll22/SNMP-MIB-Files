# Cisco NCS optical, Infinera Cloud Xpress, hiT 7300, and broadcast follow-ups

SNMP identification notes for ServiceNow Discovery. Pull request #14 updates `C/Cisco/CISCO-PRODUCTS-MIB.mib`, `OID/C/Cisco/OIDS.csv`, and Infinera files, so this branch does not change those files. Numeric OIDs below are from the stored modules, the public Cisco product MIB, Cisco platform guides, the Infinera Cloud Xpress SNMP guide, and the cited manuals.

## Cisco NCS 1000 optical platforms

- PEN: 9, Cisco Systems.
- sysObjectID values from `CISCO-PRODUCTS-MIB`:
  - NCS 1001: `ciscoNCS1001` `1.3.6.1.4.1.9.1.2423`. The stored Cisco product MIB and OID index already define this node.
  - NCS 1002: `ciscoNcs1002` `1.3.6.1.4.1.9.1.2347`. The public Cisco product MIB and the Lumics sysObjectID table record this value. The copy of `CISCO-PRODUCTS-MIB` stored on this branch does not define `ciscoNcs1002`.
  - NCS 1004: `ciscoNCS1004` `1.3.6.1.4.1.9.1.2740`. The stored Cisco product MIB and OID index already define this node.
  - NCS 1010: `ciscoNCS1010` `1.3.6.1.4.1.9.1.3153`.
  - NCS 1012: `ciscoNCS1012` `1.3.6.1.4.1.9.1.3367`.
  - NCS 1014: `ciscoNCS1014` `1.3.6.1.4.1.9.1.3366`.
  - NCS 1014-2: `ciscoNCS10142` `1.3.6.1.4.1.9.1.3519`.
  - NCS 1020: `ciscoNCS1020` `1.3.6.1.4.1.9.1.3368`.
- Serial OID: Cisco NCS 1000 release notes list ENTITY-MIB for NCS 1001, NCS 1004, and NCS 1010. Read chassis serial from `entPhysicalSerialNum` `1.3.6.1.2.1.47.1.1.1.1.11` on the row whose `entPhysicalClass` `1.3.6.1.2.1.47.1.1.1.1.5` is chassis(3). Model can be read from `entPhysicalModelName` `1.3.6.1.2.1.47.1.1.1.1.13` on that same row.
- Firmware OID: not published as a private object in the sources checked. Probe ENTITY-MIB `entPhysicalSoftwareRev` `1.3.6.1.2.1.47.1.1.1.1.10` on the chassis row when the platform populates it.
- Other useful OIDs: NCS 1010 guide lists `CISCO-OPTICAL-MIB` `1.3.6.1.4.1.9.9.828`, `CISCO-OPTICAL-OTS-MIB` `1.3.6.1.4.1.9.9.834`, and `CISCO-OPTICAL-OLC-MIB` `1.3.6.1.4.1.9.9.1057`. NCS 1020 guide lists the optical MIB and the OTS MIB. NCS 1001 does not list `CISCO-ALARM-MIB`.
- SNMP versions: NCS 1010 and NCS 1020 guides say SNMPv2c and SNMPv3 are supported.
- Notes: Classify these shelves on the product sysObjectID values above. Do not use the ENTITY vendor-type OIDs under `1.3.6.1.4.1.9.12.3.1.3` as sysObjectID. Lumics lists those vendor-type values separately, including NCS 1001 `1.3.6.1.4.1.9.12.3.1.3.1905` and NCS 1010 SA `1.3.6.1.4.1.9.12.3.1.3.2478`. Pull request #14 already stores `ciscoNCS1010`, `ciscoNCS1012`, `ciscoNCS1014`, and `ciscoNCS1020` in the updated Cisco product MIB.
- Source: C/Cisco/CISCO-PRODUCTS-MIB.mib
- Source: https://raw.githubusercontent.com/cisco/cisco-mibs/main/v2/CISCO-PRODUCTS-MIB.my
- Source: https://www.cisco.com/c/en/us/td/docs/optical/ncs1000/710x/release/notes/b-ncs1000series-7-10-1-release-notes.html
- Source: https://www.cisco.com/c/en/us/td/docs/optical/ncs1010/26xx/data-path/guide/ncs1010-ncs1020-datapath-config-guide-26xx/configuring-snmp.html
- Source: https://www.cisco.com/c/en/us/td/docs/optical/ncs1020/243x/configuration/data-path/guide/b-configuration-guide-ncs1020-r243x/appendix-2.html
- Source: https://www.lumics.io/device-oid-lookup/

## Infinera Cloud Xpress

- PEN: 21296. IANA lists 21296 as Nokia, formerly Infinera Corp.
- Serial OID: the Cloud Xpress SNMP guide lists `INFINERA-ENTITY-CHASSIS-MIB`. The stored module defines `chassisInstalledSerialNumber` as column `1.3.6.1.4.1.21296.2.2.2.1.13.1.1.5`. The stored `INFINERA-SYSTEMS-MIB` defines `infnSystemDetectedSerialNumberList` as a semicolon-separated chassis serial list. `infnSystem` is `{ infnNE 1 }`, `infnNE` is `1.3.6.1.4.1.21296.2.2.1.8`, and object 31 is therefore `1.3.6.1.4.1.21296.2.2.1.8.1.31`.
- Other useful OIDs: the guide says the SNMPv3 engine ID uses enterprise 21296 and the chassis backplane ID. Engine ID is `1.3.6.1.6.3.10.2.1.1.0`.
- SNMP versions: the Release 17.1 guide says the agent supports SNMPv3 and GET of inventory. Trap destinations in that guide support SNMPv2c only.
- Notes: Community strings are configurable, case-sensitive, and limited to 10. The guide does not print a factory default community. A subnetwork element community is written as the community plus `@` plus the SNE loopback address. MIBs are described as coming from the IQ NOS media or from Infinera support. The Infinera modules are already stored under `I/Infinera`. Pull request #14 updates Infinera files, so this branch does not change them. No Cloud Xpress sysObjectID was published in the sources checked. Classify on PEN 21296 together with the chassis type or sysDescr after a walk.
- Source: https://infiniumnet.com/PublicDocs/R17.1_Cloud_Xpress_SNMP_Agent_Reference_Guide.pdf
- Source: I/Infinera/INFINERA-ENTITY-CHASSIS-MIB.mib
- Source: I/Infinera/INFINERA-SYSTEMS-MIB.mib
- Source: OID/I/Infinera/OIDS.csv

## SURPASS hiT 7300

- PEN: not confirmed as a chassis sysObjectID in the sources checked. Later Coriant and Infinera management uses PEN 42229. Older Siemens/NSN management used PEN 231. Do not classify a hiT 7300 shelf from the TNMS northbound sysObjectID `1.3.6.1.4.1.42229.6.22`. That value identifies the TNMS manager agent.
- Notes: The Nokia Siemens Networks hiT 7300 hardware description says the Q interface uses SNMPv3, TL1, and HTTP. A public SNMPv3 client for the hiT 7300 uses user `Administrator`, MD5 authentication, AES privacy, context `tnms`, and UDP port 161, and it reads `sysDescr` `1.3.6.1.2.1.1.1.0`. The same client leaves the NSN session-init write unimplemented. No public hiT 7300 MIB, serial OID, or shelf sysObjectID was retrieved. A separate published SNMPv3 session trace uses enterprise 42229 and context `tnms` for a multi-haul platform. That trace was not identified as a hiT 7300 shelf walk, so those session OIDs are not used here as hiT 7300 classifiers.
- Source: https://github.com/plajjan/shit7300
- Source: Nokia Siemens Networks hiT 7300 hardware description, DCN section

## WorldCast Audemat FM Monitor

- PEN: 5299. IANA lists WorldCast Systems, formerly Audemat.
- Model OID: the FM Monitor 10.9.x manual prints `sysSystemType` `1.3.6.1.4.1.5299.15.17.1.7.0`.
- Serial OID: the same manual prints `sysSerialNumber` `1.3.6.1.4.1.5299.15.17.1.6.0`.
- Firmware OID: the same manual prints `sysVersionSoftware` `1.3.6.1.4.1.5299.15.17.1.4.0`.
- Other useful OIDs: trap `equipmentOn` includes those three identity objects. The manual prints monitored-value column `1.3.6.1.4.1.5299.15.17.1.12.4.11.1.2.1.3`. A Zabbix template named Discovery Audemat, described as Audemat FM Monitor Silver, polls channel discovery and levels under `1.3.6.1.4.1.5299.15.18.1.12.4`. Those Zabbix OIDs are already indexed in `OID/W/Worldcast Systems/OIDS.csv`.
- SNMP versions: the manual lists SNMPv1 and SNMPv2c, including GETBULK, traps, and informs.
- Notes: The 10.9.x manual and the Zabbix template use different product branches, `15.17` and `15.18`. Confirm the live branch on a walk before using either serial OID. The manual says the MIB downloads from the device. A public MIB file was not retrieved. Control Silver identity OIDs remain under `1.3.6.1.4.1.5299.1.1`.
- Source: https://www.manualslib.com/manual/1625302/Worldcast-Systems-Audemat-Fm-Monitor.html
- Source: https://github.com/zabbix/community-templates/blob/main/SCADA_IoT_Energy_Home_Automation_Industrial_monitoring/template_audemat_fm_monitor/6.0/template_audemat_fm_monitor.yaml

## Media Excel Hero

- PEN: 27593. IANA lists Media Excel, Inc.
- Notes: The DataMiner Hero Management System connector uses SNMP port 161 with default communities `public` and `private`, and uses SOAP for groups, devices, channels, and events. The connector page does not print a sysObjectID, serial OID, or MIB filename. No public Media Excel MIB was found. The Observium module named Hero is Inveo enterprise 42814 and is not a Media Excel classifier.
- Source: https://docs.dataminer.services/connector/doc/Media_Excel_Hero_Management_System.html
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## Vislink and Nucomm microwave

- PEN: 12243 Vislink PLC. 28423 Nucomm Inc.
- Notes: NewsCaster VT2 manuals list RS-232/RS-485 remote control and an Ethernet remote jack, and they do not mention SNMP. ChannelMaster TX1 and TX7 manuals list serial remote control and do not mention SNMP. The Nucomm product guide lists Ethernet on NuLinx and CR6D and does not mention SNMP. No public Vislink or Nucomm MIB was found. Do not classify these radios from the enterprise number alone.
- Source: https://fccid.io/m/f39b36b630f7046521bcb4696bcd8a04404d10eef9adfcf806179c8e57180983.pdf
- Source: https://fccid.ai/m/977ee23096b53152a0044c24f707fcf8d1b94416b5acd7b650ad7e0a4a6f87c2.pdf
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## Scopus E1000 and E1720 encoders

- PEN: 4466. IANA lists Harmonic Video Network, formerly Tadiran Scopus.
- Notes: The SatService Scopus E1X00 driver says the E1000 expects community `E1000-` followed by the encoder IP address. The driver documents MPEG, BISS, video, audio, modulator, and fault pages, and it does not print numeric OIDs. Existing Scopus IRD rows remain the Harmonic identification rows.
- Source: https://satservicegmbh.de/files/satnms/doc/MNC/manual/device-driver-descriptions-scopus-e1x00-snmp.html

## Salzbrenner, Streambox, and Corning Optical Communications

- Salzbrenner: the INSPIration stage-management page lists an Error Manager that uses SNMP. No public MIB or numeric OID was found.
- Streambox: the Chroma quick-start guide describes a web status page and does not mention SNMP. No Streambox MIB was found.
- Corning Optical Communications: IANA lists PEN 13721. No public Corning optical MIB or sysObjectID was found. LANscape Limited is a different registrant, PEN 2304.
- Source: https://salzbrenner.com/en/products/stage-management-systems/
- Source: https://streambox.com/knowledgebase/chroma-full-duplex-2110-encoder-decoder-quick-start-guide
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## ServiceNow use

Classify NCS 1001, 1002, 1004, 1010, 1012, 1014, and 1020 on the Cisco product sysObjectID values above, then read the ENTITY-MIB chassis serial. Classify Cloud Xpress only after a walk shows Infinera chassis objects under PEN 21296, and read `chassisInstalledSerialNumber`. Do not classify a hiT 7300 shelf from the TNMS sysObjectID. For Audemat FM Monitor, read the serial object on the branch the walk actually returns, `15.17` or `15.18`. Classify Media Excel Hero only after a walk confirms PEN 27593. Do not classify Nucomm NewsCaster or ChannelMaster radios as SNMP devices from the manuals checked.
