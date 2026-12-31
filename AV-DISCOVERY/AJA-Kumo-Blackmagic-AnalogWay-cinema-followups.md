# AJA KUMO, Blackmagic ATEM, Analog Way, cinema, and remaining venue follow-ups

SNMP identification notes for ServiceNow Discovery. Numeric OIDs are recorded only when a checked source published them. Pull request #14 head `6de18fd1` already stores AJA FS MIBs, the Analog Way MIB, and Doremi MIB files. This branch did not change those files.

## AJA KUMO routers

- PEN: 30641. IANA lists AJA Video Systems, Inc.
- Notes: The official package `AJA_SNMP_MIBs_ver_1.0.0.zip` was downloaded from https://www.aja.com/support/item-download/7966/AJA_SNMP_MIBs_ver_1.0.0.zip. The zip contains `AJA-ROOT-MIB.txt`, `AJA-FS1-MIB.txt`, `AJA-FS1-X-MIB.txt`, `AJA-FS2-MIB.txt`, `AJA-FS4-MIB.txt`, `AJA-FS-HDR-MIB.txt`, and the v1.0.0 release notes. The release notes list only FS1, FS1-X, FS2, FS4, and FS-HDR. No KUMO MIB is in that package. The stored `AJA-ROOT-MIB` assigns FS product branches 10, 30, 40, 50, 60, and 70, and does not assign a KUMO branch. An older AJA KUMO brochure says KUMO routers support HTTP and SNMP control and monitoring, and that the LAN connector offers DHCP, SNMP, and an embedded web server. The KUMO Series Manual v4.9 describes HTTP WebUI, GVG Native Protocol, and RS-422 control, and the fetched manual text does not mention SNMP. Companion and public scripts control KUMO crosspoints with HTTP GET and POST. Do not invent a KUMO serial or sysObjectID OID. Pull request #14 stores the FS MIBs under `A/AJA Video Systems/`. This branch already stores the same FS modules under `A/AJA Video Systems/` and did not modify them in this pass.
- Source: https://www.aja.com/support/item/7966
- Source: https://www.aja.com/pdf/2021/AJA%20SNMP%20MIB%20Release%20Notes%20-%20v1.0.0.pdf
- Source: https://www.strohmedia.de/Artikel_Seiten/pdfs/standard/vz-305500.pdf
- Source: https://www.bhphotovideo.com/lit_files/1292797.pdf

## Blackmagic Design ATEM production switchers

- PEN: 66706. IANA lists Blackmagic Design.
- Notes: Blackmagic publishes the ATEM Switchers SDK. The SDK manual describes a COM-style API for switcher discovery and control. A DataMiner Dojo question about the ATEM 1 M/E Production Studio 4K says the checked datasheet does not support SNMP and that control is TCP/IP through ATEM Software Control. The Videohub developer manual remains a text protocol on TCP 9990. No Blackmagic MIB file was found. Do not classify an ATEM from an unpublished sysObjectID.
- Source: https://www.blackmagicdesign.com/developer/products/atem/sdk-and-software
- Source: https://documents.blackmagicdesign.com/DeveloperManuals/ATEMSDKManual.pdf
- Source: https://community.dataminer.services/question/what-type-of-connector-needs-to-be-developed-for-the-blackmagic-atem-1-m-e-production-studio-4k/

## Analog Way Aquilon / LivePremier and Alta 4K

- PEN: 60391. IANA lists ANALOG WAY SAS.
- Notes: The Aquilon FAQ says Aquilon implements a REST API and the JSON-based AWJ protocol. The FAQ text checked does not mention SNMP. The Alta 4K FAQ says Zenith 100 and Zenith 200 integration includes SNMPv2-MIB network monitoring, a REST API, and AWJ. The Zenith 200 datasheet also prints Built-in SNMPv2-MIB. Neither Alta source prints a private sysObjectID, serial OID, or MIB filename. Midra 4K remains the Analog Way family with published private OIDs `awReference` `1.3.6.1.4.1.60391.1.1`, `awSerialNumber` `.1.2`, and `awSoftwareVersion` `.1.3`. Pull request #14 stores `A/Analog Way/ANALOG-WAY-MIB.mib` and `OID/A/Analog Way/OIDS.csv`. This branch did not change those files.
- Source: https://www.analogway.com/aquilon-faqs
- Source: https://www.analogway.com/alta-4k-faqs
- Source: https://mail.analogway.com/files/uploads/produit/download/zenith-200-datasheet-en.pdf

## Dolby cinema show-player objects under enterprise 6729

- PEN: 6729. IANA lists Dolby Laboratories, Inc.
- Serial OID: oid-base names `showPlayerSerialNumber` as `1.3.6.1.4.1.6729.2.1.1.4.1.1.1`.
- Firmware OID: oid-base names `showPlayerSWVersion` as `1.3.6.1.4.1.6729.2.1.1.4.1.1.3`.
- Other useful OIDs: oid-base names `dolbyReg` `1.3.6.1.4.1.6729.1`, `dolbyProducts` `.2`, `dolbyProProducts` `.2.1`, `proCinemaProducts` `.2.1.1`, `cinemaAdapters` `.2.1.1.2`, `cinemaDecoders` `.2.1.1.4`, `showPlayerRoot` `.2.1.1.4.1`, `showPlayerInfo` `.2.1.1.4.1.1`, `showPlayerAssetTag` `.2.1.1.4.1.1.2`, `showPlayerMainBoardVersion` `.2.1.1.4.1.1.4`, `showPlayerScreenNumber` `.2.1.1.4.1.1.5`, `showPlayerIPAddress` `.2.1.1.4.1.1.6`, `showPlayerPublicKeyHash` `.2.1.1.4.1.1.7`, and `showPlayerEvents` `.2.1.1.4.1.5`. Under `cinemaComponents` `.2.1.1.6`, oid-base names `cinemaStorageRoot` `.6.1`, `cinemaStorageStatus` `.6.1.2`, `temperatureTable` `.6.1.2.1`, and `fanTable` `.6.1.2.2`.
- Notes: oid-base publishes the object names and numeric OIDs. It does not print an instance suffix, a sysObjectID, or a product model string. The public Doremi cinema-server documents use enterprise 24391, where the serial object is `dcpIDSerialNumber` `1.3.6.1.4.1.24391.4.1.2.2.0`. A walk is required before treating the 6729 show-player objects as the identity of a ShowVault, IMS, or CP850. No public Dolby MIB file was retrieved. These OIDs are indexed in `OID/D/Dolby/OIDS.csv`.
- Source: https://oid-base.com/get/1.3.6.1.4.1.6729.2.1.1.4.1.1.1
- Source: https://oid-base.com/get/1.3.6.1.4.1.6729.2.1.1.4.1.1.3
- Source: https://oid-base.com/get/1.3.6.1.4.1.6729.2.1.1.6.1.2.2
- Source: https://smart-story.ru/files/products/multimedia/mediaplayers/Dolby/Dolby_ShowVault-IMB2K4/Docs/Dolby_Doremi_Digital_Cinema_Server_MIB_and_SNMP_Description_000494_v1_2.pdf

## Dolby CP850 and Dolby Multichannel Amplifier

- PEN: 6729.
- Notes: The CP950/CP950A manual says the processor web client downloads an SNMP MIB zip and that SNMP monitoring is read-only. That manual names chassis serial, software version, fans, temperature, and power objects, and does not print numeric OIDs. A public CP850 manual page that prints those numeric OIDs was not retrieved. The cinema-nmap CP850 script identifies a CP850 candidate from TCP ports 80 and 61408 and reads macro, fader, and mute over the ASCII control port. That script does not use SNMP. The Dolby Multichannel Amplifier manual prints default command-port IP `192.168.1.143` and says standby mode can be managed with an SNMP command. The manual names `StandbyEngaged`, `StandbyMode`, and `StandbyScheduleModeTable`, and does not print numeric OIDs. Do not reuse the show-player serial OID for a CP850 or a Multichannel Amplifier without a walk.
- Source: https://professional.dolby.com/siteassets/products/cp950a/dolby_cp950-cp950a_manual_issue_13.pdf
- Source: https://github.com/jamiegau/cinema-nmap-scripts
- Source: https://professional.dolby.com/siteassets/products/dolby-audio-products/dolby-multichannel-amplifier/dolby_multichannel_amplifier_manual_8800376_issue_7.pdf

## Christie Vive Audio

- PEN: 25766. IANA lists Christie Digital Systems.
- Notes: The CDA2/CDA3 and CDA5/CDA7.5 amplifier manuals describe analog inputs, gain controls, and front-panel indicators. The fetched manual text does not mention Ethernet or SNMP. The SKA-3D user manual documents RS-232 at 115200 baud, a web interface on HTTP port 80, and Telnet on port 23. Default IP is `192.168.206.100`. Serial and Telnet commands return settings such as `r ipconfig`. The fetched SKA-3D manual text does not mention SNMP. Christie projector SNMP remains a separate cinema and projector row.
- Source: https://www.christiedigital.com/globalassets/resources/public/020-100355-02-christie-lit-man-usr-vive-cda2-cda3.pdf
- Source: https://www.christiedigital.com/globalassets/resources/public/020-101354-01-christie-lit-man-usr-vive-cda5-cda7.5.pdf
- Source: https://www.christiedigital.com/globalassets/resources/public/020-101056-02-christie-lit-man-usr-vive-ska-3d.pdf

## Renkus-Heinz RHAON loudspeakers

- PEN: 42890. IANA lists Renkus Heinz Incorporated.
- Notes: The RHAON troubleshooting guide says RHAON uses CobraNet for audio and SNMP to monitor or change exposed loudspeaker variables such as gain and bundle assignment. The guide says SNMP uses UDP ports 161 and 162. It does not print a Renkus-Heinz private OID or a MIB filename. CobraNet devices can also answer the Peak Audio CobraNet MIB already indexed under enterprise 2680. No public Renkus-Heinz MIB was found.
- SNMP versions: the guide names SNMP and does not name a version.
- Source: https://renkus-heinz.com/rhaon-troubleshooting-guides/

## Zero 88, Obsidian Onyx, Alcons, ASL Intercom, Focal Professional, Otari, and Nagra

- Zero 88 / Vari-Lite ZerOS: the ZerOS networking manual lists Art-Net, sACN, RDM, CITP, and remote apps. The fetched networking text does not mention SNMP. No Zero 88 PEN was found in the IANA file checked. Source: https://backstage.zero88.com/manuals/zeros/networking
- Obsidian Control Systems Onyx: the Onyx network settings page lists X-Net, Remote, Art-Net, sACN, NDI, CITP, OSC, and Telnet. Bitfocus documents Telnet on port 23. SNMP is not listed. NVIDIA Onyx switch MIBs are a different product. IANA names Obsidian Systems, Obsidian Consulting Group, Obsidian Research, and Obsidian Global. None of those registrations was confirmed as Obsidian Control Systems. Source: https://support.obsidiancontrol.com/Console_Manual/Onyx_Manual/Menus/Network_Settings.htm
- Alcons Audio Sentinel: ALControl and the Sentinel manual document proprietary ALC Ethernet control, DHCP, and VNC on port 5900. The checked pages do not mention SNMP. No Alcons PEN was found in the IANA file checked. Source: https://www.alconsaudio.com/alcontrol/
- ASL Intercom PS 4379: the user manual describes a party-line master station with analog line connectors. The fetched manual text does not mention Ethernet or SNMP. ASL USA says ASL-Intercom has ceased operations. Source: https://manualzz.com/doc/1950720/asl-intercom-ps-4379-user-manual
- Focal Professional CMS monitors: the checked CMS manual describes passive or analog studio monitors. No Focal Professional SNMP MIB was found. PEN 67726 belongs to Steven Weiler software and is not Focal Professional. Source: https://www.bhphotovideo.com/lit_files/63314.pdf
- Otari Radar and Nagra T: the CB Electronics serial-remote manual documents RS-422 Sony-protocol control. The checked pages do not mention SNMP. Source: http://www.colinbroad.com/cbsoft/manuals/sr-tech.pdf
