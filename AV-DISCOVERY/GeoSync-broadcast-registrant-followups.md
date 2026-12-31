# GeoSync Microwave and remaining broadcast registrants

SNMP identification notes for ServiceNow Discovery. Numeric product OIDs are recorded only when a checked source published them.

## GeoSync Microwave converters and uplink control

- PEN: 40604. IANA lists Geosync Microwave, Inc.
- Notes: DataMiner connector pages for the UTR-DTR series, UPC, TLE, and TRR-Ku2 use SNMP port 161. The connector defaults are get community `public` and set community `private`. The connector pages say the general page displays model, serial number, and firmware revision. The TLE and TRR-Ku2 pages say SNMP read and write communities, trap interval, and trap destination are configurable. Those pages do not print numeric OIDs, a sysObjectID, or a MIB filename. No public GeoSync MIB was found. Classify only after a walk returns a GeoSync model or serial object under PEN 40604.
- Source: https://docs.dataminer.services/connector/doc/GeoSync_Microwave_UTR-DTR_Series.html
- Source: https://catalog.dataminer.services/details/654afc84-df23-4077-a2ce-7d96f98abe7c
- Source: https://catalog.dataminer.services/details/bc7d0204-9fdd-4f9e-9155-6cde5c1d1cc7
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## dbc Digital Broadcast Consulting, Brain BroadCast, and TietoEnator Broadcasting

- PEN: 17193 dbc Digital Broadcast Consulting GmbH. 19708 Brain BroadCast sas. 24580 TietoEnator Broadcasting IT Oy.
- Notes: No public MIB or numeric product OID was found for these registrants.
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## e2E Satcom, ALFA SATCOM, Midwest Microwave Solutions, and Thom Rounds Broadcast

- PEN: 46212 e2E Satcom Limited. 49364 ALFA SATCOM SYSTEMS LLC. 45668 Midwest Microwave Solutions Inc. 54714 Thom Rounds Broadcast and Information Technologies.
- Notes: No public MIB or numeric product OID was found for these registrants. Do not classify from the enterprise number alone.
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## ServiceNow use

For GeoSync, use the DataMiner community defaults only as a starting credential note, then read model, serial, and firmware from the live walk. Do not invent GeoSync OIDs. For the other registrants in this note, wait for a published product OID before creating a classifier.
