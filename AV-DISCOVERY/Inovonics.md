# Inovonics

SNMP identification notes for ServiceNow Discovery. Values below are taken from the cited sources.

## AARON 640

- PEN: 42111
- sysObjectID: `1.3.6.1.4.1.42111.640` from LibreNMS OS detection
- sysDescr pattern: not published in the sources checked
- Model OID: not published as a separate model scalar. The sysObjectID distinguishes model 640 from model 650.
- Serial OID: `serial` `1.3.6.1.4.1.42111.640.2.1`
- Firmware OID: `version` `1.3.6.1.4.1.42111.640.2.2`
- MAC OID: not published in the sources checked
- Other useful OIDs: `frequency` `1.3.6.1.4.1.42111.640.3.1`, `rssi` `.640.3.3`, `audioLossAlarm` `.640.6.1.1`
- SNMP versions: not published in the sources checked
- Notes: The AARON 640 manual says SNMP Mode defaults to Disabled, default ports are 161 and 162, and the MIB downloads from the unit web UI. The repository already contains `I/Inovonics/INOVONICS-MODEL640-MIB.mib`.
- Source: https://www.inovonicsbroadcast.com/uploads/2017/03/24/640%20Manual%20Rev%201.pdf
- Source: https://gitlab.wikimedia.org/repos/sre/librenms/-/blob/main/resources/definitions/os_detection/aaron.yaml

## AARON 650

- PEN: 42111
- sysObjectID: `1.3.6.1.4.1.42111.650`
- sysDescr pattern: LibreNMS snmprec records `FM Rebroadcast Receiver`
- Serial OID: `serial` `1.3.6.1.4.1.42111.650.2.1`
- Firmware OID: `version` `1.3.6.1.4.1.42111.650.2.2`
- Other useful OIDs: `frequency` `.650.3.1`, `rssi` `.650.3.4`, `audioLossAlarm` `.650.6.1.1`
- Notes: The AARON 650 manual matches the 640 SNMP defaults. The repository already contains `I/Inovonics/INOVONICS-MODEL650-MIB.mib`. LibreNMS copies of that module match the repository object text.
- Source: https://www.inovonicsbroadcast.com/uploads/2017/03/29/650%20Manual%20Rev1.0.1.2.pdf
- Source: https://gitlab.wikimedia.org/repos/sre/librenms/-/blob/main/tests/snmpsim/aaron_650.snmprec

## DAVID IV 719N, 551, and 552

- PEN: 42111
- Notes: The 719N, 551, and 552 manuals say the MIB downloads from the unit and SNMP Mode defaults to Disabled. The 551 and 552 manuals name factory communities public and private. No public MIB file was found for these models. The Model 730 manual checked documents TCP/IP and UECP, not SNMP.
- Source: https://www.inovonicsbroadcast.com/uploads/2021/05/05/719n-manual.pdf
- Source: https://bgs.cc/content/INO-551%20MANUAL.pdf
- Source: https://www.inovonicsbroadcast.com/uploads/552-manual-1-3-1-0.pdf

## ServiceNow use

Classify AARON 640 and 650 from sysObjectID after SNMP is enabled. Use the serial and firmware OIDs from the matching model MIB. For 719N, 551, and 552, obtain the device MIB before building a private-OID pattern.
