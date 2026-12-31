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

## ServiceNow use

Classify ECO8000 units with the firmware OID after a walk confirms PEN 47445. Older firmware used the Tektronix tree, so confirm the enterprise number before applying this pattern.
