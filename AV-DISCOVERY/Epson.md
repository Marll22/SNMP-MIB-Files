# Epson

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## Network projectors matching sysObjectID prefix 1.3.6.1.4.1.1248.4

- PEN: 1248
- sysObjectID: prefix 1.3.6.1.4.1.1248.4
- sysDescr pattern: LibreNMS test data for EB-4770W records sysDescr `EPSON Network Projector` and sysObjectID `1.3.6.1.4.1.1248.4.1`
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: AMX library names 1.3.6.1.4.1.1248.4.1.1.1.8.0 as epIMFirmwareVersion
- MAC OID: not published in the sources checked
- Other useful OIDs: Lamp hours 1.3.6.1.4.1.1248.4.1.1.1.1.0; power status .1.1.9.0; power control .1.2.1.0; input source .1.2.2.0; projector name .1.2.7.0.
- SNMP versions: not published in the sources checked
- Notes: Epson FAQ says the projector MIB is available from Epson technical support, not as a public download. AMX library documents default SNMP port 161 and community public as module defaults, not as an Epson factory setting. LibreNMS discovery matches sysObjectID prefix `.1.3.6.1.4.1.1248.4`.
- Source: https://github.com/AMXAUNZ/amx-snmp-library/blob/master/RmsEpsonProjectorMonitor.axs
- Source: https://github.com/librenms/librenms/commit/84c6d215cf8f94d5a5205d308ae8c12647f7add2

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.
