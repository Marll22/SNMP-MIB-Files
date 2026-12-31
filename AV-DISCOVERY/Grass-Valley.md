# Grass Valley

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

Grass Valley USA holds PEN 4947. Miranda Technologies, later part of Grass Valley, holds PEN 3872.

## Kaleido multiviewers

- PEN: 3872 is the Miranda enterprise used by the Kaleido MIB file names in the manuals. A Kaleido sysObjectID was not published in the sources checked.
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: the Kaleido-X manual says managers need KALEIDO-KX-MIB and MIRANDA-MIB, downloaded from `http://<multiviewer>/pub/KALEIDO-KX-MIB.mib` and `http://<multiviewer>/pub/MIRANDA-MIB.mib`. Kaleido-IP uses Kaleido-IP-MIB and MIRANDA-MIB. Kaleido-IP X310 and X110 health status is also offered on port 1161 with basebrd5_v1 and basebrd5_v2. The manual says Kaleido-X does not support GetBulk, and that GetBulk on kxVideoTable returns no such instance.
- SNMP versions: the manual discusses SNMP requests and traps on port 161. The Kaleido-X16 user manual and the Kaleido-X v7.80 manual both say the Community box contains `public` by default.
- Notes: Public copies of KALEIDO-KX-MIB, Kaleido-IP-MIB, and MIRANDA-MIB were not retrieved in this pass. GitHub code search for those module names returned no file. oidref lists Miranda Technologies Inc. at PEN 3872 and does not publish child objects for that enterprise.
- Source: https://www.manualsdir.com/manuals/796233/grass-valley-kaleido-x-v780.html?page=174
- Source: https://miranda.manymanuals.com/processors/kaleido-x16/user-manual-1903086/162

## iControl GSM for Densite and Imaging cards

- PEN: 3872
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: the iControl 6.02 manual documents the GSM alarm status poll form `1.3.6.1.4.1.3872.11.1.1.6.deviceID.slotID.statusIndex`. The example freeze-detect poll is `1.3.6.1.4.1.3872.11.1.1.6.12.9.100075`, returning normal(10000). deviceID and slotID are assigned by the application server and frame, so they are not fixed discovery identifiers.
- SNMP versions: the manual documents an SNMP agent and optional SNMPv3 user profiles. The GSM SNMP agent configuration page says the Community box default is `public`.
- Notes: The manuals say GSM-MIB.mib and MIRANDA-MIB.mib are available from Grass Valley technical support. Public copies were not retrieved.
- Source: https://www.manualsdir.com/manuals/795986/grass-valley-icontrol-v602.html?page=427
- Source: https://www.manualsdir.com/manuals/795986/grass-valley-icontrol-v602.html?page=432
- Source: https://www.manualsdir.com/manuals/795986/grass-valley-icontrol-v602.html?page=422

## K2 and Karrera

- PEN: 4947
- Notes: K2 manuals name gvg-reg, gvg-element, gvg-prod, gvg-drs, gvg-tcm, and gvg-manclient. The K2 Summit 10.1.3 MIB page names gvg-reg.mi2 (GVG-REG), gvg-element.mi2 (GVG-ELEMENT-MIB), gvg-prod.mi2 (GVG-PROD-REG), gvg-drs.mi2 (GVG-DRS-MIB), gvg-tcm.mi2 (GVG-TCM-MIB), and gvg-manclient.mi2 (GVG-MANCLIENT-MIB). The Karrera installation manual names gvg-reg last updated 200402190000Z, gvg-element last updated 200503230000Z, gvg-gcp last updated 200503240000Z, and gvg-vsm last updated 200503240000Z, and says those switcher MIBs come from Grass Valley Customer Support. The K-Frame Installation and Service Manual page 282 names the same four MIBs and prints gvg-vsm last updated 201304260000Z. That page says SNMP is optional and licensed, and it lists SNMP v1 and SNMP v2c. Public copies of those MIB files were not retrieved. The Grass Valley documentation host returned HTTP 403 to automated fetch. GitHub code search for GVG-REG and GVG-ELEMENT-MIB returned no file.
- Source: https://wwwapps.grassvalley.com/manuals/k2_summit_v10.1.3/core/x-cc/content/topic/k2/spec/r_MIBK2ClientGrassValleySpec.html
- Source: https://www.manualsdir.com/manuals/796140/grass-valley-k2-media-client-system-guide-v33.html?page=223
- Source: https://www.manualsdir.com/manuals/796372/grass-valley-karrera-video-production-center-installation-v41.html?page=266
- SNMP versions: the Karrera manual lists SNMP v1 and SNMP v2c. SNMP is optional and requires a license key tied to the frame System ID. An unlicensed frame still runs the minimal SNMP agent from the operating system.
- Serial OID: a public iControl supported-device guide prints control-panel serial `gcpPanelSerialNumber` `1.3.6.1.4.1.4947.2.6.1.1.4` and panel part number `gcpPanelPartNumber` `1.3.6.1.4.1.4947.2.6.1.1.5`. A frame serial OID was not printed in that guide.
- Other useful OIDs: the same guide prints `vsmModuleStatus` `1.3.6.1.4.1.4947.2.5.1.1.1.1.6`, `vsmThFanUnitStatus` `1.3.6.1.4.1.4947.2.5.1.1.2.1.1`, and `vsmIpAddress` `1.3.6.1.4.1.4947.2.5.1.3.1.1.2`.
- Kahuna: the checked Kahuna 9600 and 6400 installation manual does not mention SNMP. IANA 49844 is KAHUNA Ventures LLC. Do not classify a Kahuna switcher from 49844, and do not apply the Karrera VSM objects to Kahuna without a Kahuna source.
- Source: https://device.report/m/0af677b649dd3a66e8e77b59169533bc9df794985ecb6a64a88fdb82715d256c
- Source: https://www.manualslib.com/manual/1991449/Belden-Grass-Valley-K-Frame.html?page=282
- Source: https://wwwapps.grassvalley.com/docs/Manuals/switchers/kahuna_9600/13-06514-040_Kahuna_Makerik_9600_and_6400_Installation_Manual_Iss_9_Rev_3.4.pdf

## Trinix

- PEN: 4947
- Other useful OIDs: the Trinix v2.4.1 manual publishes gvgTtCfgIpAddress 1.3.6.1.4.1.4947.2.1.3.3.1.2, gvgTtCfgCommunity 1.3.6.1.4.1.4947.2.1.3.3.1.3, and gvgTtCfgEntryStatus 1.3.6.1.4.1.4947.2.1.3.3.1.4 in GVG-ELEMENT-MIB. It says at most five SNMP managers can be registered.
- Notes: The Trinix v2.4.1 and Trinix NXT v3.3.1 manuals say the SNMP agent ships with Broadlinx 2.2 and later and is disabled by default. A MAC-based license key is required. The Broadlinx MAC address is shown on the SNMP configuration page. The checked pages do not print a factory community default.
- Source: https://www.manualsdir.com/manuals/796763/grass-valley-trinix-v241.html?page=221
- Source: https://www.manualsdir.com/manuals/796763/grass-valley-trinix-v241.html?page=222
- Source: https://www.manualsdir.com/manuals/796807/grass-valley-trinix-nxt-v331.html?page=37

## iControl Application Server and iTX

- PEN: 3872 for the iControl notes. PEN 4947 is Grass Valley USA, LLC.
- Notes: The iControl 6.02 manual says a customized Net-SNMP agent runs by default on the Application Server and is polled on UDP port 1161. The supported-device guide lists default read and write communities `public` for that driver. The iTX Supermicro driver uses Supermicro health MIBs under enterprise 10876 with default read community `public`. Do not classify an iTX channel from the Supermicro health tree alone.
- Source: https://www.manualsdir.com/manuals/795986/grass-valley-icontrol-v602.html?page=435
- Source: https://device.report/m/0af677b649dd3a66e8e77b59169533bc9df794985ecb6a64a88fdb82715d256c

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware. The GSM status OID includes runtime device and slot indexes, so it is a monitoring poll, not a classifier.

## Imagestore 750, AMS Express, and AMPP

- Imagestore 750: the v3.0.1 manual says the unit does not permit SNMP control and does send traps. MIBs `IMAGESTORE-MIB.txt` and `MIRANDA-MIB.txt` can be copied from `/usr/share/snmp/mibs/` on the unit. Public copies were not retrieved, and the manual does not print numeric OIDs. PEN 3872 is the Miranda enterprise used by the related Kaleido notes.
- AMS Express: the 1.5 help page says MIBs are at `/usr/share/snmp` and that the operator enters a community string. No factory community or numeric OID was printed. The documentation host returned HTTP 403 to automated fetch.
- AMPP: the architecture note and the DataMiner AMPP Manager connector describe HTTPS and workload APIs. The checked sources do not mention SNMP.
- Source: https://www.manualsdir.com/manuals/796026/grass-valley-imagestore-750-v301.html?page=169
- Source: https://wwwapps.grassvalley.com/manuals/ams_express_v1.5/core/x-cc/content/topic/ams/config/t_amsx_SNMPConfig.html
- Source: https://www.grassvalley.com/wp-content/uploads/2025/01/AMPP-System-Architecture.pdf

## Kayenne

- PEN: 4947
- Notes: The Kayenne installation manual for software 4.0 says SNMP is optional and licensed to the frame System ID. It names `gvg-reg`, `gvg-element`, `gvg-gcp`, and `gvg-vsm`, and says the frame system information includes serial number and software revision. Numeric OIDs for those frame fields were not printed. The existing Karrera panel serial OID may be used only after a walk confirms the Kayenne panel answers it.
- Source: https://manualzz.com/doc/65926060/grass-valley-kayenne-installation-and-service-manual

## 7600 SPG

- PEN: 4947. The iControl guide names Trilogy-MentorXL-MIB. IANA 32161 is Trilogy Communications Ltd.
- Notes: The 2019 iControl supported-device guide names HOST-RESOURCES-MIB and Trilogy-MentorXL-MIB. Plug-in defaults printed by the guide are read community public, write community public, and poll interval 10 seconds. Numeric OIDs were not printed. No public Trilogy-MentorXL-MIB was retrieved.
- Source: https://device.report/m/0af677b649dd3a66e8e77b59169533bc9df794985ecb6a64a88fdb82715d256c

## GeckoFlex 8900NET

- PEN: 4947
- Notes: The 8900NET v4.4.0 manual says modular MIB files are on `ftp://ftp.grassvalley.com/modular/MIB`. A listing of that FTP path from this environment failed. The 8972PX manual says MIB version 2.0.0 is required with 8900NET software 4.2.0 or later. Numeric OIDs were not printed.
- Source: https://www.manualsdir.com/manuals/795688/grass-valley-8900net-v440.html?page=33
- Source: https://www.manualsdir.com/manuals/795748/grass-valley-8972px.html?page=79

## Densite 3+ CPU-ETH2

- PEN: 3872
- Notes: The Densite 3+ FR1 manual says the CPU-ETH2 card can act as an SNMP agent and send traps to up to three targets after Activate SNMP Agent is selected. Host name and MAC address are shown in the controller menu. Numeric OIDs were not printed.
- Source: https://www.manualslib.com/manual/1996424/Belden-Miranda-Densite-3Plus-Fr1.html?page=34

## Encore

- PEN: 4947
- SNMP versions: the Encore installation and service manual says SNMP messages conform to SNMPv1 and SNMPv2c.
- Notes: The SNMP agent is optional and disabled by default. A license key is issued against the System Controller Device ID. Redundant controllers each need a unique key. Third-party managers need `GVG-ELEMENT-MIB`, `GVG-REG-MIB`, `THOMSON-MATRIX-MIB`, and `GVG-ENCORE-SCB-MIB.mi2`. Public copies were not retrieved. Factory community default was not printed on the fetched licensing pages.
- Source: https://manualzz.com/doc/1349290/grass-valley-encore-control-system-service-manual

## K-Frame community and traps

- PEN: 4947
- Notes: K-Frame manual page 286 says that if the `public` community is not used, the operator enters the community name. Up to three trap destinations can be entered. Page 284 says the SNMP license is tied to the frame System ID and covers associated control panels. Page 287 names traps including `vsmPowerSupplyStatusChange` and `gvgElStateChange`. Numeric trap OIDs were not printed. The datasheet names license `K-FRM-LIC-SNMP`.
- Source: https://www.manualslib.com/manual/1991449/Belden-Grass-Valley-K-Frame.html?page=286
- Source: https://www.manualslib.com/manual/1991449/Belden-Grass-Valley-K-Frame.html?page=287

## Karrera public community and K-Frame default IPs

- PEN: 4947
- Notes: Karrera installation manual page 270 says that if the `public` community is not used, the operator enters the community name. The K-Frame planning guide prints factory default Video Processor CPU IP `192.168.0.170`. The Kahuna Maverik user manual and the Kahuna installation manual extracted text do not mention SNMP.
- Source: https://www.manualsdir.com/manuals/796372/grass-valley-karrera-video-production-center-installation-v41.html?page=270
- Source: https://wwwapps.grassvalley.com/docs/Planning_Guides/switchers/kayenne/071-8875-04_K-FrameIPG.pdf

## NV8500 series SNMP recheck

- Notes: The NV8500 Series User's Guide UG0034-09 extracted text does not mention SNMP. The manualsdir configuration page describes MRC and NV9000-SE and does not mention SNMP. Do not invent an NV8500 community string.
- Source: https://www.manualslib.com/manual/937182/Grass-Valley-Nv8500-Series.html

## Kaleido Software v14.2 community

- PEN: 3872
- Notes: The Kaleido Software User's Manual v14.2 says the SNMP Community box contains `public` by default. The manual covers Kaleido-Modular and Kaleido-Modular-X as well as Kaleido-X.
- Source: https://manuals.plus/m/ca5b93429ae579f82c459ca94bcb38ea67192d425c13a521738b843fba7080d0

## NV9000 SNMP agents

- PEN: 14906
- Notes: NV9000-SE Utilities v5.0 names four SNMP agents and points to application note AN0012-03. The fetched page does not print a factory community.
- Source: https://www.manualsdir.com/manuals/796583/grass-valley-nv9000-se-v50.html?page=125

## K2 SAN communities and GV Node CPU-ETH3

- PEN: 4947 for K2 SAN. Densite and GV Node notes use PEN 3872.
- Notes: The K2 SAN Installation and Service Manual page 160 says the RAID storage device defaults to SNMP community `public`. Page 65 says the default GigE switch community `public` already has the RW permissions NetCentral requires. The GV Node CPU-ETH3 manual says the card can act as an SNMP agent with up to three trap managers. The checked CPU-ETH3 pages do not print a community default.
- Source: https://www.manualsdir.com/manuals/796212/grass-valley-k2-summit-storage-area-network-installation.html?page=160
- Source: https://www.manualslib.com/manual/1976833/Belden-Grass-Valley-Gv-Node.html?page=56

## K2 client SNMP setup and LDX 100 recheck

- PEN: 4947
- Notes: The 2012 K2 SAN manual says the client Windows password defaults to `adminK2` and that SNMP trap destinations are set with standard Windows procedures. The K2 System Guide names client MIBs including `gvg-manclient.mi2`. The LDX 100 user's guide extracted text does not mention SNMP.
- Source: https://www.manualsdir.com/manuals/796197/grass-valley-k2-summit-3g-10gv2-storage-area-network-installation-v81.html?page=232
- Source: https://www.manualsdir.com/manuals/796163/grass-valley-k2-system-guide-v90.html?page=257

## Kayenne public community and Karrera v7 procedure

- PEN: 4947
- Notes: The Kayenne installation manual and the Karrera K-Frame installation manual v7.0 both say that if the `public` community is not used, the operator enters the community name. Up to three trap destinations can be entered. The Karrera v7.0 manual says the Menu Panel Processor uses Windows SNMP and has no unique Grass Valley MIB entries or traps.
- Source: https://manualzz.com/doc/65926060/grass-valley-kayenne-installation-and-service-manual
- Source: https://wwwapps.grassvalley.com/docs/Manuals/switchers/karrera/071-8880-04_Karrera_Inst_Service_Manual_v7.0.pdf
