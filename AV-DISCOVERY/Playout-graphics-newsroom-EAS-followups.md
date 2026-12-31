# Playout, graphics, newsroom, and EAS follow-ups

SNMP identification notes for ServiceNow Discovery. Numeric OIDs are recorded only when a checked source published them. Pull request #14 head `2310d395` was current at the start of this pass. That commit changes `OID/README.md` and Ross Video MIB and OID files, so this branch did not modify those files. PESA and the earlier intercom, router, optical, and facility notes were already on the remote branch in `66772dc9`.

## Ross Video XPression Monitor

- PEN: 27399.
- Notes: The XPression Monitor User Guide v12.0 says the SNMP agent port defaults to 161 when no other SNMP agent is running, and that the trap target defaults to localhost port 162. The community is configurable in XPression Monitor Admin. Hardware status from `ROSS-XPRESSION-HW.mib` is reported only when openHardwareMonitor is running. The guide names `ROSS-XPRESSION-APP.mib`, `ROSS-XPRESSION-ENGINE.mib`, `ROSS-XPRESSION-GATEWAY.mib`, and `ROSS-XPRESSION-HW.mib`. The Ross MIB download page lists `ROSS-MIBS` archives that require a login. No XPression MIB file was retrieved. The existing XPression row remains the numeric OID record. PR #14 already changes Ross MIB and OID files.
- Source: https://documentation.rossvideo.com/files/Manuals%20(ARCHIVED%20DO%20NOT%20USE)/CG%20and%20Graphics/XPression/User%20Guides/Archive/XPression%2012.0/XPression%20Monitor%20User%20Guide.pdf
- Source: https://downloads.rossvideo.com/products/mibs

## Sony NXLK-IP50Y, Live Element Orchestrator, and Ignite

- Sony PEN: 122.
- NXLK-IP50Y and NXLK-IP51Y: the operating instructions say license `NXLL-SN50` adds SNMP agent software for remote operation. The checked instructions do not print a MIB filename, community, sysObjectID, or numeric OID. No public Sony Pro IP Live MIB was retrieved.
- Live Element Orchestrator: the Sony product page says LEO is offered with Skyline DataMiner for setup, configuration, and monitoring of IP Live devices. The page does not say that the LEO server itself answers SNMP, and it does not print a sysObjectID.
- Grass Valley Ignite: the product page lists real-time monitoring and alerts and does not mention SNMP. iControl GSM remains the Grass Valley SNMP agent already recorded.
- Source: https://www.manualslib.com/manual/2566026/Sony-Nxlk-Ip50y.html
- Source: https://pro.sony/ue_US/solutions/broadcast-production/live-element-orchestrator
- Source: https://www.grassvalley.com/products/production-automation/ignite/

## Pixel Power Gallium and Chyron CAMIO

- Pixel Power PEN: 18049.
- Gallium: the Riedel hi integration page says Gallium Core and Playout REST services answer on HTTP port 9200 and do not use SNMP. The page does not mention an SNMP agent.
- Chyron PEN: 20486.
- CAMIO: the CAMIO Monitoring User Guide V1.0 says monitoring uses a Prometheus exporter and windows_exporter, with metrics on port 9182. The fetched guide text does not mention SNMP.
- Source: https://manuals.riedel.net/en/hi/v3.1/pixel-power-gallium-parameter-controllable-device-integration-configuration
- Source: https://help.chyron.com/hc/en-us/article_attachments/54158707562260

## Avid Newsroom Management and MediaCentral Platform Services

- PEN: 526.
- Newsroom Management: the administration guide says SNMP monitoring has been supported since iNEWS 4.5, that the SNMP agent is not enabled by default, and that setup installs net-snmp and edits `rocommunity` in `snmpd.conf`. The listed graphs are host metrics: CPU load, interrupts, uptime, swap, memory, and CPU usage. The guide does not print a private Avid OID for this server.
- MediaCentral Platform Services: the installation guide says Avid System Monitor can graph CPU, network, memory, swap, and uptime. The checked section does not print a MediaCentral MIB or private OID. NEXIS remains the Avid product with a downloadable private MIB.
- Source: https://resources.avid.com/SupportFiles/attach/MediaCentral_Newsroom/MCNM-AG-20186.pdf
- Source: https://resources.avid.com/SupportFiles/attach/ICS/MCS_V2_7_Installation_and_Configuration_Guide.pdf

## Hardata, wTVision, Bitcentral, and Gorman-Redlich

- Hardata: the developer page documents HARDATA API over HTTP/JSON and HARDATA ECP over WebSocket. The fetched page does not mention SNMP. No Hardata IANA registration was found.
- wTVision: the ChannelMaker-in-a-Box brochure lists playout logging, error reporting, GPI, and traffic import. The fetched brochure does not mention SNMP. No wTVision IANA registration was found.
- Bitcentral: the Central Control product page lists system monitoring and reporting and does not mention SNMP. No Bitcentral IANA registration was found.
- Gorman-Redlich CAP-DEC 1: the user guide lists HTTP, SMTP, NTP, and optional VNC. The fetched guide text does not mention SNMP. No Gorman-Redlich IANA registration was found.
- Aveco: the download center listing for `ASTRA integration with external monitoring systems via SNMP` was visible in search results. Direct requests to the download center and the guessed download path returned HTTP 401. The PDF was not retrieved.
- Source: https://hardata.com/en/developer.html
- Source: https://www.wtvision.com/files/channelmaker-in-a-box_en.pdf
- Source: https://bitcentral.com/central-control/
- Source: http://www.gorman-redlich.com/PDF/CAPDEC_User_Guide.pdf
- Source: https://www.aveco.com/en/document-download-center

## ServiceNow use

Classify an XPression workstation only after a walk returns the `1.3.6.1.4.1.27399.4` branch. Do not classify Newsroom Management or MediaCentral Platform Services from a private Avid OID until a walk returns one. Do not add SNMP System OID rows for Gallium, CAMIO, Hardata, ChannelMaker, Central Control, CAP-DEC 1, LEO, or Ignite from this catalog.
