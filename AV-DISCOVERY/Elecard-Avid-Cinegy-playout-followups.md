# Elecard, Avid FastServe, Cinegy, and remaining playout and encoder notes

SNMP identification notes for ServiceNow Discovery. Numeric OIDs are recorded only when a checked source published them. Pull request #14 head `ab2d38f7` was current at the start of this pass. This branch does not change Alcatel, Foundry, GTA, Nokia, or OID README files, because pull request #14 already updates those files. PESA, NVISION, RFOptic, and the earlier intercom and optical notes were already on the remote branch in `66772dc9`.

## Elecard CodecWorks and Boro

- PEN: 50126. IANA lists Elecard. IANA 57168 is Telecard, a different organization.
- The public `ELECARD-MIB` assigns `elecard` as `{ enterprises 50126 }`, `elecardxWorks` as `{ elecard 1 }`, `elecardSTB` as `{ elecard 2 }`, `elecardCodecWorks` as `{ elecard 3 }`, and `elecardBoro` as `{ elecard 10 }`. That file passed `smilint -l 3`, compiled with mibdump, and snmptranslate resolved `elecardCodecWorks` to `1.3.6.1.4.1.50126.3`.
- The public CodecWorks MIB assigns `codecWorks` as `{ elecardCodecWorks 0 }`. `codecWorksIsActive` is `{ codecWorks 1 }`, so the scalar object is `1.3.6.1.4.1.50126.3.0.1`. `codecWorksUptime` is `.3.0.3`. `codecWorksChannelGraphName` is `{ codecWorksChannelEntry 9 }`, column `1.3.6.1.4.1.50126.3.0.7.1.9`. The CodecWorks file has a DESCRIPTION without a REVISION keyword and a trailing comma in the channel SEQUENCE, so that file was not committed.
- The CodecWorks MIB does not define a serial object, a model object, or a sysObjectID.
- The CodecWorks user guide says the installed product contains `ELECARD-MIB` and `ELECARD-CODECWORKS-MIB`, and that SNMP notifications are configured on the Service Settings page. The checked guide text does not print a default community.
- The Boro SNMP guide says the probe package contains `ELECARD-MIB.txt` and `ELECARD-BORO-TRAP-MIB.txt`. The probe download requires a personal account. The Boro trap MIB was not retrieved. The guide says a trap community string is configured in the project profile and does not print a factory default.
- Source: https://codecworks.elecard.online/doc/user-guide/en/_downloads/3612990e91c434507f598e61312a989b/ELECARD-MIB.txt
- Source: https://codecworks.elecard.online/doc/user-guide/en/_downloads/5971d741abba9cc93e05edcdcb475460/ELECARD-CODECWORKS-MIB.txt
- Source: https://codecworks.elecard.online/doc/user-guide/en/Guide.html
- Source: https://boro.elecard.com/docs/en/UserGuide/Server/Project.Settings/Notifications/Snmp.html

## Avid FastServe and Maestro

- PEN: 526. IANA lists Avid Technology Inc. IANA 50385 is Maestro Digital Mine, a different organization. Do not classify Avid Maestro from 50385.
- The FastServe Ingest administrator guide says the SNMP section can download a MIB file. The default community is `public`. The default trap community is `ro_community` in Version 1. Access rights are also controlled in `/usr/share/snmp/snmpd.conf`. The guide does not print a serial OID or a sysObjectID. No public FastServe MIB file was retrieved.
- The Maestro Graphics administrator guide checked in this pass does not mention SNMP. Maestro Monitor is described as a Windows monitoring service. Do not classify Maestro Graphics from the NEXIS product-name OID.
- NEXIS remains on the existing Avid row. The 2026 administration guide still says the default community is `public`, SNMP is read-only, and the MIB downloads from System, Settings, SNMP. A published walk records product name `1.3.6.1.4.1.526.20.1.1.0` and version `.20.1.2.0`. That walk also records sysObjectID `1.3.6.1.4.1.8072.3.2.10`.
- Source: https://resources.avid.com/SupportFiles/attach/FastServe/FastServe_Ingest_AG_v2023.11.2.pdf
- Source: https://resources.avid.com/SupportFiles/attach/MaestroGraphics/Maestro_Graphics_AG_v2022.3.8.pdf
- Source: https://resources.avid.com/SupportFiles/attach/AvidNEXIS/AvidNEXIS_2026_6_0_Administration_Guide.pdf

## EVS Cerebrum

- PEN: 5353. IANA lists EVS Broadcast Equipment.
- The Cerebrum V2.9 product sheet lists license `CRBM-SNMP-Supp` to monitor and control SNMP devices, and lists SNMP as a device protocol. The checked sheet does not say that the Cerebrum server itself answers SNMP, and it does not print a Cerebrum sysObjectID or serial OID.
- Do not classify a Cerebrum server from the XT-VIA SNMP notes.
- Source: https://evs.com/sites/default/files/2026-08/Cerebrum%20-%20product%20Sheet%20%2B%20protocol%20list%20V2.9.pdf

## Snell Morpheus and Centra

- PEN: 7995 is Snell & Wilcox Ltd. PEN 6419 is Pro-bel Ltd, already used for Vega routers.
- The checked Morpheus product pages describe automation and media management and do not mention an SNMP agent on the Morpheus server.
- A 2010 TV Tech note says Centra, the later control and monitoring platform, uses open protocols such as SNMP. That note describes Centra as a manager of other devices. It does not print a Morpheus or Centra sysObjectID.
- The SAM MIB host `s-a-m.com` previously failed certificate verification. No Morpheus MIB was retrieved.
- Source: https://www.tvtechnology.com/equipment/snell-morpheus-system
- Source: https://www.tvtechnology.com/equipment/snell-at-hd-world

## Cinegy Air and Stream Switcher

- PEN: 41644. IANA lists Cinegy GmbH.
- The Cinegy Air HTTP API documents status at `http://NAME:5521/video/status` and telemetry at port 5521 `/metrics`. The checked Air pages do not mention an SNMP agent on the playout server.
- The Stream Switcher setup guide says the service can send SNMP traps after "Send SNMP notifications" is enabled, and that the trap target IP and port are configured there. The guide does not print a trap OID, a community, or a sysObjectID.
- Source: https://open.cinegy.com/products/air/26.2/cinegy-air-http-api/telemetry/
- Source: https://open.cinegy.com/products/stream-switcher/10/user-manual/setup/

## Softron MovieRecorder

- No Softron enterprise number was found. IANA 39169 is Softronics AG and 55362 is Softronics Ltd. Those are different organizations.
- MovieRecorder remote control uses a REST API and WebSockets on port 8080. The product integration table lists REST, WebUI, GPI, Stream Deck, Companion, AppleScript, and TSL 5.0. The checked pages do not mention SNMP.
- Source: https://softron.zendesk.com/hc/en-us/articles/115000049673-HOW-TO-Control-MovieRecorder-with-the-REST-API
- Source: https://www.softron.tv/products/record/movierecorder?content=downloads

## Intinor Direkt and Mobile Viewpoint

- Intinor PEN: 21045. IANA lists Intinor AB. The Direkt link 3.0 user guide describes ISS and later IDM for statistics and supervision. The start-up guide says remote management uses outgoing TCP and UDP 22017 to `iss.intinor.se`. The checked guide text does not mention SNMP.
- Mobile Viewpoint PEN: 46161. IANA lists Mobile Viewpoint. The WMT catalog says encoders are managed with LinkMatrix. The checked catalog and LinkMatrix sheet do not mention SNMP.
- Source: https://intinor.com/direkt/doc/3.0/en/direkt_document_lank_eng.pdf
- Source: https://intinor.com/wp-content/uploads/2026/08/Direkt-series-start-up-guide_260331.pdf
- Source: https://cpcomms.com/wp-content/uploads/2021/04/MVP-Master-Catalog-RHS-FINAL-7-16-1.pdf

## ViewCast Niagara

- PEN: 4465. IANA lists ViewCast.com.
- The Niagara 9100 V7.1 guide says the ViewCast SNMP agent supports SNMP v1 and v2c, and that v3 was planned for a later release. Private MIB files named there are `VIEWCAST-AVENCODER-MIB.txt` and `VIEWCAST-AVENCODER-TRAP-MIB.txt`, installed under `C:\Program Files (x86)\ViewCast\ViewCast SNMP Agent\`.
- The guide prints the system-info object as `.iso.org.dod.internet.private.enterprises.viewcast.avencoder.avencoderMIB.systemInfo` and does not print the numeric assignment of `avencoder` or `systemInfo`. A full numeric OID was not recorded.
- The guide uses example community names `getpassword`, `setpassword`, and `notifypassword`. Those are examples in the SNMP walk procedure, not confirmed factory defaults. Community names are configured on the Security tab.
- MAC addresses use IF-MIB `ifPhysAddress`. The machine-properties page shows the serial number. The guide does not print a serial OID.
- No public copy of the ViewCast MIB files was found.
- Source: https://manualzz.com/doc/55880441/niagara-9100-series-v7.1-owner-manual

## FOR-A HVS, Convergent Design, and Pixel Power Prismon

- FOR-A PEN: 20175. The checked HVS-390HS operation manual text does not mention SNMP. MFR router SNMP remains on the existing FOR-A row. Pull request #14 already updates FOR-A MIB and OID files, so this branch does not change those files.
- Convergent Design: no Convergent Design enterprise number was found. The Odyssey7Q manual describes USB, HDMI, RMT trigger, LTC, and Bluetooth. The checked manual text does not mention SNMP or an Ethernet management port.
- Pixel Power PEN: 18049. A 2025 TVBEurope note says Prismon can integrate through a RESTful API or a standard SNMP connection. The note does not print a MIB filename or a numeric OID. No public Pixel Power MIB was found.
- Source: https://www.qed-productions.com/downloads/for-a/HVS390HS.pdf
- Source: https://www.the-editor.nl/wp-content/uploads/Odyssey7Q_UserManual_1_0_214_112613sm.pdf
- Source: https://www.tvbeurope.com/media-management/france-televisions-migrates-playout-to-single-master-suite

## Grass Valley iControl application server and iTX

- PEN: 3872 for the iControl GSM notes already recorded. PEN 4947 is Grass Valley USA, LLC.
- The iControl 6.02 manual says a customized Net-SNMP agent runs by default on the Application Server and is polled on UDP port 1161. The listed MIBs are UCD-SNMP-MIB, HOST-RESOURCE-MIB, IF-MIB, and SNMPv2-MIB. The supported-device guide lists poller port 1161 and default read and write communities `public` for the iControl App Server driver.
- The same guide says the iTX Supermicro driver uses `SUPERMICROSMI.mib` and `SUPERMICROHEALTH-MIB.mib`, with default read community `public`. Those are Supermicro health MIBs under enterprise 10876, not a Grass Valley playout MIB. Do not classify an iTX channel from the Supermicro health tree alone.
- Source: https://www.manualsdir.com/manuals/795986/grass-valley-icontrol-v602.html?page=435
- Source: https://device.report/m/0af677b649dd3a66e8e77b59169533bc9df794985ecb6a64a88fdb82715d256c

## ServiceNow use

Classify Elecard CodecWorks only after a walk shows enterprise 50126 and the CodecWorks status objects. Do not invent a serial OID that the CodecWorks MIB did not define. Classify NEXIS from the product-name OID, not from the generic net-snmp sysObjectID. Do not classify Cerebrum, Morpheus, Cinegy Air, Softron, Intinor, Mobile Viewpoint, HVS, Odyssey, or Maestro Graphics from an SNMP System OID row in this catalog. Classify a ViewCast Niagara only after a walk shows the private encoder tree, and do not invent the missing numeric assignments.
