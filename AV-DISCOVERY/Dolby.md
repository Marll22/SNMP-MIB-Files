# Dolby

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## CP750 cinema processor

- PEN: 6729
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: the CP750 SNMP note names cp750SerialNumber but does not publish the numeric OID
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: named variables include cp750AssetTag, digital input valid flags, input selection, fader, bitstream format, decode mode, mute, relay status, and meter levels. Numeric OIDs were not published in the documents checked.
- SNMP versions: SNMPv2c. The note also lists SNMPv3 framework MIBs as accessible.
- Notes: Standard MIB-II, IF-MIB, IP-MIB, TCP-MIB, and UDP-MIB sections are listed. DOLBY-CP750-MIB is documented as available on the Dolby Digital Cinema Resources CD and from sales representatives. No public copy of that MIB was found. Do not invent numeric OIDs for the named variables.
- Source: https://smart-story.ru/files/products/multimedia/Audio_processors/Dolby/CP750/Docs/CP750-SNMP.pdf
- Source: https://www.beamsystems.nl/media/2415/dolby-cp750-installation-manual.pdf

## CP950 and CP950A

- PEN: 6729
- sysObjectID: not published in the sources checked
- Notes: The CP950/CP950A manual says SNMP is read-only monitoring, the MIB zip is downloaded from the processor web client, and the file is DOLBY-CP950.mib. Traps require software 2.1.0.13 or later. Named monitorable items include chassis serial, software version, fans, temperature, power supply, fader, and mute. Numeric OIDs were not published in the manual.
- Source: https://professional.dolby.com/siteassets/products/cp950a/dolby_cp950-cp950a_manual_issue_13.pdf

## Cinema show-player objects under enterprise 6729

- PEN: 6729
- Serial OID: oid-base names `showPlayerSerialNumber` as `1.3.6.1.4.1.6729.2.1.1.4.1.1.1`.
- Firmware OID: oid-base names `showPlayerSWVersion` as `1.3.6.1.4.1.6729.2.1.1.4.1.1.3`.
- Other useful OIDs: `showPlayerAssetTag` `.4.1.1.2`; `showPlayerIPAddress` `.4.1.1.6`; `showPlayerEvents` `.4.1.5`; cinema storage `fanTable` `1.3.6.1.4.1.6729.2.1.1.6.1.2.2`. Full index: `OID/D/Dolby/OIDS.csv`.
- Notes: oid-base publishes the names and numeric OIDs and does not print an instance suffix or product model. Public Doremi server documents use enterprise 24391. Walk before using these objects as a chassis identity. No public Dolby MIB file was retrieved.
- Source: https://oid-base.com/get/1.3.6.1.4.1.6729.2.1.1.4.1.1.1
- Source: https://oid-base.com/get/1.3.6.1.4.1.6729.2.1.1.6.1.2.2

## CP850 and Multichannel Amplifier

- Notes: A public CP850 manual that prints numeric SNMP OIDs was not retrieved. The cinema-nmap CP850 script uses TCP 80 and 61408 and ASCII status reads. The Multichannel Amplifier manual prints default IP `192.168.1.143` and names standby SNMP objects without numeric OIDs.
- Source: https://github.com/jamiegau/cinema-nmap-scripts
- Source: https://professional.dolby.com/siteassets/products/dolby-audio-products/dolby-multichannel-amplifier/dolby_multichannel_amplifier_manual_8800376_issue_7.pdf

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.
