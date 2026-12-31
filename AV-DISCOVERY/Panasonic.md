# Panasonic

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## Professional LCD/LED displays using FP-DISP MIBs

- PEN: 258
- sysObjectID: not published in the sources checked
- sysDescr pattern: 1.3.6.1.4.1.258.1000.4.2.1.1.1
- Model OID: 1.3.6.1.4.1.258.1000.4.2.1.1.3
- Serial OID: 1.3.6.1.4.1.258.1000.4.2.1.1.2 version table
- Firmware OID: 1.3.6.1.4.1.258.1000.4.2.2.2 (CAT2 macAddress)
- MAC OID: Power status 1.3.6.1.4.1.258.1000.4.2.1.3.2; temperature table under CAT1; CAT2 firmware  signage fwVersion. Product identity nodes are under 1.3.6.1.4.1.258.1000.4.1.
- Other useful OIDs: none recorded
- SNMP versions: Official display MIB zip dated 2026-01-09. Projector MIBs on PASS require a member login and were not retrieved. Multi Monitoring software traps use enterprise 1.3.6.1.4.1.258.1000.1.
- Notes: https://docs.connect.panasonic.com/prodisplays/support/rs232c_commandlist.html
- Source: None


## AW-UE160 PTZ camera

- PEN: 258
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: Panasonic PASS lists MIB files for AW-UE160 and for PTZ cameras except AW-UE160. Those downloads were not retrieved in this pass.
- SNMP versions: the AW-UE160 operating instructions document SNMPv3 authentication MD5 or SHA1 and encryption DES or AES.
- Notes: Factory SNMP setting is Off. Factory authentication is SHA1 and factory encryption is AES. The camera specification lists SNMP among supported protocols. i-PRO cameras use a separate PEN, 57501, and are documented in i-PRO.md.
- Source: https://pro-av.panasonic.net/manual/pdf/AW-UE160P.PJ.PC.E.EJ.ED_full%28DVQP2861ZA%29_E.pdf
- Source: https://eww.pass.panasonic.co.jp/pro-av/support/content/guide/EN/top.html
- Source: https://pro-av.panasonic.net/en/products/aw-ue160/spec.html

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.
