# Axis Communications

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## AXIS OS cameras and encoders

- PEN: 368
- sysObjectID: AXIS-VIDEO-MIB says all video products return the `videoBased` OID `1.3.6.1.4.1.368.1.1`
- sysDescr pattern: not published in the sources checked
- Model OID: `1.3.6.1.4.1.368.4.1.100.8.0` (`deviceModel`)
- Serial OID: `1.3.6.1.4.1.368.4.1.100.6.0` (`deviceSerialNumber`)
- Firmware OID: `1.3.6.1.4.1.368.4.1.100.5.0` (`deviceSoftware`)
- MAC OID: not published in the sources checked. Use IF-MIB `ifPhysAddress` when the device populates it.
- Other useful OIDs: temperature value `1.3.6.1.4.1.368.4.1.3.1.4`; fan status `.4.1.2.1.3`; storage disruption `.4.1.8.1.3`. The repository `AXIS-VIDEO-MIB` is dated 2016-09-23 and does not contain the later `basicDeviceInfo` objects. Those identity OIDs are indexed from the AXIS OS knowledge base.
- SNMP versions: SNMPv1, SNMPv2c, and SNMPv3. SNMPv3 requires HTTPS.
- Notes: SNMP must be enabled. AXIS OS 7.10 and later use Settings, System, SNMP. The repository already contains `A/Axis/AXIS-ROOT-MIB.mib` and `A/Axis/AXIS-VIDEO-MIB.mib`.
- Source: https://help.axis.com/download/release_notes_os_knowledge_base_t10202039_2610.pdf
- Source: A/Axis/AXIS-VIDEO-MIB.mib

## ServiceNow use

Classify with sysObjectID `1.3.6.1.4.1.368.1.1` after a walk confirms it. Query the model, serial, and firmware OIDs above on firmware that implements `basicDeviceInfo`.
