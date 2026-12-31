# Audio, show-control, and display follow-ups

SNMP identification notes for ServiceNow Discovery. Values below are taken from the cited sources. Empty fields mean the checked source did not publish that value.

## Mackie, PreSonus, and RCF

- Notes: Mackie DL16S/DL32S manuals document Ethernet control and do not list SNMP. PreSonus StudioLive Series III uses a proprietary TCP protocol on port 53000. RCF RDNet is a proprietary USB/Ethernet protocol. No Mackie, PreSonus, or RCF PEN was found in the IANA file checked. No public SNMP MIB was found for those brands in this pass.
- Source: https://mackie.com/img/file_resources/DL16S_DL32S_OM.pdf
- Source: https://featherbear.cc/presonus-studiolive-api/
- Source: https://acueexpress.com/wp-content/uploads/2022/09/rdnet-Manual-1.pdf

## QLab, Sonance, and Pliant

- Notes: QLab 5 documents OSC on UDP/TCP port 53000 and does not list SNMP. Sonance DSP amplifiers use a line-based TCP API on port 7621, and older DSP models use TCP 52000. Pliant CrewCom uses CrewNet and CrewWare. PEN 53931 is QLABS, Ltd., which was not treated as Figure 53 QLab. PEN 58899 is Pliant.io, Inc., which was not treated as Pliant Technologies CrewCom.
- Source: https://qlab.app/docs/v5/scripting/osc-dictionary-v5/
- Source: https://images.salsify.com/images/vvbm6qkvqkj23mr6x4nq/Open%20API%20for%20Installers_Sonance_2026.24.1.pdf

## DHD, BW Broadcast, Rose Electronics, and Mayah

- PEN: 35416 DHD Deubner Hoffmann Digital GmbH. 38508 BW Broadcast Ltd. 20587 Rose Electronics. 6210 Mayah Communications GmbH.
- Notes: DHD SNMP requires license 52-8591. Firmware 9.2 and later embed SNMP on series 52 cores; UDP 161 and 162 are listed for XC3, XS3, XD3, and AES67 interfaces. DHD says MIB files are created at DHD on request. BW Broadcast RBRX1 supports SNMPv1 and serves `BWB-RBRX1-MIB.txt` from `http://IP_Address/api/BWB-RBRX1-MIB.txt`. RX1 serves `BWB-RX1-MIB.txt`. No public copy of those device-hosted files was retrieved. Rose Orion manuals list SNMP traps and say the MIB is obtained by contacting Rose. Mayah Centauri OIDs are indexed in `OID/M/Mayah/OIDS.csv` and summarized in `Mayah.md`. Rose notes are in `Rose-Electronics.md`.
- Source: https://support.dhd.audio/doku.php?id=installation%3Asnmp
- Source: https://www.bwbroadcast.com/_files/ugd/73b7fb_cc120ce211ff4abd865b14a16b86d00b.pdf
- Source: http://www.rose.com/doc/manual-orion-fx-2025-05-30.pdf

## Christie M Series and TruLife+

- PEN: 25766
- Notes: The M Series user guide says MIB files are hosted on the projector at `//<hostname>/mibs/` or `//<ip>/mibs/`. TruLife+ user guide 020-103315-16 says MIB files download from Menu, Communications, SNMP, Download File. Public copies of those projector-hosted MIBs were not retrieved. Velvet E500 identification is in `Christie.md`.
- Source: https://www.christiedigital.com/globalassets/resources/public/020-101948-02-christie-lit-man-usr-m-series-enhanced.pdf
- Source: https://www.bhphotovideo.com/lit_files/1265792.pdf
