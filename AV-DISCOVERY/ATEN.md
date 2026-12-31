# ATEN

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## KN KVM over IP switches

- PEN: 21317
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published as a dedicated model object in the guide section checked
- Serial OID: manufacturer number 1.3.6.1.4.1.21317.1.3.1.13.1.8.1
- Firmware OID: 1.3.6.1.4.1.21317.1.3.1.13.1.8.2 version
- MAC OID: not published in the sources checked
- Other useful OIDs: device name 1.3.6.1.4.1.21317.1.3.1.13.2.1; temperature status .1.9.4; fan status .1.9.3; PSU status .1.9.1 and .1.9.2. The guide example uses SNMPv2c and community public. That example is not recorded as a factory default.
- SNMP versions: the guide example uses SNMPv2c.
- Notes: ATEN publishes KN-MIB-File-v4.8.473.zip on the KN product pages. The zip contains ATEN-SMI, ATEN-PRODUCTS-MIB, KNGeneric-MIB, and KN-TRAP-MIB. Those files failed smilint in this pass, so they were not added. The numeric OIDs above are from the public ATEN KN MIB reference guide and are indexed as web-documented rows. The repository already contains older ATEN PDU and KVM MIB files. The older KNGENERIC-MIB imports KNGeneric, but the repository ATEN-PRODUCTS-MIB does not define that node.
- Source: https://ruassets.aten.com/product/manual/ATEN-KN-Gereric-Trap-MIB-reference-guide-w.pdf
- Source: https://assets.aten.com/product/driver/dw/KN-MIB-File-v4.8.473.zip
- Source: https://www.aten.com/global/en/products/kvm/kvm-over-ip-switches/kn4024vb/

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.
