# JBL DSi 2.0

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## DSi 2.0 cinema amplifiers

- PEN: 47645 (`Harman Intl.`)
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: `1.3.6.1.4.1.47645.3.1.1.1.3` (`serialNumber`)
- Firmware OID: `1.3.6.1.4.1.47645.3.1.1.1.2` (`firmware`)
- MAC OID: not published in the sources checked
- Other useful OIDs: device name `.1.1`; AC input voltage `.1.4`; power-supply temperature `.1.5`; channel temperature `.1.6`; input meters `.1.7`; output meters `.1.8`; network info `.1.9`; fault info `.1.10`; Dante/AES info `.1.11`; measured impedance `.1.12`; impedance tester state `.1.13`; load impedance status `.1.14`. Trap `trapNote` is `1.3.6.1.4.1.47645.3.1.1.2.0.1` and carries `trapMessage` `.2.2.2`.
- SNMP versions: the SNMP test instructions say the amplifier supports SNMP polling and traps, and the SnmpB example enables SNMP v1 and v2.
- Notes: Official package `DSi2_Update_4_24_20.7z` contains `JBL DSi2.mib`. The vendor file imported `MODULE-IDENTITY` and `OBJECT-TYPE` from `SNMP-FRAMEWORK-MIB`. Those macros were imported from `SNMPv2-SMI`, and `NOTIFICATION-TYPE` was added, so the module passes `smilint -l 3`, pysmi, and snmptranslate. Test instructions use SNMPv2c community `private` as the example read community. Trap host is set with Telnet on TCP 19272 using `settrapip`. Crown also markets the DSi 2.0 series. Crown PEN 4326 is a separate IANA registration and is not the enterprise used by this MIB.
- Source: https://adn.harmanpro.com/softwares/wares/1828_1588794204/DSi2_Update_4_24_20.7z
- Source: https://jblpro.com/en-US/softwares/dsi2-0-firmware-v1-1-12-8
- Source: https://jblpro.com/en-US/products/dsi-2-0-series

## ServiceNow use

Classify DSi 2.0 amplifiers from a walk of `1.3.6.1.4.1.47645.3.1.1.1` after SNMP responds. Use `serialNumber` and `firmware` for inventory. Do not classify these amplifiers from Crown PEN 4326 alone.
