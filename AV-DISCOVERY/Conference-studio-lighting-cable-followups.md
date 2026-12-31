# Conference, studio, lighting, and cable follow-ups

SNMP identification notes for ServiceNow Discovery. Numeric OIDs are recorded only when a checked source published them. Pull request #14 head `678774df` was current at the start of this pass. This branch did not change PR #14 files. The previous TSL, conference, display, and cable notes were committed in `9587442f`.

## Logitek JetStream recheck

- PEN: 26129. IANA lists Logitek Electronic Systems, Inc.
- Current Logitek support articles checked cover JetStream Server, JET67, IGMP snooping, and Dante. Those articles do not mention SNMP. A 2009 Radio World report previously recorded that JetStream included SNMP among its protocols. No public MIB or numeric OID was found. Do not classify a JetStream unit from PEN 26129 alone.
- Source: https://support.logitekaudio.com/portal/en/kb/articles/how-to-set-up-cisco-catalyst-2960-for-logitek-aoip
- Source: https://oid-base.com/get/1.3.6.1.4.1.26129

## Sonifex AVN MIB download recheck

- PEN: 41871.
- AVN portal, AVN-PXH12, and AVN-CU4-DANTE handbooks say the web UI Download button retrieves `SONIFEX-MIB` and `SONIFEX-GPIO-MIB`. The handbooks print `sysLocation` `1.3.6.1.2.1.1.6` and `sysContact` `1.3.6.1.2.1.1.4`. Community `public` is documented as allowing any SNMP master to query the device. A GPI state change sends a trap. The AVN MIB files were not available as a public download in this pass. The stored `SONIFEX-MIB` remains the RB-SD1IP module.
- Source: https://sonifex.com/company/logos-images/handbooks/avn_portals.pdf
- Source: https://sonifex.com/company/logos-images/handbooks/avn-pxh12.pdf

## Solid State Logic System T recheck

- PEN: 28174.
- The System T installation guide says System T supports SNMPv3 and that the MIB exports to USB. The Live help page documents username, authentication, privacy, an Enabled button, and Export MIB. Reported items include connectivity and Dante primary and secondary network status. System T V3.2.8 notes add surface CPU temperature, disk usage, and per-I/O-device PSU and NIC tables. No public MIB file or numeric OID was found. Existing SSL rows already cover this.
- Source: https://www.cablateam.com/wp-content/uploads/2021/02/System-T-Installation-Guide-Rev-H.pdf
- Source: https://livehelp.solidstatelogic.com/Help/OptionsNetwork.html

## Conference and classroom devices

- HoverCam: technical documents list RS-232 control for Ultra 8 and CenterStage panels. The Pilot 3 manual documents an RJ45 port for imaging and does not mention SNMP. No HoverCam PEN was found.
- Revolabs HD: the HD Single/Dual guide checked does not mention SNMP. Revolabs is now a Yamaha brand. Yamaha PENs 1182, 12419, and 57578 were not assigned to Revolabs HD bases. No Revolabs MIB was found.
- Phoenix Audio Technologies: Stingray MT700 manual documents a web dashboard and prints model, firmware, IP, MAC, and serial on the device information page. The checked manual text does not mention SNMP. Condor specifications list web, FTP, TFTP, and DHCP management and do not list SNMP. No Phoenix Audio PEN was found.
- Source: https://www.hovercam.com/support/technical-documents
- Source: https://www.markertek.com/Attachments/Manuals/Revo/02-HDDUAL-NM-Manual.pdf
- Source: https://res.cloudinary.com/iwh/image/upload/q_auto,g_center/assets/1/26/TelyCam_MT700_User_Manual.pdf

## Studio processors and interfaces

- Grace Design m908: the user manual documents a web UI over Ethernet and DHCP or link-local addressing. The checked manual text does not mention SNMP. No Grace Design PEN was found.
- Mytek: the support page lists drivers, firmware, and manuals. No SNMP MIB was listed. No Mytek PEN was found.
- Drawmer, Audient, Steinberg, Metric Halo, and Rupert Neve Designs: searches in this pass found no public SNMP MIB, and the IANA list checked has no matching PEN for those manufacturers.
- Source: https://gracedesign.com/support/manuals/m908_user_manual_RevQ.pdf
- Source: https://mytek.audio/support

## Lighting and control

- LiteGear LiteDimmer Spectrum: the AC600 guide lists DMX, RDM, Art-Net, and sACN. The checked guide text does not mention SNMP. No LiteGear PEN was found.
- Quasar Science: the protocol page lists DMX, Art-Net, and sACN. SNMP is not listed. No Quasar PEN was found.
- Elinchrom: Studio software controls flashes over Skyport, USB, and Bluetooth. SNMP is not listed. No Elinchrom PEN was found.
- Episode Response Series amplifiers: the installation guide documents a browser UI, default login `episode` / `episode`, and OvrC. The checked guide text does not mention SNMP.
- Vantage InFusion: integration notes document Host Command on TCP 3001, ACI on ports 2001 and 2010, and an optional BACnet/IP controller. The sources checked do not mention SNMP. No Vantage PEN was found.
- Source: https://www.litegear.com/download/583/spectrum-os-3-1/45934/litedimmer-spectrum-ac-600-user-guide-os-3-1.pdf
- Source: https://www.quasarscience.com/blogs/virtual-production/protocols
- Source: https://elinchrom.com/en/Home/Shop/Software/Elinchrom_Studio_Software?id=EL-0002
- Source: https://cn.control4.com/docs/product/episode-response-series-amplifier/installation-guide/english/revision/F/episode-response-series-amplifier-installation-guide-rev-f.pdf
- Source: https://docs.harnessautomation.com/gem/admin/drivers/vantage_infusion

## Passive cable brands

- Cordial, Van Damme, and Clark Wire product pages checked list analog, DMX, and Ethernet cable. Those pages do not describe an SNMP agent. No matching PEN was found.
- Source: https://www.cordial-cables.com/en/data-cables
- Source: https://www.van-damme.com/vandamme_product/van-damme-smart-control-signal-dc-automation-cable/
- Source: https://www.clarkwire.com/cables/network

## Classification notes

Do not classify HoverCam, Revolabs HD, Phoenix Audio, Grace Design, Mytek, Drawmer, Audient, LiteGear, Quasar Science, Elinchrom, Episode amplifiers, Vantage InFusion, Cordial, Van Damme, or Clark Wire from SNMP unless a later walk shows an agent. Keep Logitek classification dependent on a live walk, because current support pages do not document SNMP.
