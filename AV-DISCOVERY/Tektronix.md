# Tektronix

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## WFM and WVR waveform monitors

- PEN: 128
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: swVersion 1.3.6.1.4.1.128.5.2.10.1.3
- MAC OID: not published in the sources checked
- Other useful OIDs: wfm-mon module 1.3.6.1.4.1.128.5.2.10. ipAddress .1.1. instId .1.6. wfmMonMibVer .255. Alarm group is wfm-mon 20.
- SNMP versions: not named as v1/v2c/v3 in the user-manual excerpts checked. PRISM specifications say SNMP version 2.
- Notes: WFM8200/WFM8300 manuals say wfm_mon.mib and wfm8000.mib can be downloaded from the instrument web page. Public community is required to read, and private community is required to write. SNMP and traps must be enabled. Up to four trap addresses are supported. Direct downloads of wfm-mon.mib from download.tek.com returned HTTP 403 in this pass. GitHub search did not find the MIB file. Group and identity OIDs from the programmer manual are indexed as web-documented rows. The MIB file itself was not added.
- Source: https://download.tek.com/manual/077026103web.pdf
- Source: https://download.tek.com/manual/WFM8200-and-WFM8300-Waveform-Monitors-User-Manual.pdf

## PRISM waveform monitors

- PEN: 47445 is the Telestream enterprise already used by the committed ECO8000 MIB. A PRISM sysObjectID was not published in the sources checked.
- Notes: Telestream PRISM manuals say SNMP is used for alarms, the trap prefix is `prismTrap`, and `prism_mon.mib` downloads from the PRISM web page. The manuals also say trap destination and community are set through the REST API. A public copy of `prism_mon.mib` was not found. GitHub code search for `prism_mon.mib` returned no file.
- Source: https://www.telestream.net/pdfs/user-guides/PRISM-MPS-MPD-MPP-User-Manual-D00013488P.pdf
- Source: https://www.telestream.net/pdfs/user-guides/PRISM-MPI-MPX_User_Manual-D00010020E.pdf

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.

## MTM400 family

- sysObjectID: `1.3.6.1.4.1.128.5.2.16`
- Model OID: `adsysProductName` `1.3.6.1.4.1.128.5.1.16.1.1`, instance `.0`. MTM400A, IPM400A, and RFM300 return `MTM400`.
- SNMP versions: SNMP v1
- Notes: Programmer manuals say community `public` is used for read and write. MIB files download from the unit and were not retrieved as public files. See `MTM400-Route6000-VF0037-Sencore-followups.md`.
- Source: https://download.tek.com/manual/071249800web_1.pdf
- Source: https://download.tek.com/manual/077017800web.pdf
