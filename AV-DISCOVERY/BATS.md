# Broadband Antenna Tracking Systems

SNMP identification notes for ServiceNow Discovery. The MIB file was already stored under `B/BATS` before this search.

## AATS antenna tracking controllers

- PEN: 37069, Broadband Antenna Tracking Systems
- sysObjectID: LibreNMS detection matches `1.3.6.1.4.1.37069`
- sysDescr pattern: LibreNMS discovery uses `/ radio;(?<hardware>.*) v(?<version>[0-9.]*);.*;SN: (?<serial>[0-9]+);/`
- Model OID: hardware is taken from the sysDescr capture above. `AATS-MIB` does not define a separate model object.
- Serial OID: serial is taken from the sysDescr capture above. `AATS-MIB` does not define a serial object.
- Firmware OID: version is taken from the sysDescr capture above.
- Other useful OIDs: `status` `1.3.6.1.4.1.37069.1.1.1`, CPU temperature `cpuTemp` `.1.1.4`, radio link status `linkStatusInt` `.1.2.3.2`, RSSI `rssiFloat` `.1.2.4.3`, SNR `snrFloat` `.1.2.5.3`, azimuth `azimuth360ScaleFloat` `.1.3.1.3.5`, antenna heading `antennaHeading360ScaleFloat` `.1.3.1.5.5`. Integer heading and radio values are scaled by 100.
- SNMP versions: not restated in this pass
- Notes: Repository already stores `B/BATS/AATS-MIB.mib` and `OID/B/BATS/OIDS.csv`. This note records the LibreNMS discovery values. No MIB file was added.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/bats.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/bats.yaml
- Source: B/BATS/AATS-MIB.mib

## ServiceNow use

Classify on sysObjectID prefix `1.3.6.1.4.1.37069`. Read model, firmware, and serial from sysDescr with the LibreNMS pattern. Use the radio and positioner objects for link and pointing telemetry.
