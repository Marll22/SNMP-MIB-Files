# Nautel

SNMP identification notes for ServiceNow Discovery. Values below are taken from the cited sources.

## Transmitters

- PEN: 28142
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: VS `vsControllerTransmitterType` `1.3.6.1.4.1.28142.1.300.256.2317`. VX `vxControllerTransmitterTypeChannelAddress` `1.3.6.1.4.1.28142.753915.1.365761128.2432`.
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: the public directory at http://www3.nautel.com/pub/SNMP_MIBs/ lists NX, NV, NVLT, VS, VX, GV, and GV2 modules. A Nautel training slide gives the example OID `.1.3.6.1.4.1.28142.1.300.256.329.0` for a VS300 bias voltage.
- SNMP versions: the training slide describes SNMP managers and agents and ports 161/162. It does not name a default community.
- Notes: These modules passed `smilint -l 3`, pysmi, and snmptranslate and were added under `N/Nautel/`: `NAUTEL-MIB`, `NAUTEL-TC-MIB`, `NAUTEL-NX-MIB`, `NAUTEL-VS-MIB`, `NAUTEL-NVLT-MIB`, `NAUTEL-VX-MIB`, `NAUTEL-GV-MIB`, and `NAUTEL-GV2-MIB`. Older product modules import textual conventions from `NAUTEL-MIB`. VX, GV, and GV2 import them from `NAUTEL-TC-MIB`. `NAUTEL-NV4.3-MIB.txt` failed `smilint` because of a syntax error, SMIv1 `TRAP-TYPE` macros, and a missing `MODULE-IDENTITY` description, so that file was not committed.
- Source: http://www3.nautel.com/pub/SNMP_MIBs/
- Source: https://www.nautel.com/content/user_files/2021/06/TTT-SNMP-slides-2021.pdf

## ServiceNow use

Classify VS and VX units with the transmitter-type OIDs after a walk confirms PEN 28142. Use the matching product MIB for the transmitter family.
