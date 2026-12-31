# Crystal Vision

SNMP identification notes for ServiceNow Discovery. Every OID below is taken from the Crystal Vision MIBs tracked on pull request #14 or from the cited source.

## Vision 3 and Indigo frames

- PEN: 28681, Crystal Vision Ltd
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: `boardName` column `1.3.6.1.4.1.28681.1.1.1.4`
- Serial OID: `boardSerial` column `1.3.6.1.4.1.28681.1.1.1.6`. The MIB syntax is INTEGER 0..999999.
- Firmware OID: `boardSwVersion` column `1.3.6.1.4.1.28681.1.1.1.8`
- MAC OID: not defined in `CRYSTAL-VISION-MIB`
- Other useful OIDs: Vision frame fault `frameFault` `1.3.6.1.4.1.28681.2.1.2106.1.12`. Frame type column `1.3.6.1.4.1.28681.1.2.1.3`. Trap filter example in the Vision 3 manual uses `1.3.6.1.4.1.28681.4.1.0.1-2`.
- SNMP versions: Vision 3 manual says the SNMP window can select SNMP v1 or v2. AV-iQ product text says the frame SNMP protocol supports versions 1, 2, and 3.
- Notes: Crystal Vision has ceased trading. The support site still publishes `SNMP_MIB-19464.zip` with 229 MIB modules, including `CRYSTAL-VISION-MIB` and one module per remote-enabled board. Vision 3 includes SNMP. Indigo AE and SE frames need a licence to activate the pre-installed SNMP agent. The Vision 3 manual uses a Net-SNMP agent. The 229 Crystal Vision modules are tracked on pull request #14 and were removed from this branch to avoid duplicating that pull request. The OID index remains `OID/C/Crystal Vision/OIDS.csv`. `snmptranslate` resolved `boardSerial`, `boardSwVersion`, `boardName`, and `frameFault`. The Vision 3 manual prints the example OID `1.3.6.1.4.28681.1.2.1.150.1.4` for `isTempOK`; that printed form omits the enterprise arc `1` and uses an older Indigo numbering. The Vision frame module on pull request #14 places `frameFault` at `1.3.6.1.4.1.28681.2.1.2106.1.12`.
- Source: https://www.crystalvision.tv/control-files
- Source: https://www.crystalvision.tv/wp/wp-content/uploads/2022/09/SNMP_MIB-19464.zip
- Source: https://www.crystalvision.tv/wp/wp-content/uploads/2022/09/vision3manual.pdf
- Source: https://www.crystalvision.tv/wp/wp-content/uploads/2022/09/snmpmibsguide.pdf
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## ServiceNow use

Classify from PEN 28681 after a walk of the frame layout table. Use `boardName` for the card type, `boardSerial` for the card serial, and `boardSwVersion` for card firmware. Probe `frameFault` on Vision frames. Enable the Indigo SNMP licence before Discovery on AE and SE frames.
