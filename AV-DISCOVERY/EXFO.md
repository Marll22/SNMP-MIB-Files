# EXFO

SNMP identification notes for ServiceNow Discovery. Values below are taken from the cited sources.

## BV-2000V, BV-2100V, and Brix verifiers

- PEN: 6718. The repository IANA CSV names PEN 6718 `Exfo Fiber Optic Test Equipment`. IANA 5051 is Brix Networks.
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: none recorded. IBM Netcool documentation names `BRIX-VERIFIER-MIB` and `BRIXWORX-SERVER-MIB`. A GitHub code search for those module names returned no public file.
- SNMP versions: the Brix 1000 Verifier spec sheet lists SNMP Agent v1 and v2c.
- Notes: The BV-2000V spec sheet lists SNMP or XML export of real-time measurements and SNMP trapping through EXFO Vision. The BV-2100V spec sheet lists SNMP multi-destination trapping. The Brix 1000 sheet lists SNMP MIB II, Ethernet MIB, and EtherStats. The checked sheets do not print community strings or numeric OIDs.
- Sources: https://www.exfo.com/contentassets/2721369389514cf898587ec02df5cce3/exfo_spec-sheet_bv-2000v-v3_en.pdf ; https://www.exfo.com/contentassets/8f13083fc71845df838dffb6f6af2c67/exfo_spec-sheet_bv-2100v-v2_en.pdf ; https://www.exfo.com/contentassets/0285f28e0c534a1a88ed257f68acf6c7/exfo_spec-sheet_brix-1000-series-verifier_en.pdf ; https://www.ibm.com/docs/en/netcoolomnibus/noversion?topic=sources-exfo-event

## ServiceNow use

Confirm SNMP on the probe before adding a classifier. Do not invent EXFO or Brix OIDs. Do not treat standard MIB-II support on the Brix 1000 as a private EXFO sysObjectID.
