# Juice Goose

SNMP identification notes for ServiceNow Discovery. Values below are taken from the cited sources.

## iP15 SNMP power distribution

- PEN: 47857. IANA lists Juice Goose. Juice Goose products are now listed in the LynTec catalog. IANA lists PEN 40891 as RDC, Inc. dba LynTec. Do not classify iP15 SNMP units from PEN 40891 unless a walk shows that tree.
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: the iP 15 SNMP manual prints relay SET commands using `1.3.6.4.47857.101.1`, `.101.2`, and `.101.3`. Integer 0 turns the relay off, 1 turns it on, and 2 cycles power for 3 seconds. The manual says 47857 is the Juice Goose PEN. The printed prefix is `1.3.6.4`, not the IANA enterprise prefix `1.3.6.1.4.1`. Record the printed OID and confirm with a walk before using either form. The manual says the only supported SNMP action is snmpset of those relay variables, and that other variables are ignored.
- SNMP versions: examples use SNMPv2c and say `-v 1` can be used for version 1.
- Notes: Default IP is `192.168.1.77`. Default community is `public`. Community names are limited to 8 lowercase alphanumeric characters and are changed with `SETCOMMUN`. Default RS-232 baud is 19200. SNMP models named in the manual are iP1515-SNMP and iP1520-SNMP. No public Juice Goose MIB file was found. The older juicegoose.com PDF URL now redirects to a LynTec announcement page.
- Source: https://lyntec.com/wp-content/uploads/2026/06/ip_15_series_manual_snmp.pdf

## ServiceNow use

Do not add a Juice Goose SNMP System OID from this catalog. If a walk answers, record the sysObjectID that the device returns. Use the printed relay OIDs only after a walk confirms which prefix the unit implements. Discovery classification should not depend on relay SET operations.
