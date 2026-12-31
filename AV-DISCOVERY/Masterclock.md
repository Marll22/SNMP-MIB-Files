# Masterclock

SNMP identification notes for ServiceNow Discovery. Values below are taken from the cited sources.

## GMR, NTP, PTP, and related clocks

- PEN: 45561. IANA lists Masterclock, Inc.
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: `model` `1.3.6.1.4.1.45561.1.1.1.52`
- Serial OID: `serialNumber` `1.3.6.1.4.1.45561.1.1.1.51`
- Firmware OID: `firmwareVersion` `1.3.6.1.4.1.45561.1.1.1.50`
- MAC OID: not published in the sources checked
- Other useful OIDs: `manufacturer` `1.3.6.1.4.1.45561.1.1.1.1`; NTP stratum `ntpStratumLevel` `1.3.6.1.4.1.45561.1.1.1.5`; GPS health `gpsHealth` `.1.1.1.26`. Numeric OIDs are in `OID/M/Masterclock/OIDS.csv`.
- SNMP versions: support articles say SNMP-capable devices support v1, v2, and v3. The GMR1000/GMR5000 manual says the agent supports versions 1 and 2. The software page says the custom MIB requires firmware 3.3.4 or later and supports SNMP versions 1 through 3.
- Notes: SNMP v1 and v2 are disabled by default. The agent is started from WinDiscovery. Community strings are configured on the device; the checked pages say default communities exist and a custom community can be selected, but they do not print the default community value. The public zip `Masterclock-MIB---1-0-6-2022-03-03-beta` contains 15 MIB modules. Fourteen modules passed `smilint -l 3` with no level 3 messages, compiled with mibdump, and `snmptranslate` resolved `serialNumber`. `MASTERCLOCK-EOD20-MIB` compiled and resolved, but `smilint -l 3` reported invalid group members, so that file was indexed and not committed. Several modules reuse MODULE-IDENTITY `mcId` at `1.3.6.1.4.1.45561.100` or `.101`. Load one product MIB at a time.
- Source: https://www.masterclock.com/software-products.html
- Source: https://www.masterclock.com/cmss_files/attachmentlibrary/Software/Masterclock-MIB-for-SNMP/Masterclock-MIB---1-0-6-2022-03-03-beta-20221220T141512Z-001.zip
- Source: https://support.masterclock.com/articles/learning/KB-SNMP-001.html
- Source: https://www.masterclock.com/cmss_files/attachmentlibrary/GMR-1000/GMR-Series-User-Manual-v2-2.pdf

## ServiceNow use

Do not add a Masterclock SNMP System OID until a walk records sysObjectID. After classification, query model, serial, and firmware on the custom MIB instances. Enable SNMP v1 or v2 before Discovery if those versions are required. Confirm the community on the device.
