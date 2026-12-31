# Leyard TVF datasheet without SNMP and Planar UltraLux community default

SNMP identification notes for ServiceNow Discovery. Pull request #14 head `2cf53b37` was current before this commit. That branch changes Planar MIB files and `OID` indexes already coordinated earlier. This commit does not change Planar MIB files, Planar OID files, or `OID/README.md`.

## Leyard TVF Series

- Leyard TVF Series specification lists models TVF009 through TVF040, pixel pitch, power, and certifications. The fetched specification text does not mention SNMP, a community, a MIB, or numeric OIDs.
- Do not copy the Planar UltraLux default community `public` onto a Leyard TVF wall without a printed TVF source.
- Source: https://www.planar.com/media/438632/leyard-tvf-led-video-wall-data-sheet.pdf

## Planar UltraLux

- PEN: 19125.
- UltraLux installation guide says SNMP monitoring is available if the SNMP option is enabled in the web browser settings. The MIB used for all Planar display products is `PLANAR-DISPLAY-MIB.txt`. All Planar SNMP objects in that table are read-only, and no traps are used. The default read-only community string for all Planar SNMP objects is `public`.
- Source: https://www.planar.com/media/68430/020-1207-00b_ultralux_installation_guide.pdf

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.
