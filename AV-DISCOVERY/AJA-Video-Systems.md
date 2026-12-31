# AJA Video Systems

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## FS1 / FS1-X / FS2 / FS4 / FS-HDR

- PEN: 30641
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: Product MIB roots: FS1 1.3.6.1.4.1.30641.10, FS2 .30, FS1-X .40, FS4 .60, FS-HDR .70. Alarm objects are defined in the product MIBs.
- SNMP versions: not published in the sources checked
- Notes: SNMP is documented on FS2 and FS4 product pages. Community and default enablement were not stated in the MIB package release notes.
- Source: https://www.aja.com/support/item/7966

## KUMO SDI routers

- PEN: 30641
- Notes: The official MIB package v1.0.0 contains only FS1, FS1-X, FS2, FS4, and FS-HDR MIBs. An older KUMO brochure lists HTTP and SNMP control. The KUMO Series Manual v4.9 describes HTTP, GVG Native Protocol, and RS-422, and the fetched text does not mention SNMP. No KUMO MIB or numeric KUMO OID was published. Do not reuse the FS product roots for a KUMO. Pull request #14 stores the FS MIBs under `A/AJA Video Systems/`.
- Source: https://www.aja.com/pdf/2021/AJA%20SNMP%20MIB%20Release%20Notes%20-%20v1.0.0.pdf
- Source: https://www.strohmedia.de/Artikel_Seiten/pdfs/standard/vz-305500.pdf
- Source: https://www.bhphotovideo.com/lit_files/1292797.pdf

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.

## Ki Pro Ultra

- PEN: 30641
- Notes: The Ki Pro Ultra installation guides checked in this pass do not mention SNMP. The official AJA MIB zip v1.0.0 contained only FS modules. Do not reuse the FS product roots for a Ki Pro.
- Source: https://manuals.plus/m/28331359ca677c7b5ed7f741ce7b6d41a9a20f90496c35d3ef8b8f95459fe61d.pdf
