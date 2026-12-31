# Ateme DR5000 MIB and CM5000 identity notes

SNMP identification notes for ServiceNow Discovery. Pull request #14 head `37732e4f` was current before this commit. That branch does not change Ateme files. The DR5000 manual notes were already on the remote branch in `63a67df6`.

## Ateme DR5000 MIB

- PEN: 27338.
- Source file: Observium Jira OBS-3842 attachment `ATEME-DR5000-MIB.smi`, last updated in the module as `202102022139Z`.
- Validation: `smilint -l 3` exited 0. mibdump compiled the module. snmptranslate resolved `dr5000UnitName` `1.3.6.1.4.1.27338.5.2.1`, `dr5000UnitModel` `.5.2.2`, and `dr5000UnitSerialNumber` `.5.2.3`.
- Firmware OID: `dr5000SoftwareCurrentVersion` `1.3.6.1.4.1.27338.5.6.1`, backup `.5.6.2`, factory `.5.6.3`.
- Notes: Level 6 smilint reports identifier names longer than 64 characters and a missing revision clause for the last update. Those are not level-3 failures. The module is stored as `A/Ateme/ATEME-DR5000-MIB.mib` and indexed in `OID/A/Ateme/OIDS.csv`. The earlier manual note that the serial leaf was unpublished is superseded by this MIB.
- Source: https://jira.observium.org/browse/OBS-3842
- Source: A/Ateme/ATEME-DR5000-MIB.mib

## Ateme CM5000

- PEN: 27338.
- Serial OID: the CM5000 manual names `kyrion2UnitSerialNumber` and shows instance `.0`. The numeric leaf was not printed.
- Firmware OID: `kyrion2Software` `1.3.6.1.4.1.27338.4.4`.
- Other useful OIDs: `kyrion2Unit` `1.3.6.1.4.1.27338.4.2`; `kyrion2Hardware` `.4.5`; `kyrion2Snmp` `.4.9`.
- Notes: The manual says `public` is the read-only community and `private` is the read-write community, and that those strings can be overridden. No public CM5000 MIB file was found. pysnmp URLs for `ATEME-KYRION2-MIB` returned HTTP 404.
- Source: https://www.manualslib.com/manual/2034207/Ateme-Kyrion-Cm5000.html?page=81
- Source: https://www.manualslib.com/manual/2034207/Ateme-Kyrion-Cm5000.html?page=83
- Source: https://www.manualslib.com/manual/2034207/Ateme-Kyrion-Cm5000.html?page=86
