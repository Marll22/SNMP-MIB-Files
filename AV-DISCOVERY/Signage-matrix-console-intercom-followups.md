# Signage, matrix, console, and intercom follow-ups

SNMP identification notes for ServiceNow Discovery. Numeric OIDs are recorded only when a checked source published them. Pull request #14 head `678774df` was current at the start of this pass. Pull request #14 changes `OID/C/Cisco/OIDS.csv` and many Cisco MIB files, so this branch did not modify those files. `C/Cisco/CISCO-VISION-MIB.mib` is already stored on this branch. PESA, NVISION, RFOptic, and the earlier intercom and optical notes were already on the remote branch in `66772dc9`.

## Cisco Vision Director and DMP

- PEN: 9. The stored module assigns `ciscoVisionMIB` to `{ ciscoMgmt 1051 }`, which is `1.3.6.1.4.1.9.9.1051`.
- The stored MIB describes Director service status, DMP HDMI and online status, NTP and PTP sync, interface counters, and CPU raw counters. DMP TV status `ciscoVisionDmpTvOnOff` is `1.3.6.1.4.1.9.9.1051.3.1`. The stored MIB says 0 is On, 1 is Off, and -1 is Unknown.
- Cisco Vision Dynamic Signage Director release notes for 6.4 say SNMP on Director is disabled until it is enabled under More, SNMP Configuration. The same notes say DMP SNMP support starts in release 6.4, uses SNMPv2c, and that the DMP community string is `public` and is not configurable.
- The release notes DMP TV table prints 1 as On and 0 as Off. That disagrees with the stored MIB. Use the stored MIB values, and confirm a live walk.
- The release notes also list UCD disk and memory OIDs for the DMP, including `1.3.6.1.4.1.2021.9.1.9.1` for disk percentage used.
- Source: `C/Cisco/CISCO-VISION-MIB.mib`
- Source: https://www.cisco.com/c/en/us/td/docs/Sports_Entertainment/cisco-vision/dynamic-signage-director/release-notes/6-4/cv-dsd-relnotes-6-4.html

## VBrick

- PEN: 4289. IANA assigns 4289 to VBrick Systems, Inc.
- Current DME documentation says the appliance supports SNMPv2 and SNMPv3 traps. Defined traps use the root OID `1.3.6.1.4.1.4289` with text for disk-space threshold and CPU threshold. The page does not print a more specific trap OID.
- The same page says SNMP reads are disabled by default, SNMPv3 username default is `SNMPadmin`, trap mode default is disabled, and up to 4 trap destinations can be configured. Read access is documented for HOST-RESOURCES-MIB, UCD-SNMP-MIB, IP-MIB, and IF-MIB. The page says current DMEs support MIB-I and not MIB-II.
- Older VB4000, VB5000, and VB6000 manuals say the MIB files are `VBrick_box2.mib` and `VBrick_reg.mib`, stored with the appliance release. Those files were not found as a public download. GitHub code search for `vbrickBox2` returned no files.
- ManageEngine OpManager lists a Vbrick 4200 template OID `.1.3.6.1.4.1.4289.1.2.1.2`. The page does not name the object. oid-base lists an undescribed child `1.3.6.1.4.1.4289.3`. Do not treat either value as a confirmed sysObjectID without a walk.
- Source: https://dmedocs.vbrick.com/docs/snmp-traps
- Source: https://www.manageengine.com/network-monitoring/device-discovery/vbrick-4200-performance-monitoring.html

## Solid State Logic C10 HD

- PEN: 28174. IANA assigns 28174 to Solid State Logic.
- The C10 HD installation guide says the SBC is the SNMP agent for the Blackrock DSP card, the console, and the RIO unit. The guide says the SBC supports SNMPv1 and SNMPv2 and not SNMPv3. MIB files are stored on the SBC at `/usr/share/snmp/mibs`, named for the Blackrock DSP card and console and for the B-RIO. The guide says no C10 objects are writable.
- The guide names objects including `sslC10SerialNumber`, `sslC10ModelString`, `sslC10SoftwareVerString`, `sslC10UptimeString`, and traps including `sslC10DspReboot` and `sslC10Psu1Fail`. The extracted guide text does not print numeric OIDs. No public C10 MIB file was retrieved.
- The same guide says the default public community is `public`, the default private community is `private`, and the default trap community is `public`. The trap receiver is configured as a computer hostname.
- Live and System T notes remain in the existing Solid State Logic identification row. Those products export the MIB from the console.
- Source: https://www.solid-state-logic.co.jp/docs/C10_HD_Installation_Guide.pdf

## NovaStar Taurus

- The Taurus SNMP test guide says Taurus multimedia players answer SNMP GET, SET, and TRAP. The guide sets MIB Browser port to 4700 and SNMP version to 2. It points to a separate OID spreadsheet. That spreadsheet was not retrieved from this host: docs.vnnox.com failed the TLS connection, and guessed OSS URLs returned HTTP 404.
- Do not copy COEX or H Series serial and MAC OIDs onto a Taurus player until a walk or the Taurus spreadsheet confirms them. Existing NovaStar rows already record that H Series and COEX documents disagree on serial and MAC positions under `1.3.6.1.4.1.319.10.10.1`.
- Source: https://docs.vnnox.com/download/attachments/28312255/Taurus%20Series%20Multimedia%20Players%20SNMP%20Test%20Guide-V1.0.0.pdf?api=v2

## PureLink MAX2

- The MAX2 frame product sheet lists SNMP Remote Monitoring as a chassis feature. The MAX2 owner's manual pages checked describe RS-232, LAN, and product ID commands and do not print an SNMP community, MIB name, or numeric OID. No PureLink or Dtrovision PEN was found in the IANA file used by this repository.
- Source: https://support.purelinkav.com/

## ONELAN

- PEN: 42971. IANA assigns 42971 to ONELAN LIMITED. oid-base lists no described children under that enterprise number.
- The Net-Top-Box user guide extract checked does not mention SNMP. Monitoring in the older DSM announcement is described as status reports and email alerts. No public ONELAN MIB was found.
- Source: https://oid-base.com/get/1.3.6.1.4.1.42971

## Interra Systems ORION

- PEN: 39140. IANA assigns 39140 to Interra Systems, Inc.
- The ORION product page and datasheet say the monitor can send SNMP and SNMPv3 traps and alerts. Neither source prints a MIB file, community default, or numeric OID. Do not confuse this with Delta Electronics ORION-BASE-MIB under PEN 20246.
- Source: https://www.interrasystems.com/pdf/datasheet/orion-datasheet.pdf

## Products checked with no SNMP agent documentation

- Visix AxisTV: the AxisTV 7 comprehensive manual extract lists TCP and UDP ports and a Remote Control API. The extract does not mention SNMP. SolarWinds THWACK templates monitor AxisTV Content Manager and Channel Player with WMI.
- IAdea XMP players: the firmware manuals and REST API guide checked do not mention SNMP. Management uses HTTP port 8080 and SSDP UDP 1900.
- Korbyt players: CMS help describes heartbeats, check-ins, and a REST player API. The FAQ and player-settings pages checked do not mention SNMP.
- Mvix: the CMS knowledge base describes HTTPS and WebSocket connections to `cms.mvix.com` and a Device NOC. The pages checked do not mention SNMP.
- AOPEN signage players: AiCU documentation describes a cloud portal and optional out-of-band hardware. The AiCU manual extract does not mention SNMP. The AOPEN page says AiCU reaches end of service on December 31, 2026.
- Linsn: download pages list LEDSet, LEDStudio, and controller specifications. No Linsn SNMP MIB or PEN was found. Reverse-engineered notes describe a proprietary Ethernet protocol, not SNMP.
- YESCO: PrismView manuals describe client software for LED signs. The extracts checked do not mention SNMP. No YESCO PEN was found.
- NEXCOM PowerDigiS: the PowerDigiS V2 player manual checked does not mention SNMP. A 2013 NEXCOM brochure lists SNMP MIB-II for wireless access-point products, which are not the signage player. IANA 17773 is NEXCOM International Co., LTD.
- Martin P3 System Controller: Martin product pages list remote management by internal webpages and syslog. The P3 FAQ lists Martin P3, sACN, Art-Net, and Kinesys K2. SNMP is not listed.
- Chauvet Net-X II: the Rev. 8 user manual describes Art-Net, sACN, DMX, RDM, and a web server. The manual does not mention SNMP. No Chauvet PEN was found.
- Clear-Com Tempest: the T-Desk manual describes LAN monitoring of BaseStations. The extract does not mention SNMP. HelixNet 4.0 notes that Tempest is discontinued.
- Clear-Com HelixNet: the Arcadia R4.0 user guide extract checked does not mention SNMP. The existing HelixNet identification row already records that the Ethernet module datasheet lists HTTP and does not list SNMP.
- 2N current wiki: the latest HIP SNMP page says traps are not supported and that the MIB file downloads from the device. Existing 2N rows and `TEL2N-MIB` already cover model, serial, and firmware OIDs. This pass did not change those files.

## Classification notes

Add a Discovery SNMP System OID row for Cisco Vision only after a walk shows `1.3.6.1.4.1.9.9.1051` objects or a Cisco sysObjectID already documented for that platform. Classify a VBrick appliance from PEN 4289 only after a walk returns that enterprise tree. Do not classify Visix, IAdea, Korbyt, Mvix, AOPEN, Linsn, YESCO, PureLink, Martin P3, Chauvet Net-X II, Tempest, or HelixNet from SNMP unless a walk shows an agent.
