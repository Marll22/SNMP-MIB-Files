# Sennheiser

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## Network audio devices managed by Control Cockpit

- PEN: not recorded
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: Public Sennheiser docs describe SSC REST/UDP control, not an SNMP MIB. No Sennheiser PEN was found in the repository IANA CSV under that name.
- SNMP versions: not published in the sources checked
- Notes: Absence of a PEN and MIB is a search result, not a proof that no device ever answers SNMP.
- Source: https://docs.cloud.sennheiser.com/en-us/api-docs/sound-control-protocol.html

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.

## TeamConnect Ceiling 2

- Notes: Specification v4.4 lists HTTPS 443, SCP/SSH 22, SSC UDP/TCP 45, and mDNS 5353. The fetched specification text does not mention SNMP or UDP 161.
- Source: https://assets.sennheiser.com/download/assets/TeamConnect_Ceiling_2_Specification_v.4.4_EN.pdf/8ab39df4e7cd11f0ae307aeaa9c3764a?attachment=true
