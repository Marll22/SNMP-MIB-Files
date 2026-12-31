# Commend

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## SIP Series stations

- PEN: 37568, Commend International GmbH
- sysObjectID: not published in the sources checked
- sysDescr pattern: the SIP Series P manual gives the example `Commend SIP Series`
- Model OID: `commendStationCommonStationSubType` `1.3.6.1.4.1.37568.2.1.1.2`. The manual example is `SIP-ET908A`. The same manual also says sysName returns the station type.
- Serial OID: not published in the manual table checked
- Firmware OID: `commendStationCommonStationSoftwareVersion` `1.3.6.1.4.1.37568.2.1.1.3`
- MAC OID: the manual lists IF-MIB `ifPhysAddress` instance `.2` as `1.3.6.1.2.1.2.2.1.6.2`
- Other useful OIDs: station type `commendStationCommonStationType` `1.3.6.1.4.1.37568.2.1.1.1`; hardware version `.2.1.1.4`; call number `.2.1.1.10`; station name `.2.1.1.11`; location `.2.1.1.12`; call state `.2.1.1.80`.
- SNMP versions: the manual says SNMPv2c and tells the browser to select SNMP Version 2.
- Notes: SNMP must be activated and the management-station address entered in the web interface. The manual says the MIB file is `commend.txt`. The repository already stores `C/Commend/COMMEND-SIP-MIB.mib` from an earlier harvest on `main`. That stored module reports `smilint` errors, including duplicate OID registrations, and was not replaced in this pass.
- Source: https://www.easymanua.ls/commend/sip-series-p/manual?p=58
- Source: https://www.easymanua.ls/commend/sip-series-p/manual?p=59
- Source: https://mibs.observium.org/mib/COMMEND-SIP-MIB/

## ServiceNow use

The manual example sysDescr is `Commend SIP Series`. Confirm station subtype, software version, and the IF-MIB MAC instance on a walk before adding them to a pattern.
