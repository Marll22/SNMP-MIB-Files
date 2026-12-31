# Paging, VMS, headend, and satcom follow-ups

SNMP identification notes for ServiceNow Discovery. Numeric OIDs are recorded only when a checked source published them. Pull request #14 head `678774df` was current at the start of this pass. Pull request #14 changes `OID/README.md`, so this branch did not modify that file. PESA and the earlier intercom, router, optical, and facility notes were already on the remote branch. Milestone `MILESTONESYS-RECORDER-MIB` was already stored in this repository and was not added again.

## Algo 8301 paging adapter

- PEN: 41738. IANA lists Algo Communication Products Ltd.
- sysObjectID: BMC Helix records `1.3.6.1.4.1.8072.3.2.10` for the 8301. IANA 8072 is net-snmp, not Algo. Classify the 8301 with sysDescr or another Algo identifier after a walk, not from the net-snmp sysObjectID alone.
- Notes: The 8301 guide says SNMP support is disabled by default and that the existing setting responds to a simple status query. The older 8301 guide says SNMP v1 GET only. Algo documents traps `loggingError`, `relayActive`, `relayTamperActive`, `relayIdle`, `dualButton1Press`, `dualButton1Hold`, `dualButton2Press`, and `dualButton2Hold`. The relay trap page prints trap numbers 3 for relay input active, 4 for relay tamper active, and 5 for relay input idle, and says SNMPv1 prefixes those numbers with 6. It also prints trap value 65 for relay input idle on release. Those pages do not print a full enterprise trap OID. No public Algo MIB was found.
- SNMP versions: SNMPv1 GET on the older 8301 guide. The current admin page also names SNMPv3 security.
- Source: https://docs.helixops.ai/bin/IT-Operations-Management/Discovery/BMC-Discovery/Configipedia/What-you-can-discover/Supported-SNMP-Devices/Algo-Communication-Products/
- Source: https://docs.algosolutions.com/docs/8301-user-guide
- Source: https://docs.algosolutions.com/docs/snmp-trap-events
- Source: https://docs.algosolutions.com/shared/d9115c28-bcc4-4baf-b302-3553cae3be3a

## CyberData speakers, intercoms, and InformaCast button

- PEN: 45953. IANA lists CyberData Corporation.
- Notes: The SIP Speaker operations guides for 011393 and 011394 list SIP, multicast, HTTP, DHCP, HTTP TCP post, SRTP, TLS, and TFTP. The fetched protocol lists do not include SNMP. The SIP Emergency Intercom 011209 guide and the combined intercom guide likewise do not list SNMP in the fetched protocol sections. The InformaCast WiFi Alert Button setup guide prints `The CyberData OID is 1.3.6.1.4.1.45953.1.1.2.1.2.201` for the InformaCast input port. That guide says the button SNMP Servers page selects the InformaCast server, and that InformaCast M2M setup asks for an SNMP community name. The fetched guide pages do not print a default community. No public CyberData MIB was found.
- Source: https://files.cyberdata.net/assets/011393,011394/011394_931181L_SIP_Speaker_Ops_Guide.pdf
- Source: https://files.cyberdata.net/assets/011209/011209_931600A_Emergency_Intercom_Ops_Guide.pdf
- Source: https://www.manualslib.com/manual/2324505/Cyberdata-011527.html?page=23

## KVH CommBox EdgeOS and TracVision

- PEN: no IANA registration under the KVH name was found. IANA 3234 is Trifolium, Inc. IANA 32050 is PacketFlux Technologies, Inc. Do not use either number as a KVH enterprise.
- sysObjectID: CommBox EdgeOS 8 documents `sysObjectID` `1.3.6.1.2.1.1.2` returning `1.3.6.1.2.1.1`.
- Serial OID: the same page says `sysServices` `1.3.6.1.2.1.1.7` returns the device serial number.
- Other useful OIDs: `sysDescr` is system type, `sysName` is SiteName, `sysLocation` is device name if configured, and `sysContact` is KVH NOC Contact. Interface MAC is `ifPhysAddress`.
- SNMP versions: SNMPv2c read. SNMP is disabled by default. The page says no specific MIB file is provided and that standard system and interface MIBs are supported.
- Notes: The TracVision TV3 and TV6 user guides describe the TV-Hub web interface and do not mention SNMP in the fetched text.
- Source: https://kvh.scrollhelp.site/es8/snmp
- Source: https://productimageserver.com/literature/ownersManual/52461OM.pdf
- Source: https://7050881.app.netsuite.com/core/media/media.nl?_xt=.pdf&c=7050881&h=Pqia9qFWJUTIx-WdH0_sk9YI70nayPKyOiEWMtDYxS2RmTRo&id=74089

## Blustream ACM200 and PWR8IEC

- PEN: no IANA registration under the Blustream name was found.
- Notes: The ACM200/ACM210 user guide describes TCP/IP, RS-232, IR, and a web GUI. The fetched guide text does not mention SNMP. The PWR8IEC manual says the PDU is an SNMP agent with GET and SET, UDP ports 161 and 162, SNMPv1, SNMPv2c, and SNMPv3. It says the read-only community is commonly set to `public` and the read-write community is commonly set to `private`. It does not print those strings as factory defaults, and it does not print numeric OIDs or a MIB filename. The PWR8IEC-V2 product page lists SNMP among supported protocols.
- Source: https://www.blustream.co.uk/Attachment/DownloadFile?downloadId=1393
- Source: https://www.bhphotovideo.com/lit_files/1279748.pdf
- Source: https://www.blustream.co.uk/8-way-smart-pdu-pwr8iec-v2

## CYP PU-8H8HBTPL and Pulse-Eight neo

- PEN: no IANA registration was found for CYP Technology or Pulse-Eight. IANA 17955 is Polytron Corporation, contact domain polytron-corp.com, and is not used here.
- Notes: The CYP PU-8H8HBTPL-4K22 manual lists control by RS-232, IR, front panel, Telnet, and Web GUI. The fetched manual text does not mention SNMP. The Pulse-Eight neo installation guide lists IR, serial, and TCP/IP control. Cloud Monitoring reports model, serial, firmware, and online status through the installer portal. The fetched neo pages do not mention SNMP.
- Source: https://www.rcblogic.co.uk/images/product/PDFDocs/PDF_Manual_CYP-PU-8H8HBTPL-4K22.pdf
- Source: https://www.pulse-eight.com/Download/Get/36
- Source: https://support.pulse-eight.com/support/solutions/articles/30000053206-cloud-monitoring-features-and-how-to-use-them

## Softel Swift

- PEN: 23475. IANA lists Softel Group, contact domain softel.co.uk. IANA 42369 is Softel ltd, contact domain softel.bg, and is not used here as the Pangbourne subtitling company.
- Notes: Softel Dashboard communicates with Swift TX units using a Softel-designed configuration and monitoring protocol. The fetched Softel announcements do not mention SNMP. No public Softel MIB was found.
- Source: https://www.lightreading.com/network-technology/softel-launches-tv-dashboard
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## Milestone XProtect

- PEN: 24149. IANA lists Milestone Systems A/S.
- Notes: `M/Milestonesys/MILESTONESYS-RECORDER-MIB.mib` and `OID/M/Milestonesys/OIDS.csv` were already in the repository. The MIB is SMIv1 and defines recording-server traps under `1.3.6.1.4.1.24149.1.2.1`. `rsTrapDescr` is `1.3.6.1.4.1.24149.1.2.2`. The XProtect administrator manual says recording servers use the Windows SNMP Service to send traps, and that management-server port 12974 and recording-server port 12975 are used by the SNMP extension agent. This branch did not replace the existing MIB.
- Source: https://doc.milestonesys.com/mc/pdf/2025r2/en-US/MilestoneXProtectVMSproducts_AdministratorManual_en-US.pdf
- Source: https://milestonedownload.blob.core.windows.net/files/XProtect%202018%20R2/Manuals%20and%20guides/Advanced%20VMS/Manuals/MilestoneXProtectVMSproducts_AdministratorManual_en-US.pdf

## Genetec Security Center

- PEN: 17475. IANA lists Genetec Information Systems. IANA 27794 is GENETEC Corporation, a different registrant. IANA 45770 is Digital Loggers, Inc. Do not use 45770 as a Genetec trap enterprise.
- Notes: Genetec Industrial Protocol Interface 3.2 documents export of `GENETEC-IPI-MIB` from Config Tool. The exported file is generated on the customer system and was not retrieved as a public download. No public Genetec Security Center sysObjectID was found.
- Source: https://techdocs.genetec.com/r/en-US/Industrial-Protocol-Interface-Plugin-Guide-3.2.0.0/Creating-and-exporting-MIB-files
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## Qognify VMS

- PEN: 46907. IANA lists Qognify LTD.
- Notes: The Qognify VMS 7.5 manual says SNMP v1, v2, and v3 traps can be sent, and that `vms.mib` is installed with the Core Service in `/tools/MIB`. The manual does not print numeric OIDs. The MIB is not hosted as a public download in the sources checked. If Windows SNMP is installed, the manual says LocalTrapSendPort must not stay at 161.
- SNMP versions: v1, v2, and v3 traps.
- Source: https://netcamcenter.com/media/documents/QognifyVMS_7.5_Manual_EN.pdf

## Avonic CM93

- PEN: no IANA registration under the Avonic name was found.
- Notes: The CM93-IP manual documents VISCA over IP on TCP and UDP port 1259, default IP 192.168.5.163, and username admin. The fetched manual text does not mention SNMP.
- Source: https://www.bhphotovideo.com/lit_files/1376755.pdf

## AvL AAQ antenna controller

- PEN: 33231. IANA lists AvL Technologies.
- Notes: The AAQ user manual lists SNMP communication protocol as an ACU feature and names Appendix C AAQ SNMP. The fetched manual text does not include Appendix C, numeric OIDs, or a community string. No public AvL MIB was found.
- Source: https://downloads.ipinternational.net/AAQ/900-159-000_AAQ_ACU_Users_Manual_Rev_R11.10.0.pdf

## Sea Tel DAC-2202

- PEN: 47891. IANA lists Sea Tel.
- Notes: The DAC-2202 manual describes serial monitor and control through the M&C port and Sea Tel ProgTerm or DacRemP. The fetched manual text does not mention SNMP. SAILOR 900 SNMP notes remain in the Thrane discovery file. The SAILOR 900 manual names `thrane_tt7090_all_SMIv2.mib`. That file was still not found as a public download. The committed TT-7080 combined MIB already includes TT7090 sections.
- Source: https://acutec.com/media/1416/manual-dac2202-antenna-control-unit-126523_e.pdf
- Source: https://www.linksystems-uk.com/wp-content/uploads/support/SAILOR900IM-98-133400-F-var-A-screen.pdf

## Mo-Sys StarTracker, stYpe RedSpy, and Mark Roberts heads

- PEN: 26048 for Mo-Sys Engineering Ltd. No IANA registration was found for stYpe or Mark Roberts Motion Control.
- Notes: The StarTracker Max manual documents UDP output of Mo-Sys F4, FreeD, or PSN, and a web interface. The fetched manual text does not mention SNMP. stYpe RedSpy pages document FreeD, StypeHF, and EEVEC over Ethernet and RedSpy Control Center. The fetched pages do not mention SNMP. The MRMC AFC quick start guide documents Ethernet IP settings and does not mention SNMP in the fetched text.
- Source: https://support.mo-sys.com/media/downloads/Mo-Sys-Startracker-Max-Manual-Revised-Sep-24.pdf
- Source: https://stype.tv/product/redspy/
- Source: https://manuals.plus/m/4c45299cdcd13784f9ae1a9b7d833df18712d18886c2c7720a395a5b0e349eb8.pdf

## FLIR FH-Series and Elara DX

- PEN: 34674. Existing FLIR notes remain in the camera follow-ups file.
- Notes: The FH-Series R guide and the Elara DX guide say SNMP is disabled by default. Both print default read community `public`, write community `private`, and trap community `public`. Both document SNMPv1, SNMPv2c, and SNMPv3. Neither guide prints a private sysObjectID or a MIB filename.
- Source: https://www.tester.co.uk/files/get/download/id/12267/flir-fh-series-r-multispectral-fixed-camera-user-manual.pdf
- Source: https://www.pass-thermal.co.uk/files/get/download/id/12254/flir-elara-dx-series-multispectral-ptz-security-camera-user-manual.pdf

## Musicam USA Suprima

- PEN: no separate Musicam USA registration was found. Prodys PEN 24873 is already recorded for ProntoNet, Nereus, and Nomada.
- Notes: The Suprima family manual, firmware 6.0.5 and later, says the SNMP community can be set and that alarm traps can be sent to multiple destinations. It lists SNMP over UDP port 161. It does not print numeric OIDs or a MIB filename. The manual names CCS/MUSICAM USA and describes the same Suprima family already associated with Prodys.
- Source: https://www.yumpu.com/en/document/view/3711805/suprima-family-of-ip-audio-codecs-users-manual-musicam-usa

## CircuitWerkes Sicon-8

- PEN: no IANA registration under the CircuitWerkes name was found.
- Notes: The Sicon-8 manual describes dial-up control, a web server, and Sicontroller software. The fetched manual text does not mention SNMP.
- Source: https://www.circuitwerkes.com/pdf/Sicon-8_Manual.pdf

## AXING headends

- PEN: 53273. IANA lists AXING AG.
- Notes: MIE, MIP, and MK operating instructions say the headends support SNMPv1 and SNMPv2c, GET, GETNEXT, and traps. Default agent port is 161, default community is `public`, and default trap port is 162. The MIB is stored on the device as `AXING-MIB.txt` at `/MIB/AXING-MIB.txt`. That file was not retrieved from a public host. No numeric OIDs were printed.
- SNMP versions: SNMPv1 and SNMPv2c. SNMPv2c is recommended.
- Default community: `public`.
- Source: https://download.axing.com/BAs/DE_EN/AXING-BA_MIE_en_v20220809.pdf
- Source: https://download.axing.com/BAs/AXING-BA_MIP.pdf

## Polytron OT 1200 and MPX 106 D

- PEN: not confirmed for Polytron Vertrieb GmbH. IANA 17955 is Polytron Corporation, contact domain polytron-corp.com.
- Notes: The OT 1200 manual says the transmitters include SNMP and prints SNMP Version V1 with read, write, and trap community `public`. The MPX 106 D manual names an SNMP tab and an SNMP MIB export. Neither manual prints numeric OIDs.
- Source: https://www.polytron.de/anleitungen/0902818_Manual_OT1200.pdf
- Source: https://all-guidesbox.com/manual/2818941/polytron-mpx-106-d-operation-user-s-manual-52.html

## SPAUN BluBox and Johansson Profiler

- PEN: 39289. IANA lists SPAUN electronic GmbH & Co. KG. No IANA registration was found for the Johansson headend brand. IANA 48989 is Ture Johanssons Trävaru AB and is not used here.
- Notes: The BluBox 32v1 manual says configuration and monitoring use the web interface. The fetched manual text does not mention SNMP. Johansson RMU pages describe uCloud remote management. The fetched Johansson catalogue text does not mention SNMP.
- Source: https://usersmanualguide.com/spaun/media-converter/blubox-32v1/user-manual/1u5db
- Source: https://johansson.be/en/products/remote-management-unit-5951

## Classification

Do not classify an Algo 8301 from net-snmp sysObjectID `1.3.6.1.4.1.8072.3.2.10` alone. Do not classify KVH CommBox from a private enterprise number; the documented sysObjectID is `1.3.6.1.2.1.1`, and the serial number is returned in `sysServices`. Use CyberData PEN 45953 with the printed WiFi button OID only for that InformaCast input-port case. Do not use PEN 45770 for Genetec, PEN 42369 for UK Softel, or PEN 17955 for German Polytron headends.
