# Leitch / Harris X50

SNMP identification notes for ServiceNow Discovery. Every fact below is taken from the cited source.

## X50 converter

- PEN: 3142, Leitch Technology International Incorporated. Harris Selenio products in this repository use Harris PEN 290.
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: the X50 manual says `leitch.mib` sets up `leitchProducts` and `leitchCommon` under the Private Enterprise branch, and that `ccsAlarm.mib` adds a `ccsAlarms` sub-branch to `leitchCommon`. Product-specific X50 MIBs appear under the X50 folder of `leitchProducts`. The manual does not print numeric assignments.
- SNMP versions: the manual documents SNMP trap destinations and says traps can use a selected SNMP version. Default trap port is 162.
- Notes: The manual says Harris MIB files can be downloaded from the Harris website. Public copies of `leitch.mib`, `ccsAlarm.mib`, and the X50 product MIB were not retrieved. GitHub code search for `leitch.mib` and `leitchProducts` returned no file. A 2005 Harris note says NEO and 6800+ platforms gained SNMP support.
- Source: https://www.manualslib.com/manual/3960713/Harris-X50.html?page=39
- Source: https://www.manualslib.com/manual/3960713/Harris-X50.html?page=40
- Source: https://www.tvtechnology.com/news/harris-expands-snmp-support-for-leitch-products
- Source: https://oid-base.com/get/1.3.6.1.4.1.3142

## Platinum router

- Notes: The DataMiner Harris Platinum Router connector uses SNMP on port 161 with connector defaults public and private, and also uses the LRC protocol on port 52116. Those community values are connector defaults, not confirmed factory defaults. The connector status page includes Device Name, Product Type, PSU, sync, fan, and hardware-slot parameters. Numeric OIDs were not printed in the connector overview.
- Source: https://docs.dataminer.services/connector/doc/Harris_Platinum_Router.html

## Platinum SX Hybrid multiviewer

- PEN: 3142
- Notes: The Platinum SX Hybrid manual says the multiviewer SNMP agent uses the Windows SNMP service. The trap community example is usually `public`. Named MIB files are `leitch.mib`, `ccsAlarm.mib`, `MULTIVIEWERMODULE.mib`, `MULTIVIEWERSYSTEM.mib`, and `PIP.mib`. Numeric OIDs were not printed, and public copies of those multiviewer MIB files were not retrieved.
- Source: https://manualzz.com/doc/32152986/imagine-communications-platinum-sx-hybrid-multiviewer-ins...

## ServiceNow use

Walk MIB-2 first, as the X50 manual suggests. Do not invent Leitch product OIDs that the manuals did not print. Keep Leitch PEN 3142 separate from Harris PEN 290.
