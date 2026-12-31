# Elber

SNMP identification notes for ServiceNow Discovery. Every OID below is taken from the Elber MIB tracked on pull request #14 or from the cited source.

## REBLE610 microwave link

- PEN: 23548, Elber S.r.L.
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published as a dedicated model object. The MIB root is `reble610` at `1.3.6.1.4.1.23548.610`.
- Serial OID: `reble610SerialNumber` `1.3.6.1.4.1.23548.610.1.2.3`
- Firmware OID: not published in the sources checked
- MAC OID: the user manual says the controller network menu shows a read-only MAC address. A numeric MAC OID was not printed in the sources checked.
- Other useful OIDs: modem status, interface status, and temperature objects are in `ELBER-REBLE610-MIB`.
- SNMP versions: the REBLE610 manual documents SNMP management and configurable trap destinations. It does not name v1/v2c/v3 separately in the pages checked.
- Notes: The public monitoring repository `tyupiavto/DigitalTVRepo-RegionMonitoringWeb-` contains `ELBER-REBLE610-MIB.mib`. The module passed `smilint -l 3`, compiled with pysmi, and `snmptranslate` resolved `reble610SerialNumber`. Pull request #14 already adds `E/Elber/ELBER-REBLE610-MIB.mib`, so this branch does not keep that file. The user manual says SNMP community strings are set on the controller password page.
- Source: https://github.com/tyupiavto/DigitalTVRepo-RegionMonitoringWeb-/blob/master/ELBER-REBLE610-MIB.mib
- Source: https://www.manualslib.com/manual/1925868/Elber-Reble610.html
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## ServiceNow use

Classify REBLE610 links from PEN 23548 and read `reble610SerialNumber` after a walk confirms the scalar exists.
