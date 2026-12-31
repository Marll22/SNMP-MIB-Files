# Rose Electronics

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## Orion X, FX, XC, and XTender KVM matrices

- PEN: 20587
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: Orion FX, X, and XC manuals list traps named Status, Temperature, Insert Board, Remove Board, Invalid Board, Insert Extender, Remove Extender, Switch Command, Fan Tray, and Power Supply. Numeric trap OIDs were not published.
- SNMP versions: the manuals say the SNMP function complies with RFC 1157. The Orion XTender manual describes SNMPv3 integration with a provided MIB file.
- Notes: SNMP uses UDP 161 and 162. The SNMP agent is disabled until enabled in the OSD or Java Tool, and the matrix must be restarted. Orion XTender SNMP option card defaults are IP `192.168.100.99`, username `admin`, password `admin`. The XTender manual says to contact Rose Electronics if the MIB file is not available. No public Rose MIB file was found.
- Source: http://www.rose.com/doc/manual-orion-fx-2025-05-30.pdf
- Source: http://www.rose.com/doc/manual-orion-x-series-2016-04-04.pdf
- Source: http://rose.com/doc/manual-orion-xtender-2025-08-21.pdf

## ServiceNow use

Enable the SNMP agent and restart the matrix before Discovery. Classify with sysDescr until a walk records a sysObjectID. Do not add a Discovery SNMP System OID row until a sourced sysObjectID is recorded.
