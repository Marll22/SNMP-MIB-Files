# Matrox

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## Maevex encoders and decoders

- PEN: 900
- sysObjectID: not published in the sources checked
- Notes: The Maevex user guide firewall table lists UDP 161 for SNMP and names the public community string. A 2017 release note says firmware 2.01.03 moved basic standard SNMP monitoring from the private community to the public community. PowerStream Plus pages list SNMPv2, and the 7100 page also lists SNMPv3. No public Maevex MIB or private OID table was found.
- Source: http://matrox.com/wp-content/uploads/2026/03/Maevex-Series-User-Guide.pdf
- Source: https://ftpmirror1.infania.net/sites/matrox/archive/Maevex/2017/Dec-2017/Matrox%20Maevex%20Series%20-%20Release%20Notes_20103.pdf
- Source: https://video.matrox.com/en/product/software/powerstream-plus-maevex-7100/

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.
