# Haivision

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## Makito X / X4 / FX encoder and decoder

- PEN: 25433
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: `haiHdcSysType` `1.3.6.1.4.1.25433.2.1.1.1.1.1.0`. The Zabbix template labels this object Haivision system type.
- Serial OID: `haiHdcSysSerialNumber` `1.3.6.1.4.1.25433.2.1.1.1.1.2.0`
- Firmware OID: `haiHdcSysFirmwareRev` `1.3.6.1.4.1.25433.2.1.1.1.1.3.0`
- MAC OID: not published in the sources checked
- Other useful OIDs: status LED `1.3.6.1.4.1.25433.2.1.1.1.1.5.0`; system error `1.3.6.1.4.1.25433.2.1.1.1.1.6.0`; stream table discovery `1.3.6.1.4.1.25433.1.1.1.1.3.1.2`. Full index is `OID/H/HaiVision/OIDS.csv`.
- SNMP versions: the Makito X Encoder 2.3 guide says the unit uses Net-SNMP 5.5.2 and supports SNMP v1, v2c, and v3. The Makito X4 Encoder User's Guide v1.4.2 says the Makito X Series uses Net-SNMP 5.7.3 and supports SNMP v1, v2c, and v3.
- Notes: Haivision docs say proprietary MIBs `HAI-VISION-MIB`, `HAI-AVT-STREAM-MIB`, and `HAI-HDC-MIB` can be copied from the unit at `/usr/share/snmp/mibs/HAI-*.txt`. The X4 guide also names encoder capability MIB `HAI-MAKITO-X4-ENC-CAPS.txt` and decoder capability MIB `HAI-MAKITO-X4-DEC-CAPS.txt`. The X4 guide lists default communities `admin` for read and write from the local network and local host, and `public` for read-only from the local network. The 2.3 guide also names a zip `Makito X Encoder 2.3 MIBs.zip`. Direct requests for that zip and for the 2.3 PDF attachment returned HTTP 404 from this search host. The X4 PDF attachment was retrieved. The Haivision HTML documentation pages returned a login page from this search host. GitHub code search for `HAI-VISION-MIB` returned no file. Firmware downloads are on the Haivision support portal and require a customer login.
- Source: https://doc.haivision.com/MakitoXEnc/2.5.2/supported-mibs
- Source: https://doc.haivision.com/__attachments/34373715/Makito%20X4%20Encoder%20User%27s%20Guide-v1.4.2.pdf?inst-v=374153a9-7fc0-4069-aa39-73f93c331015
- Source: https://doc.haivision.com/__attachments/30674635/Makito%20X%20Encoder%20User's%20Guide-v2.3.pdf
- Source: https://github.com/zabbix/community-templates/blob/main/Unsorted/template_haivision_makito/5.2/README.md
- Source: `OID/H/HaiVision/OIDS.csv`

## Aviwest AIR

- Notes: Aviwest is now part of Haivision. An AIR Series specifications table lists management as SNMP, but the checked manual does not print a MIB, community, or numeric OID. Do not classify an AIR unit with the Makito identity OIDs above unless a walk shows PEN 25433.
- Source: https://www.easymanua.ls/aviwest/air-series/manual

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.
