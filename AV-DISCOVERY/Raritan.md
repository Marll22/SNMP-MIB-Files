# Raritan

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## Dominion KX III and related KVM devices

- PEN: 13742
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: rcpObjectName is defined for notifications. A GET model OID was not confirmed in this pass.
- Serial OID: 1.3.6.1.4.1.13742.3.1.5.0 systemSerialNumber in the 3.10.0 MIB
- Firmware OID: 1.3.6.1.4.1.13742.3.1.6.0 systemFirmwareVersion in the 3.10.0 MIB
- MAC OID: not published in the sources checked
- Other useful OIDs: systemUsageMemory 1.3.6.1.4.1.13742.3.1.1; systemUsageCPU .3.1.2; power supply table .3.1.3; port data table .3.1.4.
- SNMP versions: KX III administrator guide documents SNMP v1/v2c and v3.
- Notes: The guide says the community string is configured on the appliance and does not state a factory default. The MIB can be viewed from Device Settings, Event Management. The public 3.10.0 MIB from cdn1.raritan.com replaced the older repository copy after smilint and pysmi succeeded. The older copy did not define systemSerialNumber or systemFirmwareVersion.
- Source: https://cdn1.raritan.com/download/kxiii/3.10.0/RemoteKVMDevice-MIB.txt
- Source: https://cdn1.raritan.com/download/kxiii/3.10.0/KXIII-AdminGuide-v3.10.0.pdf

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.
