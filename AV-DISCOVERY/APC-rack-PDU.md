# APC rack PDUs

SNMP identification notes for ServiceNow Discovery. APC PowerNet MIBs are already in this repository. Values below are taken from the cited sources and from those MIB objects.

## Rack PDU identification

- PEN: 318, American Power Conversion Corp.
- sysObjectID: PowerNet-MIB names `masterSwitchrPDU` `1.3.6.1.4.1.318.1.3.4.5`, `masterSwitchrPDU2` `1.3.6.1.4.1.318.1.3.4.6`, and `masterSwitchrPDUB` `1.3.6.1.4.1.318.1.3.4.8`. BMC Discovery lists Rack PDU AP8858 and AP8953 as sysObjectID `1.3.6.1.4.1.318.1.3.4.6`, and AP7811B as `1.3.6.1.4.1.318.1.3.4.8`.
- sysDescr pattern: not published in the sources checked
- Model OID: original rPDU `rPDUIdentModelNumber` `1.3.6.1.4.1.318.1.1.12.1.5`. Rack PDU 2G `rPDU2IdentModelNumber` `1.3.6.1.4.1.318.1.1.26.2.1.8`.
- Serial OID: original rPDU `rPDUIdentSerialNumber` `1.3.6.1.4.1.318.1.1.12.1.6`. Rack PDU 2G `rPDU2IdentSerialNumber` `1.3.6.1.4.1.318.1.1.26.2.1.9`. Broadcom documents chassis serial `.1.3.6.1.4.1.318.1.1.4.1.5.0` for APC power strips, which is `sPDUIdentSerialNumber`.
- Firmware OID: `rPDU2IdentFirmwareRev` `1.3.6.1.4.1.318.1.1.26.2.1.6`
- MAC OID: not published in the sources checked
- Other useful OIDs: rPDU2 tree `1.3.6.1.4.1.318.1.1.26`; original rPDU tree `1.3.6.1.4.1.318.1.1.12`. Full index is `OID/A/APC/OIDS.csv`.
- SNMP versions: not restated here beyond the existing PowerNet modules
- Notes: NUT maps sysObjectID `.1.3.6.1.4.1.318.1.3.4.5` to its rPDU2 driver constant. The repository PowerNet-MIB names that node `masterSwitchrPDU` and names `.4.6` `masterSwitchrPDU2`. Use the MIB names and a walk, not the NUT constant names.
- Source: `A/APC/POWERNET-MIB.mib`
- Source: https://docs.helixops.ai/bin/IT-Operations-Management/Discovery/BMC-Discovery/Configipedia/What-you-can-discover/Supported-SNMP-devices/APC-72/
- Source: https://techdocs.broadcom.com/us/en/vmware-sde/telco-cloud/network-configuration-manager/10-1-13/patch-documents/device-services-support--dsr--support-matrix-version-34-0-0-hotfix-1/apc-devices/apc-power-strips/discovery-identify-methods-38.html
- Source: https://github.com/networkupstools/nut/blob/master/drivers/apc-pdu-mib.c

## ServiceNow use

Classify APC rack PDUs from the sourced sysObjectID values, then read model, serial, and firmware from the rPDU or rPDU2 identity objects that match that generation.
