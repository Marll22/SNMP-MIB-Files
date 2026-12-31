# Test equipment, transmitters, AoIP, and lighting follow-ups

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source or from a MIB already stored in this repository. Empty cells mean the source did not publish that value.

## Omnitek

- PEN: 18458. IANA assigns 18458 to Image Processing Techniques Ltd.
- Other useful OIDs: stored `OMNITEK-MIB` places `omnitek` at `1.3.6.1.4.1.18458`. `videoStandard` is `1.3.6.1.4.1.18458.1.1`. `systemUpTRAP` is `1.3.6.1.4.1.18458.0.1`. `systemDownTRAP` is `1.3.6.1.4.1.18458.0.2`.
- Notes: The stored card MIB and OID index are already on `main`. Pull request #14 also changes `O/Omnitek/OMNITEK-MIB.mib` and `OID/O/Omnitek/OIDS.csv`, so those files were left unchanged here. Ultra XR and Ultra 4K manuals say `OmniTekUltra.mib` downloads from the unit System page. The Ultra tree is described as `omnitek/ultra`, with branches named viewer, connections, timing, videoStatus, eyeJitter, presets, and pictureCage. The manuals name read community `public` and write community `private`. `www.omnitek.tv/download` did not respond from this environment. No public Ultra MIB file was retrieved. The stored card MIB does not name a serial or firmware object.
- Source: https://www.easymanua.ls/omnitek/ultra-xr/manual?p=181
- Source: https://www.easymanua.ls/omnitek/ultra-xr/manual?p=113

## Hamlet

- Notes: The Enterprise VX1 operator manual documents an SNMP tab that enables or disables alarms and sets trap destination addresses. The manual does not print a MIB file or numeric OIDs. No Hamlet organization name was found in the IANA enterprise file checked.
- Source: https://www.hamlet.co.uk/images/files/manuals/Hamlet%20Enterprise%20operator%20manual%200315.pdf

## Glensound AoIP

- PEN: 17571
- Notes: Dante AoIP products such as AoIP44 use the Audinate Ultimo chipset. RAVENNA/AES67 products use Merging ZMAN modules and a web page under `/advanced`, plus Aneman. DARK DAWN remote control uses JSON on TCP port 10002 and returns `SerialNum`, `FwVersion`, and `CurrMacAddr`. GlenController is the Windows control application. These sources do not document a Glensound SNMP agent for the AoIP products. The existing GS-PAS001 row remains the SNMP trap product.
- Source: https://www.glensound.co.uk/assets/library/6863e3c3e32d9-Glensound%20RAVENNA%20AES67%20quick-start%20guide%20v1.4.pdf
- Source: https://www.glensound.co.uk/assets/library/68516ea0978be-DarkDawn%20json%20protocol%20public%20v1.pdf
- Source: https://www.glensound.co.uk/product-details/glencontroller/

## Merging Technologies

- Notes: RAVENNA guides describe HTTP web pages, MT Discovery, DNS-SD, Aneman, and NMOS IS-04/IS-05. The guides checked do not document SNMP. No Merging Technologies PEN was found in the IANA file checked.
- Source: https://merging.com/uploads/assets/Merging_pdfs/Horus/Merging%20Ravenna%20Network%20Guide.pdf
- Source: https://merging.atlassian.net/wiki/spaces/PUBLICDOC/pages/1568047115/Merging+RAVENNA+Advanced+Pages+User+Guide+V2

## IRT transmitter-control MIB

- PEN in the published modules: 19831. IANA currently assigns 19831 to rbb Rundfunk Berlin Brandenburg. The MIB organization text names Institut fuer Rundfunktechnik GmbH.
- Other useful OIDs: DVB-T single-transmitter RF present `dvbSTRFPresent` `1.3.6.1.4.1.19831.1.1.1.1.1.4`. Fault `dvbSTFault` `1.3.6.1.4.1.19831.1.1.1.1.1.6`.
- Notes: The repository already stores the IRT-TC modules under `R/RS`, including single, active-reserve, dual-drive, and n+1 modules for DVB-T, DAB, and FM. EBU Tech 3323 also names passive-reserve modules `IRT-DVBT-PASSIVERESERVE-MIB`, `IRT-DAB-PASSIVERESERVE-MIB`, and `IRT-FM-PASSIVERESERVE-MIB`. Those three modules were not in this repository, LibreNMS, pysnmp/mibs, or DigitalTVRepo. The EBU zip URL returned HTTP 403, and Wayback returned HTTP 429. The passive-reserve files were not retrieved. Do not treat 19831 as a current IANA assignment to IRT.
- Source: https://tech.ebu.ch/files/live/sites/tech/files/shared/tech/tech3323.pdf
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## Technalogix

- PEN: 33702
- Model OID: `model` `1.3.6.1.4.1.33702.4.2.14`
- Serial OID: `serialNumber` `1.3.6.1.4.1.33702.4.2.13`
- Notes: Pull request #14 already adds `T/Technalogix/TECHNALOGIX.mib` and `OID/T/Technalogix/OIDS.csv`. Those files were not added on this branch.
- Source: https://github.com/Marll22/SNMP-MIB-Files/blob/cursor/add-qnap-public-mibs-25d4/OID/T/Technalogix/OIDS.csv

## Larcan

- PEN: 40864
- Notes: MXi manuals describe RS-232, Ethernet, and In-SiNC remote monitoring. The manuals checked do not document SNMP or a MIB. No public Larcan MIB was found.
- Source: https://manualzz.com/doc/63033748/larcan-mxi-1503--mxi-2004-solid-state-tv-transmitter-user...

## BW Broadcast TX V3

- PEN: 38508
- Notes: TX V3 manuals say the MIB downloads from the web remote navigation bar item `mib file`. Default SNMP port is 161. The printed community example is `public`. Trap port default is 162. Two trap destinations are available. A public copy of the TX V3 MIB was not retrieved. RBRX1 and RX1 remain documented on the existing BW Broadcast row.
- Source: https://www.bwbroadcast.com/_files/ugd/73b7fb_0bb39971b7404520b735a9bfd146acf8.pdf

## Omnia.9, Omnia VOLT, and MPX Node

- PEN: 2899
- Notes: Omnia.9 serves its MIB from `http://<omnia9-ip>:7380/SNMP` after the client address is on the HTTP whitelist. Release 3.32.30 changed the SNMP MIB. Omnia VOLT 2.0 adds an SNMP page with MIB downloads. MPX Node 1.6.1 serves separate encoder and decoder MIB files from System Setup. Public copies of those device-hosted files were not retrieved. SNMP is disabled by default on MPX Node.
- Source: https://docs.telosalliance.com/docs/finding-and-downloading-the-omnia9-snmp-mib-file
- Source: https://docs.telosalliance.com/docs/using-snmp-in-omnia-mpx-node

## Deltacast, Bluefish444, Zaxcom, RCF, Adamson, and Ayrton

- Deltacast PEN 30341. Download center and dCARE pages document drivers and diagnostics. SNMP is not listed.
- Bluefish444 pages document the BlueVelvetC SDK. No Bluefish444 PEN and no SNMP MIB were found.
- Zaxcom Nomad manuals document ZaxNet. SNMP is not listed. No Zaxcom PEN was found.
- RCF pages document RDNet. SNMP is not listed.
- Adamson S-Series racks use Dante, Lake, and Lab.gruppen. CS-Series uses MILAN and Adamson AI software. SNMP is not listed.
- Ayrton Fixture Manager documents Art-Net, sACN, DMX, and WDMX. SNMP is not listed.
- Source: https://www.deltacast.tv/support/download-center/
- Source: https://www.bluefish444.com/
- Source: https://zaxcom.com/support/downloads/
- Source: https://www.rcf.it/en/software
- Source: https://legacy.adamson.ai/support/downloads-directory/s-series/s10/179-s-series-user-manual/file
- Source: https://www.ayrton.eu/support/

## Philips Digital Video Systems

- PEN: 3343
- Notes: IANA assigns 3343 to Philips Digital Video Systems. No public MIB for that enterprise was found. Philips PPDS signage remains on the existing Philips PPDS row under PEN 1776.
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers
