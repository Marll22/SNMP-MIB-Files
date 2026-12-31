# Valcom, Datum Systems, Ross XPression, and remaining AV follow-ups

SNMP identification notes for ServiceNow Discovery. Numeric OIDs are recorded only when a checked source published them. Pull request #14 head `bcfbd648` already changes Ross Video MIB and OID files, so this pass did not add or modify files under `R/Ross Video/` or `OID/R/Ross Video/`.

## Valcom IP Solutions

- PEN: 32546. IANA lists Valcom Inc.
- sysObjectID: the VIP-102B reference manual prints `1.3.6.1.4.1.32546.1`.
- sysDescr pattern: the same manual gives the example `Name:Speaker, MAC:00:d0:5f:12:25:21, SW Ver:4.00.26`. sysDescr is the device name, MAC address, and software revision.
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked. The MAC address is embedded in the sysDescr example.
- Firmware OID: not published as a separate object. Software revision is part of sysDescr.
- MAC OID: not published as a separate object. The sysDescr example includes `MAC:00:d0:5f:12:25:21`.
- Other useful OIDs: MIB-II system group only. sysName is host name plus domain. sysServices is 64.
- SNMP versions: the manual describes SNMP queries against MIB-II. It does not name v1, v2c, or v3 separately.
- Notes: SNMP is disabled until `SNMP Enabled` is checked in the VIP-102B Network tab. Community, contact, and location are set in the SNMP Options dialog. The checked manual text does not print a factory community string. VECPU6 and IP6000 application servers expose an SNMP tab with trap community and community string fields; the published screenshots show `public` in those fields. oid-base lists the enterprise root and does not list child objects.
- Source: https://www.valcom.com/wp-content/uploads/2025/12/VIP-102B-Reference-Manual-09112025.pdf
- Source: https://oid-base.com/get/1.3.6.1.4.1.32546

## Wahsega Labs speakers

- PEN: 47315. IANA lists Wahsega Labs.
- Notes: A Valcom UK application note for Wahsega InformaCast speakers documents relay control OIDs `1.3.6.1.4.1.47315.1.2.1.3.1.2.1.1` and `.1.2`, with value 1 for ON and 2 for OFF. The note says the default SNMP community is `private` and that SNMP is enabled by default. These speakers are a separate enterprise from Valcom PEN 32546.
- Source: https://valcom.co.uk/content/wahsega/How-to-activate-relays-with-Wahsega-InformaCast-enabled-speaker.pdf

## Datum Systems M7

- PEN: 31968. IANA lists Datum Systems, Inc. Do not use Microsemi/Datum Austin PEN 601; that tree is the stored `DATUM-MIB` for SSU timing products.
- sysObjectID: not published in the sources checked
- Other useful OIDs: the M7 manual prints the modem top-level OID `1.3.6.1.4.1.31968.3.1.3`. The modulator IF output level example is `1.3.6.1.4.1.31968.3.1.3.1.2.1.4.1.1.5.1`, named `modIfIFLevel.1`. Standard identity objects `1.3.6.1.2.1.1.1` through `.7` are named for discovery. A private serial OID was not printed. The front-panel status page shows the modem serial number.
- SNMP versions: v1 and v2c. The later manual table also lists a V3 server-type selection.
- Notes: Defaults printed in the M7 manual are read-only community `public`, read/write community `private`, and trap community `datum`. SNMP server port default is 161. Server mode selections are Disable, Read Only, and Full Access; the photographed unit parameters show Full Access. Required MIB filenames are `DATUM-REG-MIB` (module name `DATUM-GLOBAL-REG`) and `DATUM-M7-MODEM-MIB`. The vendor downloads page returned HTTP 403 from this host, and GitHub code search for `DATUM-M7-MODEM-MIB` returned no file, so the MIB files were not committed. Numeric objects printed in the manual are indexed in `OID/D/Datum Systems/OIDS.csv`.
- Source: https://sky-brokers.com/wp-content/uploads/2022/08/Operations-Manual-Datum-Systems-M7DM7LD-Demodulator.pdf
- Source: https://datumsystems.com/product/m7-modems/

## Ross Video XPression and Inception

- PEN: 27399
- Notes: The XPression Monitor User Guide v12.0 says the XPression top-level is `1.3.6.1.4.1.27399.4` and that monitored objects sit under `1.3.6.1.4.1.27399.4.1`. The guide names `ROSS-XPRESSION-MIB`, `ROSS-XPRESSION-APP.mib`, `ROSS-XPRESSION-ENGINE.mib`, `ROSS-XPRESSION-GATEWAY.mib`, and `ROSS-XPRESSION-HW.mib`. The application table includes title, filename, version, process ID, status, heartbeat, and license data. The printed GET example for `xpNumberOfApps.0` is `.1.3.6.1.4.27399.4.1.3.1.1.0`, which omits the `1` after `.4`. The named path is `rossVideo.xpression.xpressionObjects.xpressionAppMib.xpressionAppObjects.xpNumberOfApps.0`. The public `ROSS-MIBS-20220314.zip` downloaded in this pass contains openGear card MIBs and `ROSS-VIDEO.mib`. It does not contain the XPression MIB files. Those files ship with the xpMonitor installer. GitHub code search for `ROSS-XPRESSION-MIB` returned no file. XPression Monitor v11.0 added a custom SNMP community option. A factory community was not printed in the pages checked.
- Inception: the Inception configuration guide says the Inception SNMP agent uses `ROSS-VIDEO.mib` and `RWP-MIB.mib`. The guide says that changing the community string from `public` requires the new password on the NMS. Polling port and trap destinations are configurable. No Inception serial OID was printed. `RWP-MIB` was not in the 2022 public zip.
- Source: https://www.manualslib.com/manual/4773899/Ross-3500dr-020-12-0.html?page=32
- Source: https://documentation.rossvideo.com/files/software/mibs/ROSS-MIBS-20220314.zip
- Source: https://help.rossvideo.com/inception/help/v17.5/ConfigHelp/Online_Help_System/Procedures/Monitoring_the_System/Manage_the_Inception_SNMP_Agent.htm

## Snell Sirius 800

- PEN: existing discovery rows use Snell PEN 7995 for Sirius 850 and Pro-Bel PEN 6419 for the Sirius product node in `PROBEL-COMMON`. A walk is required before choosing the enterprise.
- Notes: The Sirius 800 manual says Nucleus 2463 and Nucleus 2450 controllers support SNMP control and SNMP monitoring. SNMP is off unless `UseSNMP=1` in `Network.ini`; the omitted default is 0. The `[SNMP]` section sets sysDescr, sysContact, sysLocation, sysName, get and set communities, and trap managers. The manual example sysName is `2450`. Get and set community names are configurable. The checked manual text does not print factory community defaults. DataMiner connector defaults `public` and `private` remain connector defaults. The manual says a remote reset of the 2463 controller should check OID `2.5.6` for the active controller; the full numeric prefix was not printed on that page. No public Sirius MIB file was retrieved.
- Source: https://manualzz.com/doc/7236167/snell-sirius-800-830--840--850-router-user-manual
- Source: https://docs.dataminer.services/connector/doc/Snell_Wilcox_Sirius_850.html

## Aiphone IX Series

- PEN: 43483. IANA lists AIPHONE CO., LTD. The registration contact mailbox is `soft_snmp`.
- Notes: The IX Series network and security summary lists HTTP, HTTPS, SIP, RTP, RTSP, ONVIF, SFTP, SMTP, DHCP, NTP, DNS, IGMP, and MLD. UDP or TCP 161 and 162 are not listed. Default station address is `192.168.1.160`. No Aiphone MIB or child OID under 43483 was found. oid-base lists the enterprise root only.
- Source: https://aiphone.com/wp-content/uploads/IX-Series-Network-Security-Summary-2.pdf
- Source: https://oid-base.com/get/1.3.6.1.4.1.43483

## Aviwest AIR

- PEN: no Aviwest PEN was confirmed. Haivision PEN 25433 is already documented for Makito encoders. Do not classify an Aviwest AIR unit as a Makito from the Haivision acquisition alone.
- Notes: An AIR Series manual specifications table lists management as SNMP. The checked manual text does not print a MIB filename, community, or numeric OID. Aviwest MANAGER monitors transmitters through a REST API.
- Source: https://www.easymanua.ls/aviwest/air-series/manual

## EAW, Pixelhue, PIXERA, Pandoras Box, Pixotope, and Broadcast Sports

- EAW UXA amplifiers: Resolution 2, the HTML interface, Dante, and OSC are documented. The UXA4416 manual lists model, serial number, UID, and firmware on the system info page. The checked manuals do not mention SNMP. No EAW PEN was found in the IANA file.
- Pixelhue 4K ViewPro: the user manual documents Web GUI control and Ethernet communication settings. SNMP is not mentioned. No Pixelhue PEN was found.
- AV Stumpfl PIXERA: health data is available through IPMI and the PIXERA JSON API. The checked IPMI and API pages do not document a PIXERA SNMP agent or MIB. No AV Stumpfl PEN was found.
- Christie Pandoras Box: the ports list names TCP 23, 80, 1300-1303, 6211-6214, VNC 5900, CITP 6920, and multicast health reports. UDP 161 and 162 are not listed.
- Pixotope: machine health uses the Pixotope diagnostics service and a JSON gateway on port 16208. No Pixotope or Zero Density PEN was found.
- Broadcast Sports Real Freedom: IRX-3811/IRX-3812 and the data transmitter manuals describe Ethernet camera control and an HTTP page. The checked manual text does not mention SNMP.
- Source: https://eaw.com/wp-content/uploads/2025/01/UXA4416-User-Manual.pdf
- Source: https://pixera.helpjuice.com/en_US/server-options-and-controls/power-control-of-pixera-servers-via-ipmi
- Source: https://help.pixotope.com/phc/26.4/monitoring-machine-health-production

## ViaSat SurfBeam 2, Wavecentral, Canare, and Neutrik

- ViaSat PEN 14668. The SurfBeam 2 datasheet says the terminal supports SNMP-based remote management. The installation guide says MIB downloads are on the password-protected ViaSat customer portal. No public SurfBeam MIB or serial OID was retrieved. Local status is also exposed as CGI pages on the modem.
- Wavecentral PEN 14925. IANA lists Wavecentral, L.L.C. No public MIB or child OID was found. Do not confuse this registrant with Ubiquiti Wave radios under PEN 41112.
- Canare PEN 31462. No public MIB was found.
- Neutrik: no Neutrik PEN was found. Connector products checked do not publish an SNMP MIB.
- Source: http://visat.bg/sites/default/files/ViaSat_Surfbeam2_terminal_Datasheet.pdf
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## ServiceNow use

Classify Valcom IP endpoints on sysObjectID `1.3.6.1.4.1.32546.1` after SNMP is enabled, and parse MAC and software revision from sysDescr. Classify Datum M7 modems from PEN 31968 together with the M7 branch `1.3.6.1.4.1.31968.3.1.3`, and read serial from the modem status until a private serial OID is confirmed from the MIB. For XPression, require the `1.3.6.1.4.1.27399.4` branch. Do not use the printed `xpNumberOfApps` example until the missing enterprise arc is confirmed on a walk. Enable Sirius SNMP before Discovery.
