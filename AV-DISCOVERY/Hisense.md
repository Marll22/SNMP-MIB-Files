# Hisense

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## Commercial large-screen displays

- PEN: not published in the sources checked. IANA lists Hisense organizations at 14854, 17824, and 35462. The SNMP manual does not name any of those numbers.
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: `1.3.6.1.7.1.5`
- Serial OID: `1.3.6.1.7.1.7`
- Firmware OID: `1.3.6.1.7.1.6`
- MAC OID: `1.3.6.1.7.1.17` (`getMAC`, wired MAC)
- Other useful OIDs: power `1.3.6.1.7.1.1`, input `.1.2`, input signal `.1.3`, fan speed `.1.4`, uptime `.1.8`, temperature `.1.9`. Full list is in `OID/H/Hisense/OIDS.csv`.
- SNMP versions: the March 2025 manual says version V2 is currently the only supported version
- Notes: The manual names MIB file `HisMIBV3.0.my` and places the `his` node at `1.3.6.1.7`, under `iso.org.dod.internet.mgmt`, not under an enterprise number. That placement is recorded as published. A public copy of `HisMIBV3.0.my` was not found. SNMP is started from Menu, Remote Control, SNMP. The manual says the default read and write community is `public`. The port is configurable from 1024 to 65535. The example screenshot uses port 22168.
- Source: https://mc10299lillehammerteknis.blob.core.windows.net/lillehammertekniske-public/documents/29793/document/8f90833a-b866-4932-baee-4160279efc98/snmp%2buser%2bmanual_v1.0.pdf

## ServiceNow use

Start SNMP on the display and use the configured port. Classify with the model OID after a walk confirms `1.3.6.1.7.1.5` responds. Do not map these displays to a Hisense enterprise sysObjectID until a source publishes one.
