# TSL PAM, conference, display, and cable follow-ups

SNMP identification notes for ServiceNow Discovery. Numeric OIDs are recorded only when a checked source published them. Pull request #14 head `678774df` was current at the start of this pass. Pull request #14 did not change Television Systems, Televic, Actiontec, Brunke, or Wohler files. PESA notes and the earlier intercom, router, optical, and facility notes were already on the remote branch.

## TSL PD14PMiD

- PEN: 6853. IANA lists Television Systems Ltd.
- Model OID: the PD14PMiD handbook prints `.1.3.6.1.4.1.6853.3.1` as equipment description and version, with example string `PD14PM-iD-xx-V1.03`. The stored TSL-MIB names that object `mdu12Ident`.
- Other useful OIDs: the handbook prints alarm traps under `.1.3.6.1.4.1.6853.2`, including temperature `.2.5`, and the output table `.3.4` with current, power factor, VA, and watts. Those objects are already indexed from the stored MIB. Output index range in the handbook is 1..14.
- Notes: The handbook says the unit sends SNMP traps for GPI changes, fuse failure, temperature threshold, over-current or under-current, and input voltage threshold. Default IP printed is `192.168.100.235`. The checked handbook pages do not print a default SNMP community. Do not treat `mdu12Ident` as unique to MDU12; confirm the identity string.
- Source: https://tslproducts.com/wp-content/uploads/Manuals/Power/pd14pmid-operators-manual-iss1-v1_0_5_2.pdf
- Source: `T/Television Systems/TSL-MIB.mib`

## TSL PAM-IP and PAM2

- PEN: 6853.
- A September 2017 APB report said PAM-IP and MPA1 ranges then added SNMP monitoring and control. The PAM1-IP-3G and PAM2-IP-3G quick start guide checked in this pass documents Ember+, NMOS, and a RESTful API, and does not mention SNMP. The PAM2 MK2 handbook text checked does not mention SNMP. PAM-IP v3.30 and PAM1-IP v3.31 release notes checked do not mention SNMP.
- Firmware zip downloads from tslproducts.com returned HTTP 403 in this environment, so the firmware payload was not inspected. No public PAM MIB or numeric PAM OID was found. Do not classify a PAM unit from `mdu12Ident`.
- Source: https://www.thefreelibrary.com/TSL+Products+simplifies+and+empowers+IP+transition.-a0517442462
- Source: https://tslproducts.com/wp-content/uploads/Manuals/Audio/pam-ip-3g-quick-start-guide.pdf
- Source: https://tslproducts.com/wp-content/uploads/Software%20Downloads/Audio/Release%20notes/pam-ip-release-notes-v3_30.pdf

## TSL MPA1 recheck

- PEN: 6853.
- MPA1 release notes say SNMP support was added in version 1.2.7 on 28 July 2017 for SOLO and MIX SDI, MADI, and DANTE models. TSL product pages say every MPA1 control parameter is available as an SNMP command, including source names, presets, DIM, CUT, and SELECT. The installation manual v1.7 says the monitors can be controlled with a web browser or SNMP. None of those sources print numeric MPA1 OIDs or a default community. The stored TSL-MIB still has no MPA1 subtree.
- Source: https://tslproducts.com/wp-content/uploads/Software%20Downloads/Audio/Release%20notes/mpa1-release-notes-v21e.pdf
- Source: https://tslproducts.com/product/snmp-control-of-the-mpa1-range/
- Source: https://tslproducts.com/hub-resources/integrating-the-mpa1-audio-range-with-snmp/

## Wohler eAMP1

- PEN: 61398. IANA lists Wohler Technologies Inc.
- The eAMP1-S8/16-2MDA user guide documents a web server and, with the optional OPTe package, a JSON API. `GET /api/cf/presets/current` returns `serial_number`, `model`, and `version`. The checked guide text does not mention SNMP. Default address printed is `169.254.1.x`.
- Source: https://cms.wohler.com/wp-content/uploads/eAMP1-S16-2MDA_Manual.pdf

## Televic conference

- PEN: 34907. IANA lists TELEVIC N.V.
- Plixus documentation checked describes REST on TCP 8890 for CoCon, HTTP 9080 or HTTPS 9443 for Confero, and a camera protocol. Default Plixus IP printed is `192.168.0.100`. The checked sources do not mention SNMP or publish a Televic MIB. A PEN registration alone is not evidence of an SNMP agent.
- Source: https://www.iana.org/assignments/enterprise-numbers.txt
- Source: https://conference.televic.digital/knowledgebase/products/plixus/

## Taiden, Gonsin, and DCS 6000

- Taiden HCS-4800: the congress main unit page documents TCP/IP PC control and a web page. The HCS-4800 manual extract checked does not mention SNMP. No Taiden PEN was found.
- Gonsin TL-4300: the datasheet documents TCP/IP PC communication and Gonsin management software. The checked text does not mention SNMP. No Gonsin PEN was found.
- Danish Interpretation Systems DCS 6000: the CU 6105 manual documents TCP/IP control, a CU browser, and SW 6000. The checked text does not mention SNMP. IANA 374 is DIS Research Ltd., which was not confirmed as this conference manufacturer.
- Source: https://www.taiden-europe.com/_files/ugd/33c15c_e4b2ecd5bc084b279d0faf6cbe8fdad7.pdf
- Source: https://www.gonsin.com/uploads/file/tl-4300-desktop-digital-conference-system.pdf
- Source: https://usersmanualguide.com/danish-interpretation-systems/conference-system/dcs-6000/user-manual/26spp

## Bosch DICENTIS and PAVIRO

- DICENTIS manuals list SNMP and LLDP as network requirements for Network Docent. The Network Docent manual says the tool reads RFC1213-MIB2 `.1.3.6.1.2.1` and LLDP-MIB `.1.0.8802.1.1.2`. No DICENTIS private MIB or DICENTIS sysObjectID was published in the sources checked. Do not classify DICENTIS from Bosch camera objects under PEN 3967.
- PAVIRO PVA-4CR12 manuals checked describe IRIS-Net control. The checked text does not mention SNMP.
- Source: https://cdn.adiglobaldistribution.us/pim/Original/10677/UV-01U295774_User-Manual.pdf
- Source: https://keenfinity.blob.core.windows.net/public/documents/Network_Docent_Softw_Operation_Manual_enUS_29589942411.pdf
- Source: https://www.morrisonsav.com.au/uploaded/files/product_documents/bosch_pva-4cr12_user_manual-1.pdf

## Bolin PTZ cameras

- RANGE, R9-420N, R9-418N, and R9-L420N datasheets list SNMP among IP protocols. The B2-210/B2-220 user guide documents default IP `192.168.0.13`, username `admin`, password `admin`, and VISCA over IP port 52381. The network settings pages checked do not show an SNMP tab, community, or OID. No Bolin PEN was found in the IANA list updated 2026-12-29. Do not invent a sysObjectID from the protocol list.
- Source: https://bolintechnology.com/wp-content/uploads/2023/08/RANGE-Indoor-Outdoor-4K-PTZR-Camera-Datasheet-09232026-1.pdf
- Source: https://bolintechnology.com/wp-content/uploads/2023/10/B2-210-B2-220-User-Guide.pdf

## 1 Beyond cameras

- Crestron 1 Beyond PTZ manuals list HTTP, RTP, TCP, UDP, ONVIF, RTSP, and VISCA over IP on port 5500. 1 Beyond Camera Manager shows IP address, MAC address, camera name, serial number, and firmware version. The checked manuals do not mention SNMP. Crestron PEN 3212 remains the control-system enterprise number; do not assume a 1 Beyond camera answers Crestron MIBs.
- Source: https://www.crestron.com/getmedia/677f2d1d-8f17-44eb-b5e9-9db167b4eaa6/mg_pm_1-beyond-ptz

## Wireless presentation and interactive displays

- Airtame: the network integration article lists TCP/UDP 8002, TCP 8080, SSDP on UDP 1900/1901, mDNS on UDP 5353, and NTP. The service ID printed is `urn:airtame-com:device:airtame:1`. The article does not list SNMP. No Airtame PEN was found.
- ScreenBeam 1100: the user manual documents LMI and ScreenBeam CMS. The checked manual text does not mention SNMP. IANA 41462 is Actiontec Electronics Inc. No ScreenBeam leaf OID was found.
- Clevertouch: support pages document RS-232 and LAN control on TCP 4664, plus Radix MDM. The pages checked do not mention SNMP. No Clevertouch PEN was found.
- Avocor: support pages document RS-232 and LAN control, including TCP 4660 on AVE-xx50 and TCP 4664 on H-Series. The pages checked do not mention SNMP. No Avocor PEN was found.
- Newline: STV+ manual documents RS-232 and IP control on TCP/UDP 6688, plus Newline Display Management. The manual text checked does not mention SNMP. IANA 29514 is NewLines Ltd. with a different contact, and was not treated as Newline Interactive.
- Source: https://help.airtame.com/en-us/articles/16823251-how-to-integrate-airtame-into-your-network
- Source: https://www.screenbeam.com/wp-content/uploads/2025/04/SBWD1100_UserManual_v1.pdf
- Source: https://clevertouch.zendesk.com/hc/en-gb/articles/23384984694674-Clevertouch-Quick-Tips-RS232-and-IP-commands
- Source: https://avocorna.zendesk.com/hc/en-us/articles/38395342605965-RS232-IP-Control-Setup-and-Format
- Source: https://newline-interactive.com/wp-content/uploads/2024/11/STV-User-Manual.pdf

## Production monitors and document cameras

- Flanders Scientific BM and CM monitors: the user manual documents LAN control with the FSI IP Remote Utility, GPI, and RS-485. The checked manual text does not mention SNMP. No Flanders Scientific PEN was found.
- TVLogic: published control notes describe a proprietary hex protocol on RS-422 and LAN. SNMP is not described. No TVLogic PEN was found.
- SmallHD: PageOS notes describe the Fleet Control app over Ethernet or Wi-Fi. SNMP is not described. No SmallHD PEN was found.
- Elmo PX document cameras: support pages document RS-232 and TCP 5001 commands. The P10s manual documents RS-232C. Those sources do not mention SNMP. ELMO Cast lists an SNMP on/off setting and TCP/IP plus SNMP in the protocol row, but the manual prints no community, MIB, or OID. No Elmo Co. PEN was found.
- Source: https://staging.flandersscientific.com/uploads/manuals/FSIUserManual.pdf
- Source: https://support.elmousa.com/portal/en/kb/document-cameras/px-cameras/tcp-ip-and-rs232-serial-control-all-px
- Source: https://www.elmoeurope.com/wp-content/uploads/2023/05/6X1VMAA03-R1-gpx_ELMOCast_Manual_EN.pdf

## Hearing loops and passive audio cabling

- Contacta V Series PRO: product pages and the PRO Series manual document LAN setup, self-monitoring, and email alerts. The checked text does not mention SNMP. No Contacta PEN was found. Ampetronic C-Series SNMP notes remain in `Ampetronic.md`.
- Univox hearing-loop pages checked do not mention SNMP. IANA 54074 is Univox, contact `univox.com.br`. Univox the Swedish hearing-loop brand publishes `univox.eu`, so PEN 54074 was not assigned to those drivers.
- Radial Engineering: radialeng.com lists passive DI and switching products. IANA 55506 is Radial, Inc., contact `radial.com`, which is a fulfillment company and not Radial Engineering. No Radial Engineering PEN or MIB was found.
- Whirlwind and Sommer Cable: checked product notes describe analog snakes and stage boxes. No SNMP agent, MIB, or matching PEN was found.
- Source: https://www.contacta.co.uk/products/large-area-loops/v22a-pro-hearing-loop-driver/
- Source: https://univox.eu/products/hearing-loops/
- Source: https://www.radialeng.com/
- Source: https://www.iana.org/assignments/enterprise-numbers.txt

## Optocore and BroaMan PEN

- PEN: 47153. IANA lists Brunke electronic, contact `optocore.org`. The existing MUX22 note still stands: the checked manual describes Optocore Control and does not mention SNMP or a MIB. No public MIB was found under this PEN.
- Source: https://www.iana.org/assignments/enterprise-numbers.txt
- Source: https://broadcastmanufactur.com/wp-content/uploads/2024/07/MUX22_BroaMan_Manual-1.pdf

## Classification notes

Classify a TSL PD14PMiD only after a walk returns PEN 6853 objects and the identity string matches the PD14 example pattern. Do not classify PAM, MPA1, Televic, Bolin, Airtame, ScreenBeam, Clevertouch, Avocor, Newline, 1 Beyond, Flanders, TVLogic, SmallHD, Elmo, Contacta, Univox hearing loops, Radial Engineering, Whirlwind, or Sommer Cable from SNMP unless a later walk shows an agent. Do not use PEN 54074 for Univox hearing loops or PEN 55506 for Radial Engineering.
