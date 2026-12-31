# Eddystone Broadcast

SNMP identification notes for ServiceNow Discovery. Every OID below is taken from the public MIB text published on the Eddystone downloads page. The MIB files failed `smilint -l 3` and were not committed.

## iRMU E2106 and E2023-05 transmitter controller

- PEN: 35496, Interface Devices Ltd. The published `IDL-SMI` places Eddystone products under `idl-eddystone` `1.3.6.1.4.1.35496.3`.
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: iRMU `irmuType` `1.3.6.1.4.1.35496.3.1.1.1.6`. E2023 transmitter model column `E2023_TransmitterModel` `1.3.6.1.4.1.35496.3.2.1.2.7.1.7`.
- Serial OID: iRMU `irmuSerial` `1.3.6.1.4.1.35496.3.1.1.1.1`. E2023 `E2023_Serial` `1.3.6.1.4.1.35496.3.2.1.1.1`.
- Firmware OID: iRMU `irmuFirmware` `1.3.6.1.4.1.35496.3.1.1.1.5`. E2023 `E2023_Firmware` `1.3.6.1.4.1.35496.3.2.1.1.5`. Transmitter firmware column `E2023_TransmitterVersion` `1.3.6.1.4.1.35496.3.2.1.2.7.1.8`.
- MAC OID: not published in the sources checked
- Other useful OIDs: E2023 combiner temperature column `E2023_TransmitterTempLevel` `1.3.6.1.4.1.35496.3.2.1.2.7.1.12`. Forward power column is indexed in `OID/E/Eddystone Broadcast/OIDS.csv`.
- SNMP versions: the iRMU product page says the unit can send SNMP alerts. The MIB files are SMIv2. The pages checked do not name v1, v2c, or v3.
- Notes: The downloads page links `IDL-SMI.txt`, `IRMU-SMI.txt`, `IRMU-MIB.txt`, and `EDDYSTONE-E2023-MIB.txt`. Direct downloads of the product MIBs returned a captcha page. The same files were retrieved from the Internet Archive copies of those URLs. `IDL-SMI` failed `smilint -l 3` because revision dates are later than `LAST-UPDATED`. `IDL-IRMU-MIB` failed because `E2106` starts with an uppercase letter, revisions are out of order, and several objects have syntax errors. `EDDYSTONE-E2023-MIB` failed because identifiers start with an uppercase letter and contain underscores. The files were not committed. Identity assignments above were resolved from the published `::=` clauses and added as web-documented rows. The MIB headers say all rights reserved; that is a second reason not to commit the files after the syntax failures.
- Source: https://www.eddystone-broadcast.com/downloads/
- Source: https://www.eddystone-broadcast.com/wp-content/uploads/2020/05/IRMU-MIB.txt
- Source: https://www.eddystone-broadcast.com/wp-content/uploads/2015/10/EDDYSTONE-E2023-MIB.txt
- Source: https://www.eddystone-broadcast.com/wp-content/uploads/2020/05/IRMU-SMI.txt

## ServiceNow use

Confirm the device answers under `1.3.6.1.4.1.35496.3` before using these objects. Use `irmuSerial` and `irmuFirmware` for an iRMU, and `E2023_Serial` plus `E2023_TransmitterModel` for an E2023 controller. Do not classify the device from PEN 35496 alone, because that registration belongs to Interface Devices Ltd.
