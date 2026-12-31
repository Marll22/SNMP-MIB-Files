# Analog Way

SNMP identification notes for ServiceNow Discovery. Values below are taken from the cited sources.

## Midra 4K

- PEN: 60391
- sysObjectID: the application note says sysObjectID identifies Analog Way. It does not print a numeric sysObjectID.
- sysDescr pattern: not published in the sources checked
- Model OID: awReference 1.3.6.1.4.1.60391.1.1
- Serial OID: awSerialNumber 1.3.6.1.4.1.60391.1.2
- Firmware OID: awSoftwareVersion 1.3.6.1.4.1.60391.1.3
- MAC OID: ifPhysAddress 1.3.6.1.2.1.2.2.1.6
- Other useful OIDs: device label awLabel .1.4; global hardware status .3.1; fan alarm .4.1.1.2; fan speed .4.1.1.3; temperature alarm .5.1.1.2; temperature .5.1.1.3; input status .11.2.1.5. Notifications include awAlarmGlobalHardware .12.0.1, awAlarmFans .12.0.4, and awAlarmTemperature .12.0.5. Power-supply objects are marked not applicable to Midra 4K.
- SNMP versions: SNMPv2
- Notes: The official MIB was downloaded from https://dwn01.analogway.com/Site+Internet/Series/Midra+4k/Common/SNMPv2-MIB/analog-way-mib.mib. The file redefines standard MIB-II objects and smilint level 3 reports that ifIndex has no range restriction. pysmi did not compile the module in this environment. The MIB file was not committed. The application note publishes ports 161 and 162 and the proprietary OID table. SNMP agent enablement is in Control > SNMP Protocol > Settings.
- Source: https://dwn01.analogway.com/Site+Internet/Series/Midra+4k/Common/Application+Notes/midra-4k-snmpv2-mib-architecture---application-note.pdf
- Source: https://impact-even.com/userfiles/files/telechargement/video/analogway_pls4k_manuel.pdf

## Ascender / LiveCore

- PEN: 60391
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: none recorded
- SNMP versions: not published in the sources checked
- Notes: The LiveCore user manual documents Web RCS and TCP or UDP ASCII control. SNMP is not listed for Ascender, SmartMatriX Ultra, NeXtage, or LivePremier units covered by that manual.
- Source: https://paris.novelty.fr/wp-content/uploads/downloaded/downloads/materiel_manuels/analog-way_ascender16_livecore-unit-user-manual-uk.pdf

## Aquilon / LivePremier

- PEN: 60391
- Notes: The Aquilon FAQ documents a REST API and the AWJ JSON protocol. The checked FAQ text does not mention SNMP. Do not apply Midra 4K private OIDs to Aquilon unless a walk returns them.
- Source: https://www.analogway.com/aquilon-faqs

## Alta 4K Zenith 100 and Zenith 200

- PEN: 60391
- Notes: The Alta 4K FAQ and Zenith 200 datasheet list built-in SNMPv2-MIB network monitoring, a REST API, and AWJ. No private serial OID or MIB filename was printed for Alta 4K. Pull request #14 stores `ANALOG-WAY-MIB`. This branch did not change that file.
- Source: https://www.analogway.com/alta-4k-faqs
- Source: https://mail.analogway.com/files/uploads/produit/download/zenith-200-datasheet-en.pdf

## LivePremier v4.2

- PEN: 60391
- Notes: The LivePremier user manual v4.2 prints default IP `192.168.2.140` and documents Web RCS, AWJ, and REST control. The fetched manual text does not mention SNMP.
- Source: https://s3.eu-west-3.amazonaws.com/aw.store01/Site+Internet/Series/LivePremier/Common/User+Manual/user-manual-LivePremier+v4.2.pdf

## ServiceNow use

Use awReference, awSerialNumber, and awSoftwareVersion after a walk confirms the device implements ANALOG-WAY-MIB. Do not rely on a sysObjectID that the sources did not print.
