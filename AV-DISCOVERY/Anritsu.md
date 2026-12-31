# Anritsu

SNMP identification notes for ServiceNow Discovery. Values below are taken from the cited sources.

## Broadcast and RF test instruments

- PEN: 1151. IANA lists Anritsu Corporation.
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: none recorded
- SNMP versions: not published in the sources checked
- Notes: The MS2720T SCPI programming manual describes remote control over Ethernet or USB and does not mention SNMP. The MT1000A remote scripting manual describes SCPI commands and does not mention SNMP. The MS27100A product page describes an integrated web server and does not mention SNMP in the fetched text. No public Anritsu MIB file was found in this pass. Do not invent objects under `1.3.6.1.4.1.1151`.
- Sources: https://dl.cdn-anritsu.com/en-us/test-measurement/files/Manuals/Programming-Manual/10580-00341K.pdf ; https://dl.cdn-anritsu.com/en-au/test-measurement/files/Manuals/Operation-Manual/MT1000A/MT1000A_MT1100A_MT1040A_Remote_Scripting_Operation_Manual_English_17_0.pdf ; https://www.anritsu.com/en-us/test-measurement/products/ms27100a

## ServiceNow use

Do not add an Anritsu SNMP classifier from these notes. The checked instrument manuals describe SCPI or a web server.
