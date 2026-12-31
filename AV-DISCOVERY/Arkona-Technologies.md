# Arkona Technologies

SNMP identification notes for ServiceNow Discovery. Every OID below is taken from the committed MIB or the cited source.

## BLADE//runner

- PEN: 59488, arkona technologies GmbH
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not defined in `ARKONA-NODE-MIB`
- Serial OID: not defined in `ARKONA-NODE-MIB`
- Firmware OID: not defined in `ARKONA-NODE-MIB`
- MAC OID: not defined in `ARKONA-NODE-MIB`
- Other useful OIDs: overall temperature alert `bladeRunnerTempAlert` `1.3.6.1.4.1.59488.2.2.1.1.1`; temperature current column `1.3.6.1.4.1.59488.2.2.1.1.2.1.3`; fan speed column `1.3.6.1.4.1.59488.2.2.1.2.1.4`; PSU status column `1.3.6.1.4.1.59488.2.2.1.3.1.2`; user short description `1.3.6.1.4.1.59488.2.2.2.1`. Temperatures use 0.1 degC units. PSU voltages and currents use 0.1 unit precision.
- SNMP versions: not stated on the download page checked
- Notes: The vendor applications page publishes `Bladerunner.mib` as the SNMP MIB file for sysadmins. The Dropbox folder linked from that page contains `BladeRunner.mib`, module `ARKONA-NODE-MIB`, last updated 2022-10-13. The committed copy is `A/Arkona Technologies/ARKONA-NODE-MIB.mib`. It passed `smilint -l 3`, compiled with pysmi, and `snmptranslate` resolved `bladeRunnerTempAlert`, `bladeRunnerFanSpeed`, and `bladeRunnerPSUStatus`.
- Source: https://arkonatech.com/applications/
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## ServiceNow use

Classify from PEN 59488 after a walk confirms `bladeRunnerTempAlert` or the fan and PSU tables. Do not invent a sysObjectID until a device walk records `sysObjectID.0`.
