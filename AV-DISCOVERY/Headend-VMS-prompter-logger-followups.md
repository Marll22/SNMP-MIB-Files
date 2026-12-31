# Headend, VMS, prompter, logger, and monitor follow-ups

SNMP identification notes for ServiceNow Discovery. Numeric OIDs are recorded only when a checked source published them. Pull request #14 head `2310d395` was current at the start of this pass. That commit reindexed non-AV OID files and also changes `OID/README.md`, so this branch did not modify those files. PESA and the earlier intercom, router, optical, and facility notes were already on the remote branch in `95220e78`.

## ASTRO Strobel headend controllers

- PEN: 22886. IANA lists Astro Bit GmbH, formerly Astro Strobel Kommunikationssysteme GmbH.
- Notes: The X-BC 4 / U 953 manual says SNMP can be enabled, that hardware, signal, and temperature faults can send traps, and that a trap community and trap sinks are configured on the SNMP page. The U 100-C manual says the SNMP MIBs area can download the ASTRO Strobel MIB and the AstroStrobel-Edge-CTRL MIB. A 2025 monitoring note says the BC4 web interface offers a ZIP of `AstroStrobel*.mib` files and names object `bc4DynamicNIT` in `AstroStrobel-Buscontroller.mib` as an Integer state. That note does not print a numeric OID. GitHub code search for `AstroStrobel-Buscontroller`, `bc4DynamicNIT`, and `AstroStrobel-EdgeCTRL` returned no file. The public ASTRO-Strobel GitHub organization does not host those MIB files. The fetched manuals do not print a default community or a numeric serial OID.
- SNMP versions: the X-BC 4 manual says supported SNMP versions depend on the software release.
- Source: https://astro-bit.shop/wp-content/uploads/2025/08/ba_x-bc4_-_u_953_de.pdf
- Source: https://www.manualslib.com/manual/1614264/Astro-U100-C.html
- Source: https://sete.at/en/posts/monitoring-a-tv-headend/

## SeeTec and Qognify Cayuga

- PEN: 23151. IANA lists SeeTec Communications GmbH & Co. KG. Qognify PEN 46907 is already recorded separately.
- Notes: The Cayuga brochure lists SDK, gateway, analytics, event, and OPC UA interfaces. The fetched brochure text does not mention SNMP or a MIB. Qognify Umbrella is described as a web platform for monitoring distributed Cayuga servers and cameras. No public SeeTec or Cayuga MIB was found.
- Source: https://netcamcenter.com/media/documents/SeeTec/Qognify_ProductBrochure_CAYUGA_EN_01-5.pdf
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## Network Optix Nx Witness

- PEN: no IANA registration under the Network Optix or Nx Witness name was found.
- Notes: Network Optix support staff wrote in 2020 that health metrics in release 4.1 are available through the REST API and not through SNMP. A June 2026 comment on the same thread still asks for SNMP. The current health-monitoring article says metrics are retrieved with `GET /rest/v4/metrics/manifest`, `/values`, `/rules`, and `/alarms` on the media server, and the built-in API tool is at port 7001. No Nx Witness MIB or sysObjectID was found.
- Source: https://support.networkoptix.com/hc/en-us/community/posts/115008345808-SNMP-monitoring
- Source: https://support.networkoptix.com/hc/en-us/articles/32895540770711-Monitor-System-health

## Tiger Technology shared storage

- PEN: 64794. IANA lists Tiger Technology.
- Notes: The Tiger Store 2.9.1 administration guide describes metadata control, web administration, and connectivity monitoring. The fetched guide text does not mention SNMP or a MIB. No public Tiger Technology MIB was found.
- Source: https://help.tiger-technology.com/tiger-store/Tiger_Store_2.9.1_Administration_Guide.pdf

## Magni Systems waveform monitors

- PEN: no IANA registration under the Magni Systems name was found. IANA 10305 is Magnifix Sdn Bhd, 16968 is Magnifire, and 59470 is magniX. Those numbers are not used here.
- Notes: The AVM-510A operator manual describes RS-232 remote control and LOGBOOK II software over a LAN or WAN. The fetched manual text does not mention SNMP. The datasheet lists Ethernet IEEE 802.3i. No Magni MIB was found.
- Source: https://assets.tequipment.net/assets/1/26/Documents/AVM-510A_manual.pdf
- Source: https://assets.tequipment.net/assets/1/26/Documents/MagniProduct_datasheet.pdf

## Sine Systems RFC-1/B and RAK-2

- PEN: no IANA registration under the Sine Systems name was found.
- Notes: The RFC-1/B product page describes telephone DTMF control and optional RS-232, modem, and printer adapters. The RAK-2 manual says the embedded RFC-1 talks to the RAK-2 over a serial data stream and that the RAK-2 provides the web interface, email, and network functions. The fetched RAK-2 manual text does not mention SNMP.
- Source: https://sinesystems.com/products/rfc1.shtml
- Source: https://www.sinesystems.com/support/manuals/pdf/rak2_doc.pdf

## Fagor Electrónica headends and optical transmitters

- PEN: no IANA registration under the Fagor Electrónica name was found.
- Notes: The SCM 8000 / LPU-ETH 8000 pages describe PC programming over Ethernet, default address 172.16.255.8, and a CAN bus to the headend modules. The fetched LPU and MCU pages do not mention SNMP. The ROT-510S and ROT-506 datasheets say the RJ45 interface supports SNMP and WEB remote management. Those datasheets do not print a MIB filename, community, or numeric OID. No public Fagor MIB was found.
- Source: https://www.manualslib.fr/manual/684650/Fagor-8000-Serie.html?page=6
- Source: https://www.fagorelectronica.com/site/assets/files/15881/mcu-39.pdf
- Source: https://www.fagorelectronica.com/site/assets/files/16280/rot510s.pdf
- Source: https://www.fagorelectronica.com/site/assets/files/16264/rot.pdf

## BriefCam

- PEN: no IANA registration under the BriefCam name was found.
- Notes: The BriefCam 2024 R2 installation guide recommends Prometheus and Grafana for large-scale monitoring and Graylog for centralized logging, and says the Prometheus and Grafana scripts are obtained from BriefCam Support. The fetched guide text does not mention a BriefCam MIB or SNMP agent. A VA TRM page lists SNMP as an authorized protocol for the BriefCam tool record; that page is an authorization listing, not a BriefCam MIB.
- Source: https://doc.milestonesys.com/briefcam/briefcam-installation-guide/2024r2/en/logging-and-monitoring

## Teleprompters: Listec, Portaprompt, Autocue, and QTV

- PEN: no IANA registration was found for Listec, Portaprompt, Autocue, or QTV.
- Notes: A 2012 Autocue brochure, which also uses the QTV name in the Americas, describes QMaster/QBox IP prompting and newsroom interfaces including MOS and FTP. The fetched brochure text does not mention SNMP. Listec product pages describe MOS newsroom software and Ethernet prompters. The fetched Listec text does not mention SNMP. Portaprompt is listed as a sales and hire company for Autocue equipment. Autoscript and CueScript remain documented in the earlier prompter notes; their fetched manuals still do not list SNMP.
- Source: http://toneart-dev.blackrock-it-solution.de/wp-content/uploads/2016/08/autocue-teleprompters-brochure-2012-datenblatt.pdf
- Source: https://www.bhphotovideo.com/c/product/1096078-REG/listec_teleprompters_lt_pronews_hc_1m_newsroom_prompting_software_with.html
- Source: https://www.4rfv.co.uk/directory/55x1/camera-prompting-equipment

## Lightcraft Technology Previzion

- PEN: no IANA registration under the Lightcraft name was found.
- Notes: An archived Previzion specification summary lists lens-metadata protocols, tracking, genlock, and timecode. The fetched summary does not mention SNMP. The live Lightcraft site was reported as a placeholder. No Previzion MIB was found.
- Source: https://stagecraftatlas.com/archive/light-craft-technologies-tracking-rigs/

## mAirList and RadioDJ

- PEN: no IANA registration was found for mAirList or RadioDJ.
- Notes: The mAirList product page says the integrated REST server accepts HTTP commands and returns playlist and player state. A third-party integration note says the REST interface default port is 9300. RadioDJ documentation describes a Now Playing export and a REST Server plugin. The fetched pages do not mention SNMP or a MIB.
- Source: https://www.mairlist.com/en/products/radio-automation/
- Source: https://www.radiodj.ro/getting-started-with-radiodj

## Actus Digital compliance loggers

- PEN: 36558. IANA lists Actus Digital. IANA 30005 is Actus Networks Ltd. and is not used for Actus Digital loggers.
- Notes: Actus product notes say QoE and QoS alerts can be sent by email, SMS, and SNMP. The Skyline DataMiner Actus Logger connector polls SNMP port 161, reads recorded channel names, and captures traps. The connector setup page prints Get community default `public` and Set community default `private`. Those strings are connector defaults, not a published Actus factory default. No public Actus Digital MIB or numeric OID was found.
- Source: https://docs.dataminer.services/connector/doc/Actus_Logger.html
- Source: https://theiabm.org/news/actus-digital-showcases-new-ott-streamwatch-for-24-7-quality-assurance-monitoring-and-recording-of-native-hls-streams-at-nab/
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## Digital Forecast HDLive3000 NIM

- PEN: 22706. IANA lists DIGITAL FORECAST Corporation. IANA 22705 is DIGICAST Inc. and is not used here.
- Notes: The HDLive3000 NIM product text says the module provides a 100Base-T Ethernet port based on the SNMP protocol for remote control and monitoring of HDLive3000 modules. The Digital Forecast download page lists brochures, firmware, and manuals. No MIB filename or numeric OID was found.
- Source: https://www.komachine.com/en/companies/digital-forecast/products/86103-network-interface-modules
- Source: http://www.dfcast.co.kr/dfcast/bbs/board.php?bo_table=down

## Modulation Index StreamS

- PEN: 49082. IANA lists Modulation Index, LLC.
- Notes: The StreamS 3123 brochure lists management control as SNMP, Remote Desktop, dedicated application control, IPMI 2.0, and HTML5 iKVM. The brochure does not print a MIB filename or numeric OID. No public Modulation Index MIB was found. Orban OPTIMOD-PCn software is optionally bundled with StreamS; that Orban agent is recorded separately.
- Source: https://www.indexcom.com/streams/brochure/StreamS_Brochure_3123.2.202007_white.pdf
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## Opticum AX receivers

- PEN: no IANA registration under the Opticum name was found.
- Notes: The AX 4K HD51 is described as a Linux Enigma2 satellite receiver. The fetched product text does not mention SNMP or a headend MIB.
- Source: https://www.linuxsat-support.com/thread/113755-opticum-ax-4k-uhd-box-hd51/

## WorldCast Audemat FM Probe

- PEN: 5299. IANA lists WorldCast Systems, formerly Audemat.
- Model OID: the FM Probe 1.2.x manual prints `sysSystemType` `1.3.6.1.4.1.5299.15.28.1.7.0`.
- Serial OID: the same manual prints `sysSerialNumber` `1.3.6.1.4.1.5299.15.28.1.6.0`.
- Firmware OID: the same manual prints `sysVersionSoftware` `1.3.6.1.4.1.5299.15.28.1.4.0`.
- Other useful OIDs: `sysconfigRevision` `1.3.6.1.4.1.5299.15.28.1.1.0`, `sysSystemName` `1.3.6.1.4.1.5299.15.28.1.2.0`, `sysSystemDescription` `1.3.6.1.4.1.5299.15.28.1.3.0`, and `sysVersionHardware` `1.3.6.1.4.1.5299.15.28.1.5.0`. The channel table starts at `channelID` `1.3.6.1.4.1.5299.15.28.1.8.1.1.1`. The manual prints both `channelmonitoringDuration` and `Channelpriority` as `1.3.6.1.4.1.5299.15.28.1.8.1.1.8` and does not print a `.9` column. Confirm those two names on a walk before using either one.
- SNMP versions: the manual lists SNMP port 161 and trap port 162.
- Notes: The MIB downloads from the unit System menu, SNMP/SMTP submenu. A public MIB file was not retrieved. GitHub code search for `1.3.6.1.4.1.5299.15.28` returned no file. FM Monitor identity OIDs remain under `15.17` and `15.18`. Control Silver identity OIDs remain under `1.3.6.1.4.1.5299.1.1`.
- Source: https://www.manualslib.com/manual/2288127/Worldcast-Systems-Audemat-Fm-Probe.html?page=56
- Source: https://www.manualslib.com/manual/2288127/Worldcast-Systems-Audemat-Fm-Probe.html?page=57
- Source: https://www.manualslib.com/manual/2288127/Worldcast-Systems-Audemat-Fm-Probe.html?page=58
- Source: https://www.readkong.com/page/audemat-fm-probe-user-manual-software-version-1-2-x-8377063

## Orban OPTIMOD-PCn 1600

- PEN: 41877. IANA lists Orban.
- Notes: The OPTIMOD-PCn 1600 manual says `orban1600.mib` is installed with the software, that the SNMP agent is disabled by default, and that the default read community is `PUBLIC` and the default write community is `PRIVATE`. The same manual also prints the heading `SNMP Support [SNMP is not supported in v0.9x software.]` and later says SNMP is not supported in v0.9 software. The fetched pages do not print numeric OIDs. `ftp://ftp.orban.com/` still returns FTP 425 on the data connection from this host, so the MIB was not downloaded. Existing 8700 OIDs remain in `OID/O/Orban/OIDS.csv`.
- Source: https://todofm.com/wp-content/uploads/2022/04/ORBAN-OPTIMOD-PCn-1600.pdf
- Source: https://sonifex.au/wp-content/uploads/2021/07/Optimod-PCn_1600_1601_1602_0.9.18_Operating_Manual.pdf

## Chyron PRIME recheck

- PEN: 20486. The PRIME user guide fetched in this pass lists automation interfaces gRPC, Intelligent Interface, VDCP, PBus, and UDP. The fetched guide text does not mention SNMP. The existing PRIME row remains without a published sysObjectID.
- Source: https://help.chyron.com/hc/en-us/article_attachments/31869337981716

## Classification

Classify an Audemat FM Probe from PEN 5299 and the `15.28` identity objects, and read `sysSerialNumber` `1.3.6.1.4.1.5299.15.28.1.6.0`. Do not reuse the FM Monitor `15.17` or `15.18` serial OIDs for an FM Probe. Do not classify Actus Digital from PEN 30005. Do not classify ASTRO, Fagor ROT, Digital Forecast, Actus Digital, or Modulation Index StreamS from a sysObjectID in this catalog; those sources did not publish one. Do not treat Nx Witness, Cayuga, Tiger Store, Magni, Sine Systems, BriefCam, Listec, Autocue, Lightcraft, mAirList, or RadioDJ as SNMP devices from the sources checked.
