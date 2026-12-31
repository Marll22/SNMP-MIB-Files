# Panasonic

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## Professional LCD/LED displays using FP-DISP MIBs

- PEN: 258, IANA name Matsushita Electric Industrial Co., Ltd.
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: 1.3.6.1.4.1.258.1000.4.2.1.1.1 (`fpDispCat1SysModelName`)
- Serial OID: 1.3.6.1.4.1.258.1000.4.2.1.1.3 (`fpDispCat1SysSerialNumber`)
- Firmware OID: 1.3.6.1.4.1.258.1000.4.2.2.6.4 (`fwVersion` in FP-DISP-CAT2-MIB). CAT1 firmware strings are in the version table at 1.3.6.1.4.1.258.1000.4.2.1.1.2.2.1.3.
- MAC OID: 1.3.6.1.4.1.258.1000.4.2.2.2.2 (`macAddress`)
- Other useful OIDs: power status 1.3.6.1.4.1.258.1000.4.2.1.3.2; CAT1 temperature table under 1.3.6.1.4.1.258.1000.4.2.1.5; product identity nodes under 1.3.6.1.4.1.258.1000.4.1, including SQ1 `.4`, BQ1 `.5`, and LED ADA `.11`.
- SNMP versions: the display MIB zip is dated 2026-01-09. Multi Monitoring software traps use enterprise 1.3.6.1.4.1.258.1000.1 with specific-trap 101 and 102.
- Notes: The public command-list page serves one `mibs.zip` for the listed SQ, SQE, EQ, CQE, BQ, and AD series. The zip contains `FP-DISP-CAT1-MIB`, `FP-DISP-CAT2-MIB`, and `FP-DISP-PRODUCTS-MIB`, matching the repository modules aside from line endings. Projector MIBs remain on PASS behind member login.
- Source: https://docs.connect.panasonic.com/prodisplays/support/rs232c_commandlist.html
- Source: https://pim-api.connect.panasonic.com/mediaStream/77684
- Source: https://eu.connect.panasonic.com/sites/default/files/media/document/2024-04/MultiMonitoring_ver.4.0_Ol_DPQP1589ZB_E_15.pdf

## AW-UE160 and other professional PTZ cameras

- PEN: 258
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: none recorded from a Panasonic private MIB. The operating instructions document SNMP system name, location, and contact fields.
- SNMP versions: AW-UE160 documents SNMPv3 authentication MD5 or SHA1 and encryption DES or AES.
- Notes: Factory SNMP setting is Off. Factory authentication is SHA1 and factory encryption is AES. PASS publishes `UE160_mibs.zip` and `mibs 1.zip` without a login. Both zips were downloaded again at 2026-12-31 06:18 UTC. `UE160_mibs.zip` is dated 2023-08-29 and `mibs 1.zip` is dated 2021-01-26. Both still contain standard IETF and Net-SNMP modules only. No Panasonic private MIB was in either zip. i-PRO cameras use PEN 57501 and are documented in i-PRO.md.
- Source: https://pro-av.panasonic.net/manual/pdf/AW-UE160P.PJ.PC.E.EJ.ED_full%28DVQP2861ZA%29_E.pdf
- Source: https://eww.pass.panasonic.co.jp/pro-av/support/content/guide/EN/top.html
- Source: https://eww.pass.panasonic.co.jp/pro-av/support/content/guide/DEF/UE160_mibs.zip
- Source: https://eww.pass.panasonic.co.jp/pro-av/support/content/guide/DEF/mibs%201.zip
- Source: https://pro-av.panasonic.net/en/products/aw-ue160/spec.html

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.


## AW-UE150 SNMPv3 factory defaults

- PEN: 258
- Notes: The AW-UE150 operating instructions say SNMP factory setting is Off. Factory authentication is MD5 and factory encryption is DES. The manual describes SNMPv3 user authentication and does not print a community string. PASS MIB zips downloaded again at 15:19 UTC still contain no Panasonic private camera MIB.
- Source: https://pro-av.panasonic.net/manual/pdf/AW-UE150P.PJ.E.EJ_full(DVQP1812TA)_E.pdf
