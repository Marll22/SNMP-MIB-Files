# ViewSonic and InFocus

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## ViewSonic projectors

- PEN: not confirmed in this pass
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: not published in the sources checked
- SNMP versions: the VS13835 / Pro9500 manual documents SNMP management, a downloadable MIB from the projector web UI, and traps for failure and warning. It does not name v1, v2c, or v3.
- Notes: The manual says to open Port Settings and click Download MIB file. SNMP is enabled on that page, and the community name is set under Security Settings. A network restart is required after those changes. The manual does not state a factory community. No public copy of the downloaded MIB was found. PJ Network Manager documentation for related projectors describes a private MIB, lamp life, temperature, and power traps, without publishing numeric OIDs.
- Source: https://manualsdump.com/en/manuals/viewsonic-vs13835/109668/189
- Source: https://www.manuallib.com/download/2023-10-17/LWU505%20SNMP%20Manager%20Software%20User%20Manual.pdf

## InFocus projectors

- PEN: 33790, InFocus Corporation
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: not published in the sources checked
- SNMP versions: the IN5122 network manual documents SNMP management and a Download MIB file control. It does not name v1, v2c, or v3.
- Notes: The IN5122 manual uses the same web steps as the ViewSonic manual: Port Settings, Download MIB file, enable the SNMP port, set the community, and restart the network. The IN5100 manual documents community name, sysLocation, and sysContact, and does not mention a MIB download. No public InFocus MIB file was found. The InFocus support site lists manuals and RS-232 commands, not a MIB.
- Source: https://www.manualslib.com/manual/703334/Infocus-In5122.html?page=81
- Source: https://www.manualsdir.com/manuals/126649/infocus-in5100.html?page=17
- Source: https://infocus.com/support

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware. Until a MIB or walk is available, classify these projectors only from a confirmed sysObjectID or sysDescr, and do not invent private OIDs.
