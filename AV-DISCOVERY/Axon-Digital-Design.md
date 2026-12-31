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
- SNMP versions: the RRS18 manual says the agent conforms to SNMPv1 and MIB-II. The DataMiner connector overview uses SNMP port 161 and does not name the SNMP version.
- Notes: DataMiner connector defaults are get community `public` and set community `public`. Those are connector defaults, not confirmed factory defaults. The RRS18 manual says Axon enterprise 7829 has `synapse` and `synapsetraps` nodes, and that MIB files ship on the Synapse CD-ROM. The same manual names trap destination objects `Trap-Dest_0` and `TD_0`. Numeric card OIDs were not printed. No public Axon MIB file was found. EVS Cerebrum lists Axon/EVS Synapse among modular products it can control.
- Source: https://docs.dataminer.services/connector/doc/Axon_ACP_ERS11_-_ERS11.html
- Source: https://docs.dataminer.services/connector/doc/Axon_ERSX.html
- Source: https://oidref.com/1.3.6.1.4.1.7829
- Source: https://evs.com/sites/default/files/2026-08/Cerebrum%20-%20product%20Sheet%20%2B%20protocol%20list%20V2.9.pdf
- Source: https://kipdf.com/rrs18-rack-controller-with-snmp-agent-for-the-sfr18_5aeba0c47f8b9a48268b4636.html

## ServiceNow use

Classify Axon frames from PEN 7829 together with sysDescr after a walk confirms the enterprise tree. Do not invent card OIDs that the connector overview did not print.

## RRS18 fixed community

- Notes: The RRS18 technical manual says there is one fixed community, `public`, for MIB-II and the Synapse MIBs. SDR08 is monitored through the rack controller. See `RX1290-Axon-SeaChange-Davicom-followups.md`.
- Source: https://kipdf.com/rrs18-rack-controller-with-snmp-agent-for-the-sfr18_5aeba0c47f8b9a48268b4636.html
