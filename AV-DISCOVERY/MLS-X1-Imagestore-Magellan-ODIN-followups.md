# MLS-X1, Imagestore, Magellan, ODIN, and remaining switcher and graphics notes

SNMP identification notes for ServiceNow Discovery. Numeric OIDs are recorded only when a checked source published them. Pull request #14 head `678774df` was current at the start of this pass. This branch does not change QSC, Vizrt, Sony, Harris, or Ross MIB and OID files, because pull request #14 already updates those files. PESA, NVISION, RFOptic, and the earlier intercom and optical notes were already on the remote branch in `66772dc9`.

## Sony MLS-X1

- PEN: 122. IANA lists Sony.
- The MLS-X1 product page lists optional license `MZS-X1SN` as the SNMP Agent License.
- The MLS-X1 user guide says MLS Manager can provide box and control-panel information to an SNMP manager through the MLS Manager SNMP agent. SNMP is enabled on MLS Manager Home > SNMP > Common. The same menu can send an authentication-failure trap and refresh the MIB Product ID.
- The guide configures SNMP v1 and SNMP v2c communities. Printed defaults are read-only `public`, read-write `private`, and trap `unknown`. Up to three communication hosts and three trap hosts can be entered. If every communication-host field is blank, the default communication host is `127.0.0.1`.
- The checked guide pages do not print a private MIB filename, a sysObjectID, or numeric OIDs. Sony support pages checked do not host an MLS-X1 MIB download.
- Do not classify an MLS-X1 from the Sony projector or camera notes.
- Source: https://pro.sony/ue_US/products/video-switchers/mls-x1
- Source: https://www.manualslib.com/manual/3025756/Sony-Mls-X1.html?page=484
- Source: https://www.manualslib.com/manual/3025756/Sony-Mls-X1.html?page=485

## Grass Valley Imagestore 750

- PEN: 3872 is the Miranda enterprise already used by the Kaleido and iControl notes. PEN 4947 is Grass Valley USA.
- The Imagestore 750 v3.0.1 manual says the unit does not permit SNMP control and does provide traps for error states.
- The manual says Miranda makes two MIBs available, one for Miranda and one for Imagestore 750, and that they can be copied from the unit at `/usr/share/snmp/mibs/IMAGESTORE-MIB.txt` and `/usr/share/snmp/mibs/MIRANDA-MIB.txt`. The manual also says to contact Miranda Customer Support for the latest MIBs.
- GitHub code search for `IMAGESTORE-MIB` returned no file. Public copies of those two files were not retrieved. The manual does not print numeric OIDs.
- The DataMiner Imagestore 750 connector uses SNMP port 161. Connector defaults are get community `public` and set community `private`. Those are connector defaults. The connector also uses a serial interface for transition and fade control.
- Source: https://www.manualsdir.com/manuals/796026/grass-valley-imagestore-750-v301.html?page=169
- Source: https://catalog.dataminer.services/details/65c5f67e-f4ca-4d13-a494-00cbd94cbf2c

## Grass Valley AMS Express

- PEN: 4947.
- The AMS Express 1.5 help page says SNMP MIBs are available at `/usr/share/snmp` on either hypervisor and can be copied with WinSCP or a similar tool. The page says to enable SNMP, enter a community string, and optionally enter a trap receiver and port. It does not print a factory community default, a MIB filename, or numeric OIDs.
- The Grass Valley documentation host returned HTTP 403 to automated fetch. The help text above is from the indexed page.
- Source: https://wwwapps.grassvalley.com/manuals/ams_express_v1.5/core/x-cc/content/topic/ams/config/t_amsx_SNMPConfig.html

## Grass Valley AMPP

- PEN: 4947.
- The GV AMPP architecture note describes a cloud-first microservices platform reached through one HTTPS URL. AMPP Control uses JSON over HTTPS REST. The note says the platform is monitored by the AMPP NOC with dashboards. It does not mention SNMP.
- The DataMiner AMPP Manager connector lists fabrics, nodes, and workloads and starts or stops application instances. The connector page does not describe an SNMP connection.
- Do not classify an AMPP workload from the K2 or iControl SNMP notes.
- Source: https://www.grassvalley.com/wp-content/uploads/2025/01/AMPP-System-Architecture.pdf
- Source: https://github.com/SkylineCommunications/dataminer-docs-connectors/blob/main/connector/doc/Grass_Valley_AMPP_Manager.md

## Imagine Magellan SDNO Controller and Magellan panels

- PEN: 29286. The existing Nexio row already uses this Imagine Communications enterprise. The SDNO manual names `InfrastructureNetwork29286.mib`.
- The Magellan SDNO Controller installation manual says the controller runs an SNMP agent. Notifications are sent for alarms, device state, and CCSP events. A protocol service translates SNMP requests to LRC routing commands and CCSP control commands.
- Generic MIBs named by the manual are `InfrastructureNetwork29286.mib`, `SDNO_Controller.mib`, and `Routing.mib`. The MIB Generator Utility is at `http://<controller>/mib/`. Controller MIBs are downloaded from the controller. Frame and module MIBs are generated at run time and list module OID, version, product ID, and slots.
- SNMP is enabled through the Windows SNMP service on the primary and secondary controllers. The fetched manual text says to add community `public`, and to add `private` for READ WRITE.
- The Magellan Router Control Panel manual describes CCSP, LRC, and XY pass-through control. The checked panel manual text does not describe an SNMP agent on the panel.
- The NUCLEUS SNMP Device Control manual says NUCLEUS can control and monitor third-party SNMPv1 or SNMPv2c devices. That option is an SNMP manager. It does not say the NUCLEUS panel answers SNMP for its own identity.
- Public copies of `SDNO_Controller.mib` and `Routing.mib` were not retrieved. The checked manual pages do not print numeric OIDs.
- Source: https://manualzz.com/doc/26726914/imagine-communications-magellan-sdno-controller-sdn-orche...
- Source: https://manualzz.com/doc/28063806/imagine-communications-rcp-magellan-router-control-panel-...
- Source: https://manualzz.com/doc/6472429/imagine-communications-nucleus-snmp-device-control-option...

## Evertz Magnum and DreamCatcher

- PEN: 6827.
- The MAGNUM-SDVN user manual describes an SNMP Control app that sets configuration and monitoring functions of SNMP-enabled devices. The checked pages describe Magnum as a manager of other devices. They do not say the Magnum server answers SNMP for its own identity, and they do not print a Magnum sysObjectID.
- The DataMiner DreamCatcher connector is for DreamCatcher Manager and uses serial and web connections. The Companion module controls DreamCatcher on TCP port 5001. Neither source mentions SNMP.
- Do not classify Magnum or DreamCatcher from the 7800 frame-controller sysObjectID prefixes.
- Source: https://www.manualslib.com/manual/3326348/Evertz-Magnum-Sdvn.html
- Source: https://catalog.dataminer.services/details/b301df0e-3b8a-44fb-a698-220147c4e019
- Source: https://bitfocus.io/connections/evertz-dreamcatcher

## Viz Graphic Hub

- PEN: 27566.
- The Viz Engine SNMP support page says the Vizrt subtree is `1.3.6.1.4.1.27566`, with Viz Engine as product 1 and Viz Graphic Hub as product 2. Graphic Hub uses `VizGraphicHubSnmpExt.dll`. The page says the supported SNMP version is 2c. The installation example adds Windows community `public` with READ ONLY rights.
- The same page says Graphic Hub status is fetched over REST. It does not publish a Graphic Hub OID table. The Viz Engine OID table remains the only published numeric Vizrt object list in this catalog.
- Graphic Hub 3.9.3 release notes dated 2026-06-10 say the SNMP component was removed from the Graphic Hub bundle installers because it is no longer supported and is deprecated.
- Pull request #14 already updates `OID/V/Vizrt/OIDS.csv`, so this branch does not change that index.
- Source: https://docs.vizrt.com/viz-engine-guide/5.4/SNMP_Support.html
- Source: https://documentation.vizrt.com/graphic-hub-rn/3.9/Graphic_Hub_Release_Notes.html

## RTS ODIN

- PEN: 24287.
- The ODIN OMNEO Digital Intercom manual revision 03, for versions up to and including 1.1.0, documents Configuration | Advanced | SNMP. The read-only community default is `public`. The trap community default is `trap`. If the read-write field is empty, SNMP is limited to read-only access. Up to five query hosts and five trap targets can be entered.
- The manual does not print numeric OIDs. The existing RTS application-note OIDs under `1.3.6.1.4.1.24287.6.2` were published for ADAM, Zeus, Cronus, RVON, and TM-2000. Do not assume those leaf OIDs are present on ODIN until a walk confirms them.
- The RTS downloads page lists the SNMP and AZedit application note. The fetched downloads page did not list a standalone Telex MIB file.
- Source: https://www.yourside.nl/product/rts-odin-intercom-mainframe/?attachment_id=3799&download_file=xaq7xiv2kxmit
- Source: https://products.rtsintercoms.com/na/en/downloads

## Clear-Com Eclipse HX

- PEN: 42656.
- The Clear-Com Solution Finder page updated 16 January 2024 says that, as of August 2013, the Eclipse matrix does not provide native SNMP support. Status and event-log messages are sent to the EHX configuration PC as clear text with fault codes. The HCI API can poll matrix event data and status.
- A July 2019 Solution Finder page says Eclipse HX does not support native syslog or SNMP messages. Event logs are stored on the EHX PC.
- Do not classify Eclipse HX from an unpublished sysObjectID. Gemini remains the Clear-Com product in this catalog with documented SNMPv2 status parameters.
- Source: https://clear-com.atlassian.net/wiki/spaces/SF/pages/158811779/Matrix+Does+the+Eclipse+HX+matrix+support+SNMP
- Source: https://clear-com.atlassian.net/wiki/spaces/SF/pages/193134605/Does+the+Eclipse+HX+the+matrix+generates+a+log+in+an+external+Syslog+or+report+information+by+SNMP

## SLOMO.TV and Chyron PRIME

- SLOMO.TV: the IANA enterprise-numbers file checked in this pass has no Slomo or SLOMO.TV registrant. Product pages for Ripley, Fulcrum, and the replay FAQ describe Ethernet, RS-232/422, GPIO, and LTC. The checked pages do not mention SNMP.
- Chyron PRIME: PEN 20486. The PRIME 5.0 user guide lists automation interfaces gRPC, Intelligent Interface, VDCP, and PBus. The fetched guide text does not mention SNMP. The existing ChyronHego row still has no published sysObjectID.
- Source: https://slomo.tv/products/ripley
- Source: https://help.chyron.com/hc/en-us/article_attachments/31869337981716
- Source: https://www.iana.org/assignments/enterprise-numbers.txt

## ServiceNow use

Classify MLS-X1 only after the `MZS-X1SN` license is installed and SNMP is enabled. Use the printed community defaults only as documented defaults. Download Imagestore, AMS Express, and Magellan MIBs from the device before building a pattern. Do not classify AMPP, Magnum, DreamCatcher, Magellan panels, Eclipse HX, SLOMO.TV, or PRIME from an SNMP System OID row in this catalog. Treat Graphic Hub 3.9.3 and later as having no bundled SNMP component.
