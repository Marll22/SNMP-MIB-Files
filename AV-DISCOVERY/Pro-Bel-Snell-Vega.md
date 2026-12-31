# Pro-Bel / Snell Vega 30

SNMP identification notes for ServiceNow Discovery. Every OID below is taken from the cited source.

IANA assigns PEN 6419 to Pro-bel Ltd. The Vega 30 MIB listing places `probelLtd` at `{ enterprises 6419 }`. Snell & Wilcox Ltd holds a separate PEN, 7995. Some OID databases also label 6419 as Chyron Corporation; the current IANA enterprise-numbers file still lists Pro-bel Ltd.

## Vega 30 SDI router

- PEN: 6419
- sysObjectID: not published in the sources checked. The product node printed in the MIB listing is `vega30Router ::= { probelProducts 4 }`, which is `1.3.6.1.4.1.6419.1.1.4`.
- sysDescr pattern: not published in the sources checked
- Model OID: `versionName` `1.3.6.1.4.1.6419.1.1.4.1.1.2` is described as the application name. A separate model object was not printed.
- Serial OID: `versionSerialNumber` `1.3.6.1.4.1.6419.1.1.4.1.1.32`
- Firmware OID: `versionApplication` `1.3.6.1.4.1.6419.1.1.4.1.1.1`. FPGA firmware revisions are `versionFirmwareRevA` `.1.21`, `versionFirmwareRevB` `.1.22`, `versionFirmwareRevC` `.1.23`, and `versionFirmwareRevZ` `.1.24` under `statusVersion`.
- MAC OID: `versionMacAddress` `1.3.6.1.4.1.6419.1.1.4.1.1.31`
- Other useful OIDs: `statusPSU1` `1.3.6.1.4.1.6419.1.1.4.1.3.1`, `statusPSU2` `.1.3.2`, `statusFan` `.1.4`, `statusFanSpeed` `.1.5`, `statusTemperature` `.1.6`, `routerName` `1.3.6.1.4.1.6419.1.1.4.3.1.1`. Traps include PSU, fan, destination protect, client name, and routed source under `routerEvents` `1.3.6.1.4.1.6419.1.1.4.101`.
- SNMP versions: the manual describes SNMP V2 format MIBs. It does not name v1/v2c/v3 support separately.
- Notes: The manual says SAM MIB files can be downloaded from `https://s-a-m.com/support/protocols-and-mibs/`. That URL returned HTTP 500 in this pass. GitHub code search for `Vega30Router` and `PROBEL-COMMON` returned no file. The printed listing is incomplete as a compilable MIB because several SYNTAX and assignment lines are split across the page image, so the MIB files were not committed. Numeric objects with a printed parent assignment are indexed in `OID/P/Pro-bel Ltd/OIDS.csv`. `PROBEL-COMMON` also names `probelSiriusRouter ::= { probelProducts 1 }` and `probelHaloRouter ::= { probelProducts 2 }`. SNMP must be enabled; community names for Get, Set, and traps are configurable objects, and the manual does not print factory defaults.
- Source: https://www.manualslib.com/manual/1411242/Snell-Advanced-Media-Vega-30.html?page=257
- Source: https://www.manualslib.com/manual/1411242/Snell-Advanced-Media-Vega-30.html?page=259
- Source: https://www.manualslib.com/manual/1411242/Snell-Advanced-Media-Vega-30.html?page=261
- Source: https://www.iana.org/assignments/enterprise-numbers.txt

## ServiceNow use

Classify Vega 30 routers from PEN 6419 together with a walk of `versionSerialNumber` and `versionMacAddress`. Do not use Snell PEN 7995 for this router. Confirm SNMP is enabled before Discovery.

## Community wording on RollCall page 131

- Notes: Page 131 says the read-only community is typically set to `public` and the read-write community is typically set to `Private`. The P button returns a setting to its preset default, and the page does not print those preset values.
- Source: https://www.manualslib.com/manual/1411242/Snell-Advanced-Media-Vega-30.html?page=131
