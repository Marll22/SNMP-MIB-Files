# Digital Projection

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## HIGHlite, INSIGHT, Mercury, M-Vision, and Titan projectors

- PEN: not confirmed in this pass
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: the protocol guide says the last three bytes of the MAC address are shown as the Unit ID on the virtual OSD. That is a web display, not an SNMP OID.
- Other useful OIDs: none published in the sources checked
- SNMP versions: not documented in the sources checked
- Notes: The Digital Projection protocol guide documents ASCII control on TCP port 7000 and default IP 192.168.0.100. Commands start with `*` and end with CR. No SNMP MIB or OID list was found. Discovery for these projectors cannot use a private SNMP pattern from the sources checked.
- Source: https://digitalprojection.co.uk/dpdownloads/Protocol/Simplified-Protocol-Guide-Rev-H.pdf
- Source: https://manualzilla.com/doc/5748655/control-protocol---digital-projection

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. These projectors are documented for TCP control, so an SNMP classifier should be added only after a walk shows that the unit answers SNMP.
