# Blackmagic Design

SNMP identification notes for ServiceNow Discovery. Values below are taken from the cited sources.

## Videohub and openGear

- PEN: 66706
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: none found. The Videohub developer manual documents a text protocol on TCP port 9990. Product listings say openGear frames can enable SNMP with a license for frame temperature, fans, power supplies, and card status.
- SNMP versions: openGear SNMP license listings mention SNMP v1, v2c, and v3
- Notes: No Blackmagic MIB file was found. Videohub discovery should not depend on SNMP.
- Sources: https://documents.blackmagicdesign.com/DeveloperManuals/VideohubDeveloperInformation.pdf ; Blackmagic openGear SNMP license product listings

## ATEM production switchers

- PEN: 66706
- Notes: Blackmagic publishes the ATEM Switchers SDK for TCP/IP control. A DataMiner note says the checked ATEM 1 M/E Production Studio 4K datasheet does not support SNMP. No Blackmagic MIB or sysObjectID was found.
- Source: https://www.blackmagicdesign.com/developer/products/atem/sdk-and-software
- Source: https://community.dataminer.services/question/what-type-of-connector-needs-to-be-developed-for-the-blackmagic-atem-1-m-e-production-studio-4k/

## ServiceNow use

Do not add an SNMP classifier for Videohub from these sources. If an openGear frame answers SNMP, identify it from the walk rather than from an unpublished sysObjectID.

## Teranex

- PEN: 66706
- Notes: Teranex developer notes describe a text Ethernet protocol. The checked sources do not describe a Teranex SNMP agent. Do not apply the openGear SNMP license notes to a standalone Teranex processor.
- Source: https://www.easymanua.ls/blackmagicdesign/teranex-series/manual?p=343
