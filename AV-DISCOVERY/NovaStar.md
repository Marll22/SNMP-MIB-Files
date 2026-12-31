# NovaStar

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## COEX LED controllers and H Series video wall splicers

- PEN used by the published NovaStar documents: 319. IANA assigns 319 to DOE Atmospheric Radiation Measurement Project. IANA assigns 52306 to novastar. The published NovaMIB.txt and the COEX and H Series SNMP documents all place objects under 1.3.6.1.4.1.319.10. Do not classify these controllers from PEN 52306 unless a walk shows that tree.
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: 1.3.6.1.4.1.319.10.10.1.2
- Serial OID: depends on the document. NovaMIB.txt V1.0.0 and the H Series SNMP Instructions V1.0 list serial at 1.3.6.1.4.1.319.10.10.1.4 and MAC at .1.5. COEX SNMP Protocol V1.5.0 lists controller name at .1.4, serial at .1.6, and MAC at .1.7. Confirm the mapping with a walk before writing a pattern.
- Firmware OID: 1.3.6.1.4.1.319.10.10.1.3
- MAC OID: see the serial OID note
- Other useful OIDs: OID version 1.3.6.1.4.1.319.10.1; trap server .10.200.1; COEX trap examples also cite .10.200.6, .10.130.1.1, and .10.120.1.4. Numeric OIDs are in OID/N/NovaStar/OIDS.csv.
- SNMP versions: not published as a version list in the sources checked. Traps are documented on UDP 162.
- Notes: The official NovaMIB.txt failed smilint because it uses curly quotes, hyphenated descriptors, OBJECT-GROUP in place of OBJECT-TYPE, and `:: ={` assignments. The MIB file was not added. COEX controllers document an LCD toggle for SNMP. H Series firmware V2.0.0.0 is documented as enabling SNMP automatically. COEX models named in the V1.5.0 guide are MX40 Pro, MX30, MX20, KU20, CX40 Pro, MX6000 Pro, and MX2000 Pro.
- Source: https://en-website001.oss-accelerate.aliyuncs.com/Specification/NovaMIB.txt
- Source: https://oss.novastar.tech/uploads/2025/09/SNMP-Protocol-Instructions-V1.5.0.pdf
- Source: https://en-website001.oss-us-east-1.aliyuncs.com/Specification/H%20Series%20Video%20Wall%20Splicer%20SNMP%20Instructions-V1.0.xlsx

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.
