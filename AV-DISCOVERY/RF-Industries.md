# RF Industries

SNMP identification notes for ServiceNow Discovery. Every OID below is taken from the cited source or from a downloaded MIB that was compiled and then left uncommitted.

## Antenna System Monitor

- PEN: 32327
- Notes: ASM firmware baseline 2.85 and later supports SNMPv1 and SNMPv2c. Published files are `RF-INDUSTRIES-MIB.txt` and `RFI-AXM-ALARM-MIB.txt`. The alarm MIB download was not retrieved in this pass. Bulletin trap objects remain `axmAlarmCustName` `1.3.6.1.4.1.32327.2.2.2.1.2.1`, `axmAlarmSiteName` `.1.2.2`, and `axmAlarmType` `.1.2.3`.
- Source: https://www.rfiamericas.com/wp-content/uploads/2017/11/Service-Bulletin-ASM-SNMP.pdf

## Site Vantage

- PEN: 32327
- Firmware OID: `swVersion` `1.3.6.1.4.1.32327.2.2.4.1.3.1.2`
- Serial OID: SAM expansion serial `expModuleSamSerialNum` `1.3.6.1.4.1.32327.2.2.4.1.1.12.1.1.2`. No chassis serial object was found.
- SNMP versions: v1, v2c, and v3
- Notes: `RFI-SV-MIB` revision 1.1 dated 26 August 2025 compiled with mibdump after the root module was available. The root module redefines standard system objects, so the MIB files were not committed. Community strings are configured per destination. The manual does not print a factory community. Default ETH1 address is `192.168.1.200`.
- Source: https://www.rfiamericas.com/wp-content/uploads/2025/11/RFI-SV-MIB.txt
- Source: https://www.rfiamericas.com/wp-content/uploads/2026/01/SiteVantage-Users-Manual-V1.2.pdf

## RMC and TTA

- PEN: 32327
- Model OID: `rmcAlarmModel` `1.3.6.1.4.1.32327.2.2.3.1.2.9`
- SNMP versions: SNMPv2c
- Notes: The RMC SNMP bulletin prints the alarm varbind OIDs. The `RFI-RMC-ALARM-MIB` file was not retrieved.
- Source: https://www.rfiamericas.com/wp-content/uploads/2018/01/Service-Bulletin-RMC-SNMP.pdf

## ServiceNow use

Classify these products from PEN 32327 together with the product subtree: ASM `1.3.6.1.4.1.32327.2.2.2`, RMC `1.3.6.1.4.1.32327.2.2.3`, and Site Vantage `1.3.6.1.4.1.32327.2.2.4`. Read Site Vantage `swVersion` after that subtree answers. Do not treat the SAM serial as the chassis serial.
