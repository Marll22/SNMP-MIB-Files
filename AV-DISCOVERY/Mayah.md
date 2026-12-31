# Mayah

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## Centauri, C12, and FLASHMAN codecs

- PEN: 6210
- sysObjectID: a Checkmk plugin classifies the device when sysObjectID starts with `1.3.6.1.4.1.6210`. A full sysObjectID value was not published in the sources checked.
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked. The communication manual maps `sys_hardware` to `1.3.6.1.4.1.6210.1.4`, which returns a hardware type code.
- Serial OID: `1.3.6.1.4.1.6210.1.1`
- Firmware OID: `1.3.6.1.4.1.6210.1.5` (`sys_software`)
- MAC OID: not published in the sources checked
- Other useful OIDs: system name `1.3.6.1.4.1.6210.1.2`. Checkmk names `1.3.6.1.4.1.6210.1.6` `syshealth1` and decodes case temperature from hex bytes 4-6, CPU temperature from bytes 6-8, and fan RPM from bytes 10-12 multiplied by 100. Trap enable objects include system alarm `1.3.6.1.4.1.6210.11.1` and decoder frame `.11.3`. The full command-to-OID map is in `OID/M/Mayah/OIDS.csv`.
- SNMP versions: FLASHMAN II manual lists SNMP control on UDP 161 and traps on UDP 162. CENTAURI III manual says traps follow SNMP versions 1.0, 1.1, 2.0, and 2.1.
- Notes: The Centauri Communication Reference Manual, revision 30.01.08, prints an SNMP-OID beside each remote command. A public Mayah MIB file was not found. GitHub code search for `1.3.6.1.4.1.6210 Mayah` returned no file.
- Source: https://doczz.net/doc/2951561/centauri_ii-referenc..
- Source: https://gitea.mbirth.uk/welttv/check_mk-plugins/commit/24f3e9c2408dd3b6bd59b37b6ac4fb3ef3f23e00
- Source: https://manualzz.com/doc/30260678/mayah-flashman-ii-audio-recorder-operating-manual

## ServiceNow use

Classify with a sysObjectID prefix of `1.3.6.1.4.1.6210` only after a walk confirms that prefix. Use serial OID `1.3.6.1.4.1.6210.1.1` and software OID `.1.5` after confirming those instances exist on the target firmware.
