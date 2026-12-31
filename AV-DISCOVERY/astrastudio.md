# astrastudio OnAirScreen

SNMP identification notes for ServiceNow Discovery. Values below are taken from the cited source.

## OnAirScreen

- PEN: 66873
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: `1.3.6.1.4.1.66873` product tree includes identity objects; see `OID/A/astrastudio/OIDS.csv`
- MAC OID: not published in the sources checked
- Other useful OIDs: the wiki documents NOW title at `1.3.6.1.4.1.66873.1.4.1.0`
- SNMP versions: SNMPv2c and SNMPv3
- Notes: The public MIB compiled with pysmi. The wiki says the default agent port is 1161, not 161. Empty write community means v2c is read-only. The wiki example uses community `public`.
- Source: https://www.astrastudio.de/wiki/onairscreen:mib-en and https://www.astrastudio.de/wiki/_media/onairscreen:astrastudio-onairscreen-mib.txt

## ServiceNow use

Probe UDP 1161 as well as 161 if OnAirScreen is in scope. Use the MIB objects for identity after the agent answers.
