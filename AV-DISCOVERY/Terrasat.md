# Terrasat

SNMP identification notes for ServiceNow Discovery. Numeric OIDs for committed modules were confirmed with `snmptranslate` or `smidump`. IBUC and RX identity OIDs are taken from the MIB text inside the public firmware archives.

## IBUC, PAA, and RX 1+1

- PEN: 21369, Terrasat Communications, Inc.
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: IBUC `ibucModelNumber` `1.3.6.1.4.1.21369.1.3.1.1`. PAA side A `paaModelNumberA` `1.3.6.1.4.1.21369.7.1.1`. RX `rx1plus1ModelNumber` `1.3.6.1.4.1.21369.2.3.1.1`.
- Serial OID: IBUC `ibucSerialNumber` `1.3.6.1.4.1.21369.1.3.1.2`. PAA side A `paaSerialNumberA` `1.3.6.1.4.1.21369.7.1.3`. RX `rx1plus1SerialNumber` `1.3.6.1.4.1.21369.2.3.1.2`.
- Firmware OID: IBUC `ibucFirmwareVersion` `1.3.6.1.4.1.21369.1.3.1.3`. PAA side A `paaFirmwareVersionA` `1.3.6.1.4.1.21369.7.1.5`. RX `rx1plus1FirmwareVersion` `1.3.6.1.4.1.21369.2.3.1.3`.
- MAC OID: not published in the sources checked. TXI firmware notes say the controller MAC address is displayed on the web pages.
- Other useful OIDs: PAA side B model, serial, and firmware are `.7.1.2`, `.7.1.4`, and `.7.1.6`.
- SNMP versions: legacy IBUC manual says SNMP version 1, port 161, traps port 162. Default communities named in that manual are read `public`, write `private`, and trap `trap`. Later firmware notes say SNMP v2c and SNMPv3.
- Notes: Public firmware archives on `https://terrasatinc.com/resources/firmware-updates/` contain a `MIB/` directory. `TERRASAT-SMI-MIB`, `TERRASAT-TC-MIB`, and `TERRASAT-PAA-MIB` passed `smilint -l 3` and compiled with mibdump, and were committed under `T/Terrasat/`. `TERRASAT-IBUC-MIB` failed `smilint` because `sysName` is imported from `RFC1213-MIB`, a revision is newer than `LAST-UPDATED`, and several object labels are unknown. `TERRASAT-RX1PLUS1-MIB` failed because `sysName` is imported from `RFC1213-MIB`. Those two files were not committed. Their identity OIDs are indexed from the MIB text. The IBUC MIB file itself prints the numeric OIDs in comments. Default web IP in the IBUC G manual is `192.168.1.21`.
- Source: https://terrasatinc.com/FirmwareUpgrades/IBUC_TE80andTE90_fwUpgradeV5_62.zip
- Source: https://terrasatinc.com/FirmwareUpgrades/IBUC_TEBD_PhaseCombined_fwUpgradeV0_05.zip
- Source: https://terrasatinc.com/FirmwareUpgrades/ReceiveRedundant_RxR_TERX_fwUpgradeV1_09.zip
- Source: https://terrasatinc.com/wp-content/uploads/2019/12/IBUC-G-Manual.pdf

## ServiceNow use

Classify a Terrasat IBUC only after a walk confirms `1.3.6.1.4.1.21369`. Use the serial and firmware OIDs for the matching product branch: `.1` for IBUC, `.2` for RX 1+1, and `.7` for PAA.
