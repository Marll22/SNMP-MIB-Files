# AV switching, power, and control follow-ups

SNMP identification notes for ServiceNow Discovery. Values below are taken from the cited sources. Empty fields mean the checked source did not publish that value.

## Roland Pro A/V

- PEN: no Roland Corporation registration was found in the IANA file checked
- Notes: V-600UHD and V-160HD remote-control documents describe LAN control over TCP 8023 and RS-232. SNMP is not listed. No MIB file was found.
- Source: https://static.roland.com/assets/media/pdf/V-600UHD_reference_eng01_W.pdf
- Source: https://static.roland.com/assets/media/pdf/LAN_RS-232_Basic_Control_Commands_eng02_W.pdf

## Decimator Design

- PEN: no Decimator Design registration was found
- Notes: MD-HX is controlled over USB. The hardware manual does not describe Ethernet or SNMP. SED Systems Decimator D3 is a different product and is not this AV converter line.
- Source: https://decimator.com/specs/MD-HX_HARDWARE_MANUAL_FV2.0.pdf

## Behringer, Midas, and WING

- PEN: no Behringer or Music Tribe registration was found. IANA 3794 is Midas Communication Technologies Private Limited, and 16124 is X32 Pty Ltd. Those registrations were not treated as the mixer brands.
- Notes: X32 and M32 use OSC on UDP 10023. WING uses UDP 2223 and TCP/UDP 2222. The protocol documents checked do not describe SNMP.
- Source: https://x32ram.com/wp-content/uploads/download-files/X32-OSC.pdf
- Source: https://cdn-media.empowertribe.com/f255e02a7d164692b3ac2aff862cfcad/WING%20Remote%20Protocols%20FW%203.0.6.pdf

## BirdDog

- PEN: no BirdDog registration was found
- Notes: The port list documents HTTP 80, REST API 8080, VISCA over IP UDP 52381, and NDI ports. SNMP is not listed.
- Source: https://desk.birddog.tv/portal/en/kb/articles/network-ports-required-by-birddog-cameras-and-converters

## Neat

- PEN: 59650, Neatframe LTD
- Notes: The technical security specification describes a web API and does not list SNMP.
- Source: https://support.neat.no/wp-content/uploads/2025/07/Neat-Technical-Security-Specification.pdf

## Control4

- PEN: 35177
- Notes: A 2017 forum post says an HC800 `snmp.conf` set sysObjectID to `1.3.6.1.4.1.35177`, and that OS 2.10 dropped the SNMP agent. A walk of that enterprise returned no such object, while Net-SNMP UCD objects still answered. No public Control4 MIB file was found.
- Source: https://www.c4forums.com/forums/topic/24838-snmp-experts/
- Composer Pro user guide revision M names MIBs `CONTROL4-DIRECTOR-MIB`, `CONTROL4-GLOBAL-REG`, and `CONTROL4-TEST-MIB`, installed with Composer 2.2. The guide says SNMP is enabled by default after OS 2.2, and that community strings default to Read: Public and Write: Private. Those MIB files were not retrieved as a public download.
- Source: https://docs.control4.com/docs/product/composer-pro/dealer-user-guide/revision/M/composer-pro-user-guide-rev-m.pdf

## Savant

- PEN: 60821, Savant Technologies, Inc., contact email at savant.com
- Notes: No public Savant MIB or sysObjectID mapping was found in this pass.
- Source: https://www.iana.org/assignments/enterprise-numbers

## WattBox and Snap One

- PEN: no WattBox or SnapAV registration was found
- Notes: WattBox IP PDUs use a Telnet/SSH protocol on ports 23 and 22. The optional WB-UPS-NMC card documents SNMP v1/v2 and standard RFC 1213 and RFC 1628 MIBs. No WattBox private MIB was found.
- Source: https://www.snapav.com/wcsstore/ExtendedSitesCatalogAssetStore/attachments/documents/PowerManagement/ProtocolsAndDrivers/SnapAV_Wattbox_API_V2.4.pdf
- Source: https://www.snapav.com/shop/en/snapav/wattbox-ups-network-management-card-wb-ups-nmc-a

## Furman and Panamax BlueBOLT

- PEN: no Furman registration was found
- Notes: BlueBOLT-CV2 documents HTTP, Telnet, and XML over UDP 57010. SNMP is not listed in the card manual.
- Source: https://s3.niceforyou.support/products/BLUEBOLT-CV2/pdf_BlueBOLT-CV2_manual.pdf

## AVPro Edge

- PEN: 56783, AVPro Global Holdings
- Notes: Domotz lists AVPRO-MIB. GitHub code search, Observium, and the pysnmp MIB distribution did not return the file. MXNet switches document SNMP v1/v2c/v3 management. No numeric private OID was published in the pages checked.
- Source: https://help.domotz.com/sensors-alerts-setup/mibs-currently-available-in-domotz/
- Source: https://creationnetworks.net/products/avpro-edge-12x-10g-copper-poe-stackable-managed-switch-with-six-10g-25g-sfp28

## Gefen

- PEN: no Gefen registration was found
- Notes: EXT-CU-LAN documents a web server, Telnet, and UDP. SNMP is not listed in the user manual checked.
- Source: https://charmex.net/downloads/ext-cu-lan_user_manual-_1078_11.pdf

## Key Digital

- PEN: 17290
- Notes: KD-IP922 manuals document TCP/IP, RS-232, and IR control. SNMP is not listed.
- Source: https://images.salsify.com/image/upload/s--colNLZZS--/0be09e4f713722a27a55b59dcf8891d919d74df9.pdf

## Aurora Multimedia

- PEN: no Aurora Multimedia registration was found. Aurora Networks 9204 is a different organization.
- Notes: IPX control is Telnet and IPBaseT Manager. The user guides checked do not document SNMP.
- Source: https://www.conferenceroomav.com/pdf/IPX-Series-Users-Guide-180101.pdf

## Visionary Solutions

- PEN: no PacketAV registration was confirmed
- Notes: PacketAV Sentinel sends SNMP alerts as a manager. The Duet manuals checked do not publish a device MIB.
- Source: https://www.svconline.com/the-wire/visionary-solutions-sentinel-software-makes-av-network-monitoring-easy

## kvm-tec

- PEN: 59338
- Notes: No public kvm-tec MIB file was found.
- Source: https://www.iana.org/assignments/enterprise-numbers

## Bittree

- PEN: no Bittree registration was found
- Notes: Patch32A is configured with Dante Controller. No SNMP MIB was found.
- Source: https://www.getdante.com/product/bittree-patch32a/

## BSS Soundweb London

- PEN: no BSS registration was found
- Notes: Third-party control uses London Direct Inject on TCP 1023. CobraNet-equipped BLU frames can use the Peak Audio CobraNet MIB already in the repository. No BSS private MIB was found.
- Source: https://help.harmanpro.com/en_US/soundweb-london-third-party-control

## Tightrope Carousel

- PEN: no Tightrope registration was found
- Notes: The Carousel manual documents a Remote Data Adaptor XML interface. SNMP is not described in the extracted manual text.
- Source: https://www.fullcompass.com/common/files/26070-TightropeMediaSystemsCarouselSystemUserManual.pdf

## Appspace

- PEN: no Appspace registration was found
- Notes: Device tasks use HTTP, sockets, and scripts. No Appspace MIB was found.
- Source: https://community.appspace.com/devices-198/device-tasks-define-task-517

## Chauvet and Martin

- PEN: no Chauvet or Martin Professional SNMP registration was confirmed
- Notes: Fixture manuals document DMX, Art-Net, sACN, and RDM. No SNMP MIB was found.
- Source: https://chauvetprofessional.com/wp-content/uploads/2023/11/STRIKE_Array_4C_UM_Rev5.pdf
- Source: https://www.martin.com/en-US/support_downloads

## Matrox Monarch

- PEN: 900
- Notes: Monarch HD control is an HTTP API. The technical specification lists RTMP, RTSP, and HTTP, not SNMP. Maevex SNMP notes remain in `AV-DISCOVERY/Matrox.md`.
- Source: https://www.matrox.com/wp-content/uploads/2026/08/en_monarch_hd_dev_tools_reference_guide.pdf

## AJA follow-up

- Notes: The official AJA SNMP MIB zip v1.0.0 contains only the FS1, FS1-X, FS2, FS4, FS-HDR, and root modules already stored under `A/AJA Video Systems`. The official files use `OCTET-STRING` in several modules. The repository copies already use the SMIv2 spelling `OCTET STRING`. No Ki Pro, HELO, or BRIDGE MIB was in that zip.
- Source: https://www.aja.com/support/item/7966

## Haivision follow-up

- Notes: Makito documentation still says HAI-VISION-MIB, HAI-AVT-STREAM-MIB, and HAI-HDC-MIB are copied from the unit. GitHub code search for those module names returned no file. Existing Zabbix OIDs remain in `OID/H/HaiVision/OIDS.csv`.
- Source: https://doc.haivision.com/MakitoXDec/2.5.2/supported-mibs

## ServiceNow use

Do not add SNMP classifiers for products whose sources document only Telnet, HTTP, OSC, Dante, or USB control. Where a PEN is listed and no MIB was retrieved, record the enterprise root only.
