# Datum Systems

SNMP identification notes for ServiceNow Discovery. Values below are taken from the cited sources.

## M7 satellite modems

- PEN: 31968. This is not Microsemi/Datum Austin PEN 601.
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked. The front panel shows the factory serial number.
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: M7 top-level `1.3.6.1.4.1.31968.3.1.3`. Modulator IF output level example `1.3.6.1.4.1.31968.3.1.3.1.2.1.4.1.1.5.1` (`modIfIFLevel.1`).
- SNMP versions: v1 and v2c
- Notes: Default communities printed in the M7 manual are `public`, `private`, and trap community `datum`. MIB files `DATUM-REG-MIB` and `DATUM-M7-MODEM-MIB` were not retrieved. Numeric objects printed in the manual are indexed in `OID/D/Datum Systems/OIDS.csv`.
- Source: https://sky-brokers.com/wp-content/uploads/2022/08/Operations-Manual-Datum-Systems-M7DM7LD-Demodulator.pdf

## ServiceNow use

Classify M7 modems from PEN 31968 and a walk of `1.3.6.1.4.1.31968.3.1.3`. Do not use PEN 601. Read serial from the modem until a private serial OID is confirmed from the MIB.
