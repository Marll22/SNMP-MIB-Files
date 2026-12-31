# Evertz

SNMP identification notes for ServiceNow Discovery. Values below are taken from the cited sources.

## 7800FC frame controller

- PEN: 6827
- sysObjectID: a Checkmk plugin detects the 7800 series frame controller when sysObjectID starts with `1.3.6.1.4.1.6827.10.216` or `1.3.6.1.4.1.6827.10.232`, or when `1.3.6.1.4.1.6827.10.17.2.1.0` is present
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: the same plugin polls frame status and PSU status under `1.3.6.1.4.1.6827.10`. The exact column mapping is in the plugin source.
- SNMP versions: the 7800FC manual documents SNMP v1 and SNMP v3 setup
- Notes: The 7800FC manual says the factory default read community is `public` and the factory default read/write community is `private`. Traps can be sent to up to ten destinations. Evertz manuals say to contact Evertz for the MIB. The repository already contains `EVERTZ-ROOT.mib`, `MSC5601-MIB.mib`, and related modules. Those objects are now indexed in `OID/E/Evertz/OIDS.csv`.
- Sources: https://evertz.com/resources/manuals/?id=109 ; Checkmk plugin `evertz_fc` published at https://gitea.mbirth.uk/welttv/check_mk-plugins

## ServiceNow use

Classify 7800 frame controllers with the sourced sysObjectID prefixes. Use the existing Evertz MIB objects for MSC5601. Do not invent card OIDs that are not in those MIBs or the plugin.
