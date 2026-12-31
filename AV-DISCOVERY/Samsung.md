# Samsung

SNMP identification notes for ServiceNow Discovery. Values below are taken from the cited sources.

## Commercial displays

- PEN: 236
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: the QM50B manual documents SNMP Settings, including ID and password, under security remote management. No display-specific OID table was found.
- SNMP versions: not published in the sources checked
- Notes: The repository already contains Samsung printer MIBs under `S/Samsung Corporation - Samsung DPD Solution SW Team`. Those modules are printer MIBs, not MagicINFO display MIBs. Do not classify a commercial display from the printer tree without a walk.
- Source: https://www.manualslib.com/manual/3470230/Samsung-Qm50b.html

## ServiceNow use

Treat Samsung commercial displays as SNMP-capable only after a walk succeeds. Use sysDescr until a display sysObjectID is sourced.

## SP-M255 projector manual recheck

- PEN: 236
- Notes: The SP-M255 owner manual describes web management and Samsung Projector Manager. The fetched manual text does not mention SNMP.
- Source: https://www.purelandsupply.com/Images/OwnersManuals/Samsung/SAMSUNG%20SP-M255.pdf
