# Canon projectors

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## REALiS and XEED projectors

- PEN: 1602, CANON Inc.
- sysObjectID: LibreNMS printer detection uses `1.3.6.1.4.1.1602.4.2`, `.4.3`, and `.4.7`. Those values are printer identifiers, not projector identifiers. A projector sysObjectID was not published in the sources checked.
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: CANON-MIB object canPdInfoProductType `1.3.6.1.4.1.1602.1.1.1.3` includes value projector(14). That object distinguishes a projector from a printer when the device implements CANON-MIB. It is not a model string.
- SNMP versions: Canon projector manuals document SNMP V1, V2c, and V3. Factory default SNMP is OFF. The WUX10 manual lists traps coldStart, warmStart, authenticationFailure, faultyLamp, faultyPowerSupply, temperatureAbnormality, lampStatusChange, faultyCoolingFan, faultyLampCover, and filterMessage.
- Notes: The WUX5000 / WUX4000 / WX6000 / SX6000 manual gives factory web login root / system and default IP 192.168.254.254. Those are web credentials, not SNMP community strings. The receive community is configured by the operator. No public Canon projector MIB file was found. Printer OIDs already in `OID/C/Canon/OIDS.csv` must not be used to classify a projector.
- Source: https://oid-base.com/get/1.3.6.1.4.1.1602.1.1.1.3
- Source: https://downloads.canon.com/cpr/software/projectors/REALiS_WUX10_User-Manual.pdf
- Source: https://support.usa.canon.com/kb/s/article/ART172899
- Source: https://support.usa.canon.com/kb/s/article/ART131466

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware. Do not classify a Canon device as a projector from the printer sysObjectID values.
