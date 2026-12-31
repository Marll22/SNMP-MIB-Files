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

## MS-500 camera

- PEN: 1602
- SNMP versions: the MS-500 product page and spec sheet list SNMPv1, SNMPv2c, and SNMPv3 over MIB2.
- Notes: Those pages do not print a community string, a sysObjectID, or a private OID. Canon support article ART139892 describes SNMP enable and community name, and says v1 and v2c are supported and v3 is unsupported. The fetched article text does not name MS-500, so that version statement is not applied to MS-500. The article does not print a factory community. Do not classify MS-500 from Canon printer sysObjectID values.
- Source: https://www.usa.canon.com/shop/p/ms-500
- Source: https://support.usa.canon.com/kb/s/article/ART139892

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware. Do not classify a Canon device as a projector from the printer sysObjectID values.

## LV-8320 community defaults

- PEN: 1602
- Notes: The LV-8320 network manual says Refer community default is `public` and trap community default is `public`. The projector allows read-only access only. This default does not apply to the XEED WUX5000 family, whose factory receive and trap community cells are blank and whose SNMP factory setting is OFF.
- Source: http://gdlp01.c-wss.com/gds/0/0300005470/01/lv-8320_network_manual_c_en.pdf
- Source: https://www.projectorcentral.com/pdf/projector_manual_7023.pdf
