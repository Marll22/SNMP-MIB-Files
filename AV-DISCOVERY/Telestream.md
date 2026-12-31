# Telestream

SNMP identification notes for ServiceNow Discovery. Values below are taken from the cited sources.

## ECO8000 automatic changeover

- PEN: 47445
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: `versionInfoFwStatus` `1.3.6.1.4.1.47445.1.1.3.2.1`
- MAC OID: not published in the sources checked
- Other useful OIDs: module identity `eco8000` is `1.3.6.1.4.1.47445.1.1.3`. The MIB also defines PLD and combiner firmware version objects.
- SNMP versions: SNMPv2c
- Notes: The user manual says the default public community is `public` and the default private community is `private`, and that the two strings must be different. The MIB downloads from the instrument web UI and is also inside the firmware zip. Firmware V2.0.1 zip `ECO8000-Firmware-V2.0.1-P00010163D.zip` contains `ECO8000-MIB.mib`. That file passed `smilint -l 3`, pysmi, and snmptranslate and was stored as `T/Telestream/ECO8000-MIB.mib`. Release notes say firmware 2.0 moved the MIB from the Tektronix OID to the Telestream OID.
- Source: https://www.telestream.net/download-files/signal-generators/ECO8000-Firmware-V2.0.1-P00010163D.zip
- Source: https://www.telestream.net/pdfs/user-guides/ECO8000-User-Manual-071371700D.pdf
- Source: https://www.telestream.net/pdfs/release-notes/ECO8000-Automatic-Changeover-Unit-V2.0.1-Release-Notes-D00010045C.pdf

## Lightspeed Live and DIVA

- PEN: 47445. IANA lists Telestream LLC.
- sysObjectID: not published in the sources checked.
- Notes: The Lightspeed Live Capture guide says MIB files for SNMP management are on the server at `C:\Program Files\Telestream\Live Stream Server` and on the product DVD or USB media in the SNMP folder. The Live Stream data sheet lists SNMP monitoring. The DIVA 9.5 administration guide says the DIVA SNMP agent uses the Windows SNMP service and names the product MIB `mib_A_1.my`. A Telestream support article says to load that MIB and names community `public`. No public Lightspeed or DIVA MIB file was retrieved, so no numeric DIVA or Lightspeed OID was recorded. Wirecast is desktop streaming software; the checked Telestream pages do not describe a Wirecast SNMP agent.
- Source: https://www.telestream.net/pdfs/user-guides/Lightspeed-UserGuides/Lightspeed-Live-Guide.pdf
- Source: https://www.telestream.net/pdfs/datasheets/dat-Lightspeed-Live-Stream.pdf
- Source: https://www.telestream.net/telestream-support/diva/documentation/DIVA_Core/Release_9.5/DIVA_9-5_Install_and_Admin_guide.pdf
- Source: https://telestream.my.site.com/s/article/Setting-up-SNMP-Agent-on-Windows-and-configuring-SNMP-Log-Files

## Sentry video quality monitors

- PEN: 47445
- Notes: The Sentry Series user manual says Sentry supports up to four SNMP trap destinations and can send alert traps. The manual does not print numeric OIDs or a MIB filename.
- Source: https://www.telestream.net/pdfs/user-guides/Sentry-Series-Video-Quality-Monitors-User-Manual-V10.6-077320205.pdf

## ServiceNow use

Classify ECO8000 units with the firmware OID after a walk confirms PEN 47445. Older firmware used the Tektronix tree, so confirm the enterprise number before applying this pattern. Classify Lightspeed Live, DIVA, or Sentry only after a walk of the installed agent returns a sysObjectID.
