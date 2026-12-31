# Videotek

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## VSG-4TSG

- PEN: 10039
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: none recorded
- SNMP versions: SNMPv2
- Notes: The DataMiner connector polls UDP 161. It lists default community strings `Vsg4TsgAdmin`, `Vsg4TsgSystem`, and `Vsg4TsgUser`, and also says the connector defaults for read and write community are `public`. No public Videotek MIB file was found.
- Source: https://docs.dataminer.services/connector/doc/Imagine_Communications_Videotek_VSG-4TSG.html

## ServiceNow use

Do not add a sysObjectID classifier until a source publishes one. Record the connector community names as source-specific defaults, and confirm them on the device before Discovery uses them.
