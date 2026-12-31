# HP P2000, Intel SR servers, Rohde AEM100, and remaining iControl storage and headend notes

SNMP identification notes for ServiceNow Discovery. Numeric OIDs are recorded only when a checked source published them. Pull request #14 head `3fbb5c3b` was current before this commit. That branch updates HP MIB and OID files, including `H/HP/CPQSINFO-MIB.mib` and `OID/H/HP/OIDS.csv`, so this branch did not change those files. The `3fbb5c3b` commit indexes other vendor OID rows and does not add the HP, Intel, Rohde, CPI, Harmonic, Softel, or Trinix notes recorded here. PESA and the earlier intercom, router, optical, and facility notes were already on the remote branch in `1e69a51f`.

## HP StorageWorks P2000 G3 MSA

- PEN: 11. IANA lists Hewlett-Packard. The Insight serial objects used by the P2000 guide sit under Compaq enterprise 232.
- sysObjectID: the P2000 G3 MSA System SMU reference guide says the object identifier for P2000 G3 MSA Systems is `1.3.6.1.4.1.11.2.51`, where 51 is assigned for hpMSA.
- Model OID: the same guide names `cpqSiProductName` and gives the example `HP StorageWorks P2000 G3 FC`. The stored `CPQSINFO-MIB` assigns `cpqSiProductName` to `{ cpqSiSystemBoard 2 }`. `snmptranslate` resolved that object to `1.3.6.1.4.1.232.2.2.4.2`. The scalar instance is `.0`.
- Serial OID: the guide names `cpqSiSysSerialNum` and gives the example `3CL8Y40991`. The stored MIB assigns `cpqSiSysSerialNum` to `{ cpqSiAsset 1 }`. `snmptranslate` resolved that object to `1.3.6.1.4.1.232.2.2.2.1`. The scalar instance is `.0`.
- Other useful OIDs: the guide names `cpqSiSysProductId` with example `481321-001`. The stored MIB assigns that object to `{ cpqSiAsset 6 }`, which `snmptranslate` resolved to `1.3.6.1.4.1.232.2.2.2.6`. The guide also lists Fibre Alliance `connUnitSn` as the connectivity-unit serial number. The stored `FCMGMT-MIB` resolves `connUnitSn` to the column `1.3.6.1.3.94.1.6.1.8`.
- SNMP versions: the February 2012 guide says P2000 G3 MSA Systems allow SNMPv2c or SNMPv3. When SNMPv3 is enabled, SNMPv2c has access only to MIB-II common system information. An earlier guide page says the systems use SNMPv2c.
- Notes: The guide says the default read community is `public` and the default write community is `private`. The default notification level is none, which disables SNMP notification. Up to three trap hosts can be configured. The only SNMP-writable objects named by the guide are system contact, name, and location. Grass Valley iControl lists P2000 SAN Storage with plug-in `SNMP — HP P2000 SAN Storage`, order `IC-SNMP-199`. The checked iControl page does not print a P2000 MIB filename or numeric OID. Pull request #14 updates HP files, so these OIDs were not added to the HP OID index.
- Source: https://www.yumpu.com/en/document/view/10562379/hp-p2000-g3-msa-system-smu-reference-guide
- Source: https://www.manualowl.com/m/Hewlett-Packard/StorageWorks-P2000/Manual/83015?page=115
- Source: https://device.report/m/0af677b649dd3a66e8e77b59169533bc9df794985ecb6a64a88fdb82715d256c
- Source: H/HP/CPQSINFO-MIB.mib
- Source: F/Fcmgmt/FCMGMT-MIB.mib

## HP ProLiant DL-Series servers

- PEN: 11 for Hewlett-Packard. Insight objects use Compaq enterprise 232.
- Serial OID: the stored `CPQSINFO-MIB` defines `cpqSiSysSerialNum` `1.3.6.1.4.1.232.2.2.2.1` as the serial number of the physical system unit. The P2000 guide is the source that names that object for an HP storage product. The checked iControl page does not say the DL-Series plug-in reads that object.
- Other useful OIDs: the stored `CPQSM2-MIB` defines `cpqSm2CntlrBoardSerialNumber` `1.3.6.1.4.1.232.9.2.2.15` as the serial number of the Remote Insight or Integrated Lights-Out board. That value is the management-board serial, not the server chassis serial.
- Notes: Grass Valley iControl lists ProLiant DL-Series Enterprise Servers, new in iControl 5.00, with plug-in `SNMP — HP DL Series`, order `IC-SNMP-214`. The same guide lists an iTX HP DL370 G6 server under the Miranda iTX HP DL Series driver. The checked iControl pages do not print a DL-Series MIB filename, sysObjectID, or community default. Do not classify a ProLiant server from the P2000 sysObjectID `1.3.6.1.4.1.11.2.51`.
- Source: https://device.report/m/0af677b649dd3a66e8e77b59169533bc9df794985ecb6a64a88fdb82715d256c
- Source: H/HP/CPQSINFO-MIB.mib
- Source: H/HP/CPQSM2-MIB.mib

## Intel SR-Series server systems

- PEN: 343. IANA lists Intel Corporation. The stored module `INTEL-SERVER-BASEBOARD7` assigns `intel` to `{ enterprises 343 }` and `baseboardGroup7` to `1.3.6.1.4.1.343.2.10.3.5`.
- Model OID: the stored module defines `chassisPartNumber` as `{ chassisInformationGroup 12 }`. The repository Intel OID index already records that scalar as `1.3.6.1.4.1.343.2.10.3.5.200.12`.
- Serial OID: the stored module defines `chassisSerialNumber` as `{ chassisInformationGroup 13 }`, described as the serial number of the system. `snmptranslate` resolved the object to `1.3.6.1.4.1.343.2.10.3.5.200.13`. The scalar instance is `.0`. The Intel OID index already contains that row.
- Other useful OIDs: `chassisName` is `{ chassisInformationGroup 14 }`. `systemManagementInfoPlatformDescription` is `{ systemManagementSoftwareGroup 2 }`.
- Notes: Grass Valley iControl lists Intel SR-Series Server Systems with plug-in `SNMP — Intel SR-Series Server Systems`, order `IC-SNMP-201`. The checked iControl page does not print a MIB filename or community default. Intel says the baseboard MIB file `basebrd7_v5.mib` is installed with the Intel SNMP Subagent, and that the operating-system SNMP master agent community string must be configured before the subagent is used. The checked Intel pages do not print a factory community default for the SR-Series servers. The repository already stores `I/Intel/INTEL-SERVER-BASEBOARD7.mib`. Pull request #14 does not change Intel files. The Intel OID index was left unchanged because the serial and part-number rows are already present.
- Source: https://device.report/m/0af677b649dd3a66e8e77b59169533bc9df794985ecb6a64a88fdb82715d256c
- Source: https://www.intel.com/content/www/us/en/support/articles/000059055/server-products/server-boards.html
- Source: I/Intel/INTEL-SERVER-BASEBOARD7.mib
- Source: OID/I/Intel/OIDS.csv

## Rohde & Schwarz AEM100 and exciter

- PEN: 2566. IANA lists ROHDE & SCHWARZ GmbH & Co.KG.
- Notes: A 2009 TV Tech note says all AEM100 commands for automatic monitoring and instrument settings are available over an SNMP interface, and that the multiplexer is configured from a web browser. Grass Valley iControl lists the AEM100 Emission Multiplexer, new in iControl 4.40, with plug-in `SNMP — Rohde and Schwarz Aem100`, order `IC-SNMP-187`. The same listing includes a Rohde & Schwarz Exciter with plug-in `SNMP — Rohde and Schwarz Exciter`, order `IC-SNMP-186`. The checked iControl pages do not print an AEM100 or exciter MIB filename, numeric OID, or community default. No public AEM100 MIB file was retrieved. Do not classify an AEM100 from the stored XX8000 transmitter serial OID `1.3.6.1.4.1.2566.127.1.2.167.1.1.1.2`.
- Source: https://www.tvtechnology.com/equipment/rohde-schwarz-launches-rs-aem100
- Source: https://www.manualsdir.com/manuals/795995/grass-valley-icontrol-supported-devices-v2.html?page=71
- Source: https://device.report/m/0af677b649dd3a66e8e77b59169533bc9df794985ecb6a64a88fdb82715d256c

## CPI TL22CI

- PEN: 1414. IANA lists Communications & Power Industries, Satcom Division.
- Notes: The TL22CI datasheet lists RS-232 and RS-422/485 control, with Ethernet optional. A SatService driver note says the SuperLinear TWTA Ethernet interface uses port 50000 and the CIF protocol, and lists TL22CI among the supported models. That driver note does not mention SNMP. The CPI IMM-SNMP datasheet says the adapter converts SNMP commands to the CPI serial protocol and that the MIB is obtained from CPI. Grass Valley iControl lists the TL22CI, new in iControl 6.02, with plug-in `SNMP — CPI Amplifier TL22CI`, order `IC-SNMP-241`. The checked iControl page does not print a TL22CI MIB filename or numeric OID. No public CPI HPA MIB file was retrieved.
- Source: https://www.cpii.com/docs/datasheets/815/MKT-160%20TL22CI%202250%20W%20TWTA.pdf
- Source: https://www.cpii.com/docs/datasheets/288/mkt412.pdf
- Source: https://satservicegmbh.de/files/satnms/doc/MNC/manual/device-driver-descriptions-cpi-slpa.html
- Source: https://www.manualsdir.com/manuals/795995/grass-valley-icontrol-supported-devices-v2.html?page=19

## Harmonic CID-3100, HOA 8030, and ProView 2900

- PEN: 1563. IANA lists Harmonic Lightwaves. The stored `HARMONIC-INC-NSG9000-MIB` assigns `harmonicInc` to `{ enterprises 1563 }`.
- Notes: Grass Valley iControl lists CID-3100 Decryptor with plug-in `SNMP — Harmonic CID-3100`, order `IC-SNMP-105`; MAXLink HOA 8030 with plug-in `SNMP — Harmonic EDFA HOA8030`, order `IC-SNMP-100`; and ProView 2900 Receiver/Decoder with plug-in `SNMP — Harmonic ProView 2900`, order `IC-SNMP-119`. The checked iControl pages do not print MIB filenames or numeric OIDs for those three products. The ProView 2900 installation guide says the unit supports SNMP management on the 10/100 Base-T port, allows up to five trap destinations, and names trap parameters `GoingToReboot`, `AlarmOn`, `AlarmOff`, `SettingChanges`, `ModuleInserted`, and `ModuleRemoved`. The guide refers readers to a ProView 2900 MIB User Guidelines document and does not print numeric OIDs or factory community strings. The HOA 7100 manual says MAXLink amplifiers have an embedded SNMP agent for SNMP versions 1, 2, and 3, and that Harmonic MIB files for the HOA 7100 are compiled into the NMS. That manual page refers to default-access tables and does not print the community values in the fetched text. Do not apply HOA 7100 community notes to the HOA 8030, and do not apply NSG9000 serial notes to the CID-3100, HOA 8030, or ProView 2900 unless a walk shows that tree.
- Source: https://www.manualsdir.com/manuals/795982/grass-valley-icontrol-supported-devices-v1.html?page=22
- Source: https://www.yumpu.com/en/document/view/35073772/proviewtm-2900-series-of-installation-guide-tbc-integration
- Source: https://www.manualslib.com/manual/1167298/Harmonic-Proview-2900.html
- Source: https://www.manualslib.com/manual/1735821/Harmonic-Maxlink-Hoa-7100-Series.html?page=35
- Source: H/Harmonic/HARMONIC-INC-NSG9000-MIB.mib

## Softel vFlex

- PEN: no IANA registration was matched to the Florida Softel that made vFlex. IANA lists 23475 as Softel Group, which the existing Swift TX notes use for the UK subtitling company. IANA also lists 16649 Softel Systems Pty Ltd, 17723 Softel SA de CV, 42369 Softel ltd, and 48237 SOFTEL Corp. A vFlex walk should be checked before assigning any of those numbers.
- Notes: Grass Valley iControl lists the vFlex Multi-purpose HD Video Data Inserter as formerly manufactured by Softel, new in iControl 6.02, with plug-in `SNMP — Softel vflex`, order `IC-SNMP-254`. The guide names MIBs `SOFTEL-VFLEX-MIB` and `SOFTEL-GROUP-MIB`. Informational points named by the guide include `osPlatform`, `osVersion`, `processID`, and `processName`. The plug-in notes say the driver uses `generic.js`, traps are not supported, RFC 1213 is not supported, and the default read community is `public`. The default poll interval named by the notes is 15 seconds. The fetched guide text does not print numeric OIDs. GitHub and public MIB searches in this pass did not retrieve those Softel MIB files.
- Source: https://www.manualsdir.com/manuals/795995/grass-valley-icontrol-supported-devices-v2.html?page=48
- Source: https://www.manualsdir.com/manuals/795995/grass-valley-icontrol-supported-devices-v2.html?page=49
- Source: https://www.manualsdir.com/manuals/795995/grass-valley-icontrol-supported-devices-v2.html?page=50
- Source: https://www.iana.org/assignments/enterprise-numbers/?q=Softel
- Source: https://www.tvtechnology.com/news/ibc2009-softel-to-demo-vflex-hd-inserter

## Grass Valley Trinix NXT

- PEN: 4947. IANA lists Grass Valley USA, LLC.
- MAC OID: the Trinix NXT manual says the Broadlinx MAC address is shown in the SNMP section of the Configuration web display and is used for the SNMP license. The manual does not print a MAC OID.
- Other useful OIDs: the Trinix v2.4.1 manual publishes `gvgTtCfgIpAddress` `1.3.6.1.4.1.4947.2.1.3.3.1.2`, `gvgTtCfgCommunity` `1.3.6.1.4.1.4947.2.1.3.3.1.3`, and `gvgTtCfgEntryStatus` `1.3.6.1.4.1.4947.2.1.3.3.1.4`. It says at most five SNMP managers can be registered.
- Notes: The Trinix v2.4.1 and Trinix NXT v3.3.1 manuals say the SNMP agent is supplied with Broadlinx 2.2 and later, and that the agent is disabled by default. A hardware-address license key must be entered before the agent becomes active. The NXT manual says community names are entered on the Configure SNMP Manager IP Address page. The checked pages do not print a factory community default. Public copies of `GVG-ELEMENT-MIB` were not retrieved. Grass Valley iControl lists the Trinix router with an SNMP plug-in.
- Source: https://www.manualsdir.com/manuals/796763/grass-valley-trinix-v241.html?page=24
- Source: https://www.manualsdir.com/manuals/796763/grass-valley-trinix-v241.html?page=221
- Source: https://www.manualsdir.com/manuals/796763/grass-valley-trinix-v241.html?page=222
- Source: https://www.manualsdir.com/manuals/796807/grass-valley-trinix-nxt-v331.html?page=37

Classify a P2000 G3 from sysObjectID `1.3.6.1.4.1.11.2.51`, then read `cpqSiSysSerialNum.0` and `cpqSiProductName.0`. Classify an Intel SR-Series server only after a walk returns `baseboardGroup7`, then read `chassisSerialNumber.0`. Do not classify an AEM100, TL22CI, CID-3100, HOA 8030, ProView 2900, or vFlex from a sysObjectID that the checked sources did not print. Do not classify a Trinix router until the Broadlinx SNMP license is active.
