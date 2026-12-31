# Camera, codec, and satcom follow-ups

SNMP identification notes for ServiceNow Discovery. Numeric OIDs are recorded only when a checked source published them. Pull request #14 head `678774df` was current at the start of this pass. Pull request #14 did not change Pelco, QVidium, Oncam, or the other files added here. The previous conference, studio, lighting, and cable notes were committed in `ef143c4a`.

## Industrial Video and Control

- PEN: 24951. IANA lists Industrial Video and Control, LLC.
- PTZ-HD30-15-C and AMZ-HD41-3 product pages list SNMP among the camera protocols. No public MIB or numeric OID was found. oid-base shows no child nodes under `1.3.6.1.4.1.24951`.
- Source: https://ivcco.com/products/ptz-hd30-15-c/
- Source: https://ivcco.com/products/amz-hd41-3/

## Anyware Video

- PEN: 22318. IANA lists Anyware Video.
- DubMaster, OneGenie, and Pige Antenne pages list SNMP monitoring. No public MIB or numeric OID was found. IANA 50632 is Anyware LTD, a different registrant.
- Source: https://www.anywarevideo.com/dubmaster-video-server
- Source: https://www.anywarevideo.com/onegenie-integrated-playout

## Modulus Video

- PEN: 22458. IANA lists Modulus Video, Inc.
- A 2006 announcement said the AVC encoders used documented SNMP MIBs and interoperated with Harmonic, Evertz VistaLINK, ILC, Miranda, and Motorola managers. No public MIB file or numeric OID was retrieved. modulusvideo.com did not return a MIB in this pass.
- Source: http://internationalentertainmentnews.blogspot.com/2006/04/modulus-video-mpeg-4-avc-encoders.html

## videoNEXT

- PEN: 20939. IANA lists videoNEXT LLC. The current videonext.com site describes a surveillance VMS. No public MIB or numeric OID was found.
- Source: https://www.videonext.com/about-us

## Pelco Spectra Enhanced

- PEN: 25066. IANA lists PELCO. IANA 63980 is Pelco Solutions and was not used for these cameras.
- Spectra Enhanced 8 firmware release 5.34.0.42 says improved MIB OIDs include manufacturer name, model number, serial number, and version number. The release note does not print the numeric OIDs.
- The Spectra Enhanced and Spectra Pro operations manual documents SNMP v2c and v3, SHA-1 authentication, and AES encryption. It says the MIB is on www.pelco.com/updates. That updates page did not return a MIB file in this pass. Available traps named in the manual are temperature alert, tamper, and storage space.
- The older Sarix SNMP operations manual lists Spectra IV IP and Spectra HD under the camera diagnostic tree already indexed from C5648M-A. Do not assume a Spectra Enhanced camera returns that tree until a walk shows `1.3.6.1.4.1.25066.1`.
- Source: https://www.pelco.com/fs/documents/Spectra-Enhanced-8-PTZ-Firmware-Release-Notes-v5.42.0.44.pdf
- Source: https://www.pelco.com/fs/documents/pelco-spectra-enhanced-ptz-and-spectra-pro-ptz-operations-manual-en.pdf

## Datavideo PTC cameras

- PEN: no Datavideo registration was found in the IANA enterprise file checked.
- PTC-140 and PTC-285 manuals document DVIP, VISCA, Pelco-D, Pelco-P, ONVIF, and the web UI. The fetched manual text does not mention SNMP. PTC-140 default IP printed in the manual is `192.168.5.163`. PTC-285 default login printed in the manual is admin/admin.
- Source: http://resource.datavideo.com/Instruction_Manuals/PTC-140_E7_A5_EN.pdf
- Source: https://www.bhphotovideo.com/lit_files/1220750.pdf

## Marshall VS-104 recheck

- The VS-104-3GSDI and VS-541 manuals still document SNMP listen port 161 and trap port 162, SNMPv1 and SNMPv2c, and no private MIB or default community.
- Source: https://marshall-usa.com/pdf/VS-104-3GSDI_v1.0_KM_03-29-16.pdf

## March Networks

- PEN: 4784. IANA lists March Networks.
- The January 2025 product hardening guide says recorder SNMP is version 1, does not use traps, and is disabled by default. Enablement uses the `Setsnmp` command on the provisioning interface over SSH port 22. Smart Deploy 6.13 documents SNMPv3 setup for recorders on firmware 6.9.0 or later. No public MIB or numeric OID was found.
- Source: https://www.marchnetworks.com/wp-content/uploads/2025/02/MN_Product-Hardening-Guide_EN_01-2025.pdf

## IndigoVision

- PEN: 29908. IANA lists IndigoVision Ltd.
- Transmitter datasheets list SNMP. A BMC Helix page records VP818P82 sysObjectID `1.3.6.1.4.1.1575.1.5`. IANA 1575 is TU Braunschweig, not IndigoVision. Do not classify an IndigoVision device from enterprise 1575. No public IndigoVision MIB was retrieved.
- Source: https://oid-base.com/get/1.3.6.1.4.1.29908
- Source: https://docs.helixops.ai/bin/IT-Operations-Management/Discovery/BMC-Discovery/Configipedia/What-you-can-discover/Supported-SNMP-devices/IndigoVision/

## Jupiter Systems

- PEN: 435. IANA lists Jupiter Systems.
- The Canvas product page says fan speed, temperature, and RAID status can trigger SNMP traps. No public MIB or numeric OID was found.
- Source: https://www.jupiter.com/video-wall-processors/canvas/

## Intellian

- PEN: 57713. IANA lists Intellian Technologies, Inc. IANA 24156 is Intelliant, a different registrant.
- v240C and v85NX manuals document SNMP v1/v2 community, SNMP v3, and trap IP/port. They do not print numeric OIDs. The DataMiner connector defaults are read `public` and write `private`, port 161. No public MIB was retrieved.
- Source: https://intelliantech.s3.amazonaws.com/d/v85NX/v85NX_Manual.pdf
- Source: https://catalog.dataminer.services/details/dcf0fa7c-1b05-4179-b56a-2c29a78dfe77

## Digital Watchdog

- PEN: no Digital Watchdog registration was found in the IANA enterprise file checked.
- MEGApix manuals document SNMPv1, SNMPv2, and SNMPv3, including read and write community fields. The DWC-MV74Wi series specification lists SNMPv1/v2c/v3 (MIB-2). No private MIB or numeric OID was found.
- Source: https://digitalwatchdog.s3.us-west-1.amazonaws.com/_downloads_2025/_archives/DW_MAN_DWC-MV74Wi%20Series_Rev0320.pdf

## Speco Technologies

- PEN: 65032. IANA lists Speco Technologies.
- The IP camera web setup manual prints default SNMP port 161, read community `public`, write community `private`, and trap port 162. It does not print private OIDs. No public MIB was found.
- Source: https://specotech.com/wp-content/uploads/2020/03/IP-camera-web-setup-manual-v1.3.pdf
