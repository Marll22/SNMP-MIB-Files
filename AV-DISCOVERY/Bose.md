# Bose

SNMP identification notes for ServiceNow Discovery. Values below are taken from the cited source.

## Videobar VB1 and VB-S

- PEN: 6036
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: `1.3.6.1.4.1.6036.727.214` (`o-system-model`)
- Serial OID: `1.3.6.1.4.1.6036.727.16` (`o-system-serialNumber`)
- Firmware OID: `1.3.6.1.4.1.6036.727.22` (`o-system-firmwareVersion`)
- MAC OID: `1.3.6.1.4.1.6036.727.128` (`o-network-mac`)
- Other useful OIDs: camera firmware `o-camera-firmwareVersion`; WiFi MAC `o-wifi-mac`; Bluetooth MAC `o-bluetooth-mac`. Numeric OIDs are in `OID/B/Bose/OIDS.csv`.
- SNMP versions: SNMPv3
- Notes: The Videobar SNMP Admin Guide version 1.5 says Videobars support SNMP version 3. The SNMP context is not configurable and must be `my-context`. All values are strings. SNMP is enabled in the Videobar Configuration or Administration application. The guide does not state a default username or password. The MIB is Appendix A of the guide and is stored as `B/Bose/VB1-MIB.mib`. `smilint -l 3` reports that the revision date `202204210000Z` is after LAST-UPDATED `201905010000Z`. That is how the vendor published the module.
- Source: https://assets.boseprofessional.com/m/5915656503e73eb6/original/ug_videobar_snmp.pdf

## ServiceNow use

Classify on the model OID or sysDescr after a walk confirms the device answers SNMPv3. Put serial, model, firmware, and MAC into the identification pattern. Do not assume a factory SNMPv3 user.

## ControlSpace ESP and related processors

- PEN: 6036
- Notes: ControlSpace Serial Control Protocol v5.14.1 lists serial-over-Ethernet on TCP port 10055 for ESP-880 and related processors. The fetched protocol and ESP-880 installation guide texts do not mention SNMP. Do not use Videobar SNMPv3 OIDs for these processors.
- Source: https://assets.boseprofessional.com/m/3f75dade2573b467/original/ControlSpace-Serial-Protocol-v5-14-1.pdf
