# Studer

SNMP identification notes for ServiceNow Discovery. Values below are taken from the cited sources.

## OnAir 3000 and Route 6000

- PEN: 26997 is Studer Professional Audio GmbH. PEN 11386 is Studer. PEN 47183 is Studer Innotec SA.
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: the OnAir 3000 operating instructions say a MIB describes readable managed objects, and traps are configured in `snmp.xml`. No public MIB file was found on the Studer FTP mirror at reeltoreel.nl.
- SNMP versions: not published in the sources checked
- Notes: Swiss Sound September 2008 says OnAir 3000 software 3.0 and Route 6000 software 2.0 support SNMP traps and polls.
- Sources: https://www.manualslib.com/manual/1008654/Studer-Onair-3000.html?page=202 ; https://www.reeltoreel.nl/studer/Public/SwissSound/SwissSound51eSep08.pdf

## ServiceNow use

Do not invent OnAir OIDs. Classify only after a walk, and obtain the MIB from Studer if private objects are required.

## Route 6000 relative OIDs

- Firmware OID: Appendix B prints Route 6000 software version as relative OID `.5.2`. The enterprise prefix was not printed.
- Notes: iControl plug-in `IC-SNMP-204`. Do not expand the relative OIDs until a walk shows the prefix. See `MTM400-Route6000-VF0037-Sencore-followups.md`.
- Source: https://essaudio.pl/pdf/route6000/02.pdf
