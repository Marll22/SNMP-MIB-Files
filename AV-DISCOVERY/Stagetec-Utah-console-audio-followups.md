# Stagetec, Utah Scientific, console, and audio follow-ups

SNMP identification notes for ServiceNow Discovery. Numeric OIDs are recorded only when a checked source published them. Pull request #14 head `6de18fd1` already stores Wheatstone `WNIP-BLADE-MIB` and the Wheatstone OID index, so those files were not changed on this branch.

## Stagetec NEXUS XCI

- PEN: 40085. IANA lists Stage Tec GmbH.
- sysObjectID: not published in the sources checked
- Model OID: Companion publishes `deviceType` at `1.3.6.1.4.1.40085.1.1.1.3.1.2`. The NEXUS manual says the current value is `XCI`.
- Serial OID: not published in the sources checked. The manual lists board serial numbers in the service program, not as an SNMP object.
- Firmware OID: Companion publishes `projectRevision` at `1.3.6.1.4.1.40085.1.1.1.1.2` and describes it as the firmware revision. `moduleVersion` is `1.3.6.1.4.1.40085.1.1.1.3.1.4`. The manual says the agent reports `MATRIX5-MIB` and, at the time of writing, version `1.03`.
- Other useful OIDs: `projectName` `1.3.6.1.4.1.40085.1.1.1.1.1`; `hostName` `1.3.6.1.4.1.40085.1.1.1.3.1.1`; `moduleName` `.3.1.3`; CPU temperature column `1.3.6.1.4.1.40085.1.1.1.2.1.7`. Companion maps traps under `1.3.6.1.4.1.40085.1.1.0`: `signalChange` `.1`, `signalList` `.2`, `errorOccured` `.3`, `errorList` `.4`, `errorRemoved` `.5`, and `removeList` `.6`. The manual names those traps and does not print the numeric trap OIDs.
- SNMP versions: the manual says NEXUS supports SNMPv1 and SNMPv2c. All NEXUS MIB parameters are read-only.
- Notes: The manual says the agent responds to community `public` by default. NEXUS-specific objects start at `1.3.6.1.4.1.40085.1.1`. The vendor supplies `matrix5.mib`. No public MIB download was found. Do not use enterprise 34774 for Stagetec; that number is a different registrant.
- Source: https://www.stagetec.com/fileadmin/user_upload/stagetec/content/Datasheets/NEXUS_modular_-_Operators_Manual_-_V_5.7__1_.pdf
- Source: https://raw.githubusercontent.com/bitfocus/companion-module-stagetec-xci/main/src/mib.ts
- Source: https://bitfocus.io/connections/stagetec-xci

## Utah Scientific SC controllers

- PEN: 11434. IANA lists Utah Scientific, Inc.
- sysObjectID: not published in the sources checked
- Serial OID: not published in the sources checked. The rMan brochure says rMan shows serial numbers, firmware versions, and part numbers. It does not say those values are SNMP objects.
- Other useful OIDs: not published in the sources checked
- SNMP versions: not published in the sources checked
- Notes: The SC-4E product page and the 2026 product guide say the SC controllers include standard SNMP monitoring support. rMan is the included GUI monitor for power, fan, temperature, card, and tie-line alarms. No public Utah Scientific MIB was found.
- Source: https://utahscientific.com/product/sc-4e/
- Source: https://utahscientific.com/wp-content/uploads/2024/04/US-Catalog-2502-web.pdf
- Source: https://utahscientific.com/wp-content/uploads/2020/12/Router-Control-Systems.pdf

## Calrec Artemis, Apollo, and Hydra2

- PEN: 21784. IANA lists Calrec Audio Ltd.
- Other useful OIDs: the Artemis and Hydra2 manuals say console and Master Router PCs run an SNMP agent that forwards System Status error and warning messages. Information messages are not sent. No OID table was published.
- Notes: Trap destinations are set in the agent web page. The default HTTP configuration port is 80. The Hydra2 manual uses the same System Status over SNMP description.
- Source: https://calrec.com/wp-content/uploads/2020/01/Artemis-Installation-Manual-926-149-Iss29-Lo.pdf
- Source: https://calrec.com/wp-content/uploads/2019/10/Hydra2-Installation-manual-926-153-Iss-27-Lo.pdf

## Solid State Logic Live, System T, and Network I/O

- PEN: 28174. IANA lists Solid State Logic.
- SNMP versions: System T installation guide says System T supports SNMPv3. The Live help page describes username, authentication, and privacy fields.
- Notes: The Live console exports its MIB. System T exports the MIB to USB. Network I/O V4.4 release notes say the Network I/O Controller reports PSU status, NIC status, and device name over SNMP. No public SSL MIB file was found.
- Source: https://livehelp.solidstatelogic.com/Help/OptionsNetwork.html
- Source: https://www.cablateam.com/wp-content/uploads/2021/02/System-T-Installation-Guide-Rev-H.pdf
- Source: https://manualsnet.com/solid-state-logic/network-i_o

## Lawo Nova73 HD

- PEN: 14859 for Lawo AG. PEN 47720 is LAWO Informationssysteme GmbH.
- Notes: The Nova73 series brochure says the router has an integral web server and SNMP for system diagnosis. Grass Valley iControl lists an SNMP plug-in named Lawo Nova73. DataMiner documents an SNMP connector for the Lawo HD Core. Connector community defaults are not confirmed Lawo factory defaults. No public Lawo MIB was retrieved.
- Source: https://constage.ru/upload/iblock/b48/rcr9s40mqfays24yl81x6d429g8qbpmv/Lawo_Nova73_Series_EN.pdf
- Source: https://docs.dataminer.services/connector/doc/Lawo_HD_Core.html
- Source: https://lawo.com/products/nova73-hd/

## Wheatstone WheatNet-IP BLADE

- PEN: 41260
- Other useful OIDs: `bladeId` `1.3.6.1.4.1.41260.100.1.1.1`; `bladeName` `.1.1.4`. The BLADE-4 manual says SNMP can report uptime, packets, CPU utilization, and internal temperature.
- Notes: Pull request #14 stores `W/Wheatstone/WNIP-BLADE-MIB.mib` and `OID/W/Wheatstone/OIDS.csv`. This branch did not change those files. The public Paessler paste of the same MIB previously failed validation on this branch.
- Source: https://kb.paessler.com/en/topic/59423-i-am-having-an-issue-importing-a-mib-file
- Source: https://bgs.cc/content/WHE-BLADE4%20Manual.pdf

## DHD series 52

- PEN: 35416. IANA lists DHD Deubner Hoffmann Digital GmbH.
- SNMP versions: firmware 9.2 and later embed SNMP on series 52 cores. Older 52-8591 documentation says Get and GetNext only, through a PC running DHD Operation Server.
- Notes: SNMP requires license 52-8591. The support page says MIB files are created at DHD on request. Numeric OIDs were not published.
- Source: https://support.dhd.audio/doku.php?id=installation%3Asnmp
- Source: https://support.dhd.audio/doku.php?id=om%3Asnmp%3Astart

## Studer OnAir 3000

- PEN: 26997 is Studer Professional Audio GmbH. PEN 11386 is Studer. PEN 47183 is Studer Innotec SA.
- Notes: The OnAir 3000 operating instructions say a MIB describes readable objects and that traps are configured in `snmp.xml`. The same manual lists SNMP among the TCP/IP services. No public MIB file was found.
- Source: https://www.manualslib.com/manual/1008654/Studer-Onair-3000.html?page=202

## Glensound GS-PAS001

- PEN: 17571. IANA lists Glensound Electronics Ltd.
- Notes: The GS-PAS001 manual says SNMP traps can be enabled per alarm for PSU, Mic Link, link, and microphone faults. Numeric trap OIDs were not printed. The web interface default login is `admin` / `admin`.
- Source: https://glensound.co.uk/assets/library/529f4bad8b3e0-GS-PAS001%20Manual%20V1.pdf

## Telos Alliance Z/IPStream X/2 and X/20

- PEN: 42463. IANA lists TLS Corp. The Telos page says the extension agent uses enterprise 42463 and sub-id 333 for Z/IPStream X/2.
- Model OID: the Zabbix community template reads `product-name` at `1.3.6.1.4.1.42463.333.1.0`.
- Firmware OID: the same template reads `product-version` at `1.3.6.1.4.1.42463.333.1.1`.
- Other useful OIDs: the template reads `streams-count` `.333.2.0`, `streams-errors` `.333.2.1`, `audio-sources-count` `.333.2.2`, `audio-sources-errors` `.333.2.3`, and `audio-sources-silence` `.333.2.4`. The Telos page names traps `trap-software-link-up`, `trap-software-link-down`, `streams-ok`, `streams-failed`, `audio-sources-ok`, `audio-sources-failed`, `silence-detect-passed`, and `silence-detect-failed`, and does not print numeric trap OIDs.
- SNMP versions: the documented walk uses SNMPv1.
- Notes: The MIB ships in the Windows installation folder as `TLSCORP-Z/IPSTREAM-X2-MIB.txt` or `TLSCORP-Z/IPSTREAM-X20-MIB.txt`. A public copy was not retrieved, so no MIB file was committed. The Telos setup page says to use community `public` with READ_ONLY rights on the Windows SNMP service. The walk example uses `-cpublic`.
- Source: https://docs.telosalliance.com/docs/x2-snmp
- Source: https://github.com/zabbix/community-templates/blob/main/Unsorted/template_telos_z_ip_stream_x2/5.4/template_telos_z_ip_stream_x2.yaml

## Eventide Atlas and NexLog recorders

- PEN: 35188 is Eventide. PEN 64669 is Eventide Communications.
- sysDescr pattern: the Atlas manual says the SNMP configuration file can set `sysdescription`, `sysname`, `syslocation`, and `syscontact`.
- Serial OID: not published in the sources checked. Serial number is shown on the front panel and in Configuration Manager.
- SNMP versions: the Atlas manual lists SNMPv2-MIB and other standard MIBs. It does not name a private Eventide MIB.
- Notes: Atlas default read-only community is `public`. The recorder supports RFC1213-MIB, SNMPv2-MIB, IP-MIB, TCP-MIB, UDP-MIB, HOST-RESOURCES-MIB, IF-MIB, RDBMS-MIB, DISMAN-EVENT-MIB, and NOTIFICATION-LOG-MIB. NexLog DX documentation says the recorder provides a subset of SNMP functionality and a configurable community. No public Eventide MIB was found.
- Source: https://www.psicompany.com/man-prod-info/Eventide/Eventide%20VRs%20User%20Manual.pdf
- Source: https://partner.zetron.com/wp-content/uploads/2024/08/Eventide-NexLog-DX-Series-Manual.pdf

## Sierra Automated Systems

- PEN: 55485. IANA lists Sierra Automated Systems & Engineering Corp.
- Notes: The SAS home page lists SNMP among the features of the Rio Bravo and Nucleus DSP engines. Numeric OIDs were not printed. No public SAS MIB was found. Do not classify a SAS router from Nokia 7210 SAS enterprise 6527.
- Source: https://sasaudio.com/
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## DTS cinema products

- PEN: 18239. IANA lists DTS, Inc., formerly Digital Theater Systems, Inc.
- Notes: The checked XD10 and XD10P manual texts do not mention SNMP. Later USL JSD processors use enterprise 38012 and are already cataloged separately. Do not classify a USL processor as DTS from PEN 18239 without a walk.
- Source: https://www.film-tech.com/warehouse/manuals/DTS_XD10_v2.1.pdf
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## Fraunhofer DAB ContentServer R8

- PEN: 21616 is Fraunhofer IIS. PEN 778 is Fraunhofer Gesellschaft.
- Notes: The R8 feature list says system status can be signalled by SNMP. Numeric OIDs and a MIB file were not published in the checked sheet.
- Source: https://www.iis.fraunhofer.de/content/dam/iis/en/doc/ame/product-sheets/digitalradio/Fraunhofer-DAB-ContentServer-R8_FeatureList-Editions-ProductLines.pdf

## TC Electronic System 6000

- PEN: 18203. IANA lists TC Electronic A/S.
- Notes: The checked System 6000 and Broadcast 6000 manual texts describe Ethernet control from the TC Icon and do not mention SNMP. DB4 and DB8 SNMP trap notes are already cataloged separately.
- Source: https://www.novelty.fr/wp-content/uploads/downloaded/downloads/materiel_manuels/tc-electronic_m6000mkii_manuel.pdf

## Negative SNMP findings

- Universal Audio Apollo interfaces use UAD Console, Thunderbolt, USB, or Dante. No IANA PEN was found for Universal Audio, and the checked Apollo manual text does not mention SNMP. Source: https://media.uaudio.com/support/manuals/11.4.0-2roV4n/Apollo+Software+Manual+-+Thunderbolt.pdf
- Aphex 320D manual text does not mention SNMP. No IANA PEN was found for Aphex. Source: https://cdn.aphex.com/assets/pdf/Aphex_320D_Owners_Manual_V1.1.pdf
- Mackie DL16S and DL32S owner manual text does not mention SNMP. No IANA PEN was found for Mackie. Source: https://mackie.com/img/file_resources/DL16S_DL32S_OM.pdf
- PreSonus StudioLive control uses TCP 53000. No IANA PEN was found for PreSonus. Source: https://glama.ai/mcp/servers/zarfld/presonus-studiolive-mcp
- Marantz AV receivers use an Ethernet and RS-232 control protocol on TCP port 23. No Marantz IANA PEN was found. Source: https://www.marantz.com/on/demandware.static/-/Library-Sites-marantz_europe_shared/default/dw870d24b2/archive-downloads/marantz_fy21_sr8015_sr7015_protocol_v01.xls
- Henry Engineering product listings checked do not mention SNMP. No IANA PEN was found for Henry Engineering. Source: https://www.markertek.com/brand/henry-engineering
- Pioneer and AlphaTheta PRO DJ LINK uses UDP ports 50000, 50001, 50002, and 50004. No public SNMP MIB was found. IANA lists 6510 as Pioneer Corporation. Source: https://djl-analysis.deepsymmetry.org/djl-analysis/packets.html

## ServiceNow use

Classify a Stagetec XCI from enterprise 40085 together with `deviceType` `XCI` after a walk. Do not invent serial OIDs for Utah Scientific, Calrec, SSL, Lawo, DHD, Studer, or Eventide. Use the Z/IPStream product-name and product-version OIDs only after a walk confirms the Windows SNMP agent is registered.
