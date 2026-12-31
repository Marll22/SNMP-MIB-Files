# Media servers, adapters, and broadcast follow-ups

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## Roland V-160HD

- Notes: The V-160HD remote control guide documents LAN control on the LAN CONTROL port and RS-232. LAN control uses a 4-digit password and MIDI SysEx wrappers. The checked manuals and support article do not document SNMP or a MIB.
- Source: https://support.roland.com/hc/en-us/articles/7816887053083-V-160HD-LAN-and-RS-232-Control-Tips
- Source: https://static.roland.com/assets/media/pdf/V-160HD_Control_eng06_W.pdf

## Dataton WATCHOUT

- Notes: WATCHOUT 7 documentation describes an HTTP REST API on port 3019 and a legacy TCP/UDP protocol. The checked pages do not document SNMP or a WATCHOUT MIB. Node health is shown in the Producer Nodes window.
- Source: https://docs.dataton.com/watchout-7/external_protocol/external_protocol.html
- Source: https://docs.dataton.com/guide/watchout/external-control/http-rest-api.html

## Resolume Arena

- Notes: Resolume documents a REST API and WebSocket on the built-in web server, default port 8080 for Arena and Avenue, and OSC on UDP port 7000. The checked support pages do not document SNMP or a MIB.
- Source: https://resolume.com/support/en/restapi
- Source: https://resolume.com/support/en/osc

## Modulo Pi

- Notes: Modulo Player and Modulo Kinetic manuals document OSC, Art-Net, MIDI, TCP/IP, WebSocket, and HTTP. The checked manuals do not document SNMP or a MIB.
- Source: https://support.modulo-pi.com/modulo-kinetic-manual/v6/en/topic/modulo-remote
- Source: https://impact-even.com/userfiles/files/telechargement/video/modulopi_moduloplayerpro_manuel.pdf

## Video Clarity RTM

- PEN: 35520, Video Clarity
- SNMP versions: DataMiner connector uses SNMP port 161
- Notes: The DataMiner connector defaults are get community `public` and set community `private`. The connector notes say the first SNMP command after startup must be a set to `rtmonConnectRTMControl`. Status values named by the connector include video impairments, audio impairments, dropped frames, and temperatures for the motherboard, CPU, and video cards. No public MIB file or numeric OID was retrieved.
- Source: https://docs.dataminer.services/connector/doc/Video_Clarity_RTM_System.html
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## CTE Digital Broadcast

- PEN: 28596, CTE Digital Broadcast s.r.l.
- SNMP versions: the 2009 catalogue lists SNMP Agent version 2 on the transmitter remote-control interface
- Notes: The catalogue says transmitters can be monitored by web, SNMP, RS-232, and RS-485. No public CTE MIB file or numeric OID was found.
- Source: https://theantennasite.com/archive/pictures/belgium/local/donated/CenturyCenter/cte_digital_broadcast_2009.pdf
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## Rosendahl Studiotechnik

- PEN: 66795, Rosendahl Studiotechnik GmbH
- SNMP versions: the nanosyncs n3 product listing says SNMPv2c monitoring over the management network
- Notes: The downloads page lists firmware, the manual, and a TCP API guide. The API uses TCP port 8050. No public Rosendahl MIB file or numeric OID was found.
- Source: https://www.thomann.de/de/rosendahl_nanosyncs_n3.htm
- Source: https://rosendahl-studiotechnik.com/downloads/
- Source: https://rosendahl-studiotechnik.com/dl/api_guide.pdf

## Videolarm

- PEN: 17935, Videolarm, Inc.
- Notes: No public Videolarm MIB file or numeric OID was found. Videolarm is associated with Pelco. The Pelco VideoXpert MIB already indexed in this catalog is a separate module.
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## Advanced Broadcast Components

- PEN: 24484, Advanced Broadcast Components Ltd.
- Notes: The 4T2 Content Analyser page says the product has full SNMP support following the DVB MIB, including traps. October 2017 notes say a revised SNMP control mechanism shipped a new MIB set in the installer. The public download page lists manuals and the installer, not a standalone MIB file. The Content Analyser manual says `SNMPEnabled=0` disables SNMP and reads settings from `oid.ini`. No numeric OID was printed in the manual pages checked.
- Source: http://www.adcocom-broadcast.com/4T2-Content--Analyser/4t2-content--analyser.html
- Source: http://www.adcocom-broadcast.com/News/news.html
- Source: http://www.adcocom-broadcast.com/Download/4T2SWManualContent-AnalyserEN.pdf

## BFE KSC CORE

- PEN: 23120, BFE Studio and Media Systems GmbH
- Notes: KSC CORE documentation says a dedicated server unit adds SNMP monitoring of system components. The DataMiner connector defaults are get community `public` and set community `private`. The connector pages name system description, controller status, interfaces, processes, devices, and SNMP devices. No public BFE MIB file or numeric OID was found. KSC SinAlarm receives SNMP traps or API status messages.
- Source: https://www.bfe.tv/en/losungen-produkte/ksc-core
- Source: https://docs.dataminer.services/connector/doc/BFE_KSC_CORE.html
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## Microvideo

- PEN: 33291, Microvideo Ltd
- Notes: Series 300 product notes describe web configuration. No public Microvideo MIB file or numeric OID was found. oid-info shows no registered sub-nodes under 33291.
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers
- Source: https://oidref.com/1.3.6.1.4.1.33291

## L-S-B Broadcast Technologies

- PEN: 37411, L-S-B Broadcast Technologies GmbH
- Notes: L-S-B Virtual Studio Manager was integrated into Lawo. Lawo vSNMP is an SNMP manager for VSM and can upload third-party MIB files. No public L-S-B MIB file or numeric OID was found.
- Source: https://www.fast-and-wide.com/faw-news/fast-news/7799-l-s-b
- Source: https://lawo.com/products/vsmsnmp/
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## DVS CLIPSTER

- PEN: 33381, DVS Digital Video Systems AG
- Notes: CLIPSTER configuration documentation describes the configuration tool. The checked manuals do not publish an SNMP MIB. No public DVS MIB file was found.
- Source: http://www.dvsus.com/gold/clipster/documentation/CLIPSTER_Configuration_Tool.pdf
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## Nextwave Broadcast

- PEN: 68111, Nextwave Broadcast B.V.
- Notes: No public Nextwave Broadcast MIB file or numeric OID was found.
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## IPVideo Corporation

- PEN: 59703, IPVideo Corporation
- Notes: HALO sensor manuals checked in search results do not document SNMP. No public IPVideo MIB file was found.
- Source: https://device.report/ipvideo
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers
