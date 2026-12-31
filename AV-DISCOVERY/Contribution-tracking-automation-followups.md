# Contribution, tracking, and automation follow-ups

SNMP identification notes for ServiceNow Discovery. Numeric OIDs are recorded only when a checked source published them. Pull request #14 head `2310d395` was current at the start of this pass. That commit reindexed non-AV OID files and also changes `OID/README.md`, so this branch did not modify those files. CableLabs `OC-STB-HOST-MIB` objects, including `ocStbHostSerialNumber` `1.3.6.1.4.1.4491.2.3.1.1.1.1.1`, are already indexed in `OID/I/IETF/OIDS.csv` and were not added again.

## TVU Router, TVU One, and TVU Nano

- PEN: no IANA registration under the TVU Networks name was found.
- Notes: The TVU Router data sheet lists SNMP among application protocols for the rack-mounted TVU Router, TVU One, and TVU Nano. The sheet does not print a MIB filename, community, sysObjectID, or numeric OID. The TVU One software guide checked earlier documents web monitoring and does not mention SNMP. No public TVU MIB was found.
- Source: https://www.tvunetworks.com/public/assets/pdfs/TVU-Router-Data-Sheet-210211-V2.pdf
- Source: https://www.tvunetworks.com/manuals/TVU_One_SW_User_Guide_RevA_EN.pdf

## Dejero TITAN Scout and TITAN software

- PEN: 45396. IANA lists Dejero Labs. Inc.
- Notes: The TITAN Scout product brief lists RESTful API and SNMP v3 support. The brief does not print a MIB filename or numeric OID. The TITAN Series and GateWay Software Guide 3.20 fetched text does not mention SNMP. No public Dejero MIB was found.
- SNMP versions: SNMP v3 on the TITAN Scout brief.
- Source: https://www.dejero.com/wp-content/uploads/2026/10/TITAN-Scout.pdf
- Source: https://www.dejero.com/faq/titan-software-guide/

## LiveU LU600

- PEN: no IANA registration under the LiveU name was found.
- Notes: The LU600 user guide describes the touch screen, LiveU Central, and the LU2000 server. The fetched guide text does not mention SNMP. The earlier LU800 row remains.
- Source: https://www.bhphotovideo.com/lit_files/1115190.pdf

## Streambox Windows rackmount

- PEN: no IANA registration under the Streambox name was found.
- Notes: A Streambox knowledge-base page titled Disable SNMP (Windows Rackmount) says the Windows SNMP Service and SNMP Trap Service can be stopped and disabled. That page describes the Windows services. It does not name a Streambox MIB or a numeric OID. The Chroma quick-start guide checked earlier does not mention SNMP.
- Source: https://streambox.com/index.php?p=knowledgebase%2Fdisable-snmp

## Ncam Reality

- PEN: no IANA registration under the Ncam name was found.
- Notes: The Mk2 datasheet says the server runs Ubuntu Linux and is controlled through a web GUI. Tracking data is sent over Ethernet or serial, and the live-events sheet names Free-D and the Ncam SDK. The fetched datasheet text does not mention SNMP.
- Source: https://www.prg.com/en/-/media/US/Files/Products/Ncam/Datasheets/Ncam-MK2-Datasheet.ashx
- Source: https://www.prg.com/en/-/media/US/Files/Products/Ncam/Datasheets/Ncam-Live-Events-Datasheet.ashx

## Sundance Digital Titan

- PEN: 22965. IANA lists Sundance Digital, Inc.
- Notes: The Titan 4.0 user's guide lists SNMP agents for List Processor, Data Mover, SAM, Intelli-Sat, and SIDON. The guide says those agents respond with information specified by the MIB. The fetched guide text does not print a MIB filename or numeric OID. No public Sundance MIB was found.
- Source: https://resources.avid.com/SupportFiles/attach/Avid%20Titan%204.0%20System%20User's%20Guide.pdf

## Crispin automation

- PEN: no Crispin Corporation registration was found. IANA 61317 lists a contact named Crispin Guo for BST POWER and is not used here.
- Notes: A 2018 West Virginia PBS proposal says Crispin SystemManager can send email based on the severity of SNMP traps, and that the playout system can report issues by email, SNMP, or both. The proposal does not print a MIB filename or numeric OID. No public Crispin MIB was found.
- Source: https://www.state.wv.us/admin/purchase/Bids/FY2018/B_0439_EBA1800000009_03.pdf

## MediaBroadcast, Primagraphics, and OpenTV

- MediaBroadcast PEN: 9269. IANA lists MediaBroadcast GmbH. No public MediaBroadcast MIB or product OID was found.
- Primagraphics PEN: 24199. IANA lists Primagraphics Ltd. Trade notes describe VME and PMC video and radar boards. The fetched notes do not mention SNMP. No public Primagraphics MIB was found.
- OpenTV PEN: 3340. IANA lists OpenTV Inc. OpenTV is set-top middleware. No OpenTV MIB was found. CableLabs `OC-STB-HOST-MIB` is a separate OpenCable module already indexed in this repository. Do not classify an OpenTV host from that CableLabs serial OID unless a walk returns the CableLabs tree.
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers
- Source: https://www.embedded.com/primagraphics-migrates-to-pmc/
- Source: http://mibs.cablelabs.com/MIBs/OpenCable/

## Classification

Do not classify TVU Router, TVU One, TVU Nano, Dejero TITAN Scout, LiveU, Streambox, Ncam, Sundance Titan, Crispin, MediaBroadcast, Primagraphics, or OpenTV from a sysObjectID in this catalog. Those sources did not publish one. For a Streambox Windows rackmount, a walk of the Windows SNMP service is not a Streambox enterprise identification. For OpenTV, use the CableLabs host serial OID only after a walk shows `1.3.6.1.4.1.4491.2.3.1`.
