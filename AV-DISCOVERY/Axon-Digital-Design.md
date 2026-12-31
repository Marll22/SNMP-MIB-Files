# Axon Digital Design

SNMP identification notes for ServiceNow Discovery. Every fact below is taken from the cited source.

## Synapse ERS controllers

- PEN: 7829, Axon Digital Design B.V.
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: the DataMiner ERS11 connector general page lists Software Revision and Hardware Revision. Numeric OIDs were not printed.
- MAC OID: not published in the sources checked
- Other useful OIDs: the ERSX connector monitors the ERS main controller and attached cards over SNMP port 161. Card pages include card name, slot, temperature, and PSU status. Numeric OIDs were not printed.
- SNMP versions: not named in the connector overview
- Notes: DataMiner connector defaults are get community `public` and set community `public`. Those are connector defaults, not confirmed factory defaults. No public Axon MIB file was found. EVS Cerebrum lists Axon/EVS Synapse among modular products it can control.
- Source: https://docs.dataminer.services/connector/doc/Axon_ACP_ERS11_-_ERS11.html
- Source: https://docs.dataminer.services/connector/doc/Axon_ERSX.html
- Source: https://oidref.com/1.3.6.1.4.1.7829
- Source: https://evs.com/sites/default/files/2026-08/Cerebrum%20-%20product%20Sheet%20%2B%20protocol%20list%20V2.9.pdf

## ServiceNow use

Classify Axon frames from PEN 7829 together with sysDescr after a walk confirms the enterprise tree. Do not invent card OIDs that the connector overview did not print.
