# Infinet

SNMP identification notes for ServiceNow Discovery. Every OID below is taken from a MIB already stored in this repository or from the newly committed Octopus modules.

## WANFleX radios

- PEN: 3942. IANA assigns 3942 to Infinet LLC (formerly Aqua Project Group).
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: `sysModel` `1.3.6.1.4.1.3942.1.1.3.15`. The stored MIB says this is the PN field from the license.
- Serial OID: `sysSerialNumber` `1.3.6.1.4.1.3942.1.1.3.9`
- Firmware OID: `sysSoftwareVersion` `1.3.6.1.4.1.3942.1.1.3.14`. `sysFirmwareID` is `1.3.6.1.4.1.3942.1.1.3.16`.
- MAC OID: not published in the sources checked
- Other useful OIDs: `sysTemperature` `1.3.6.1.4.1.3942.1.1.3.7`
- Notes: The repository already stores the WANFleX modules under `I/Infinet/`, including `INFINET-MIB`, `AQUASYSTEM-MIB`, `AQUARADIO-MIB`, and the XG modules. The vendor FTP directory `https://ftp.infinet.ru/pub/Firmware/MIBS/` lists later copies, including `AQUASYSTEM-MIB` last updated `202610270837Z`, and two Octopus modules that were not stored. PR #14 already changes the stored Infinet MIB paths, so those stored files were left unchanged.
- Source: repository files `I/Infinet/*.mib`
- Source: https://ftp.infinet.ru/pub/Firmware/MIBS/

## Octopus

- PEN: 3942
- Model OID: not published as a product-name scalar in the Octopus modules checked. `octDeviceType` `1.3.6.1.4.1.3942.5.1.1.3` is `ptp(0)` or `ptmp(1)`. `octDeviceRole` `.1.1.4` is `bsu(0)` or `su(1)`.
- Serial OID: the local serial is not a scalar in the Octopus radio module. Peer serial is the link-table index `octPeerSerial` `1.3.6.1.4.1.3942.5.1.2.1.1.1`.
- Firmware OID: not published in the Octopus modules checked. Use the WANFleX `sysSoftwareVersion` object when the unit answers on that tree.
- Other useful OIDs: `octTemperature` `1.3.6.1.4.1.3942.5.1.1.5`; `octLinkState` column `1.3.6.1.4.1.3942.5.1.2.1.1.2`; root `octopus` `1.3.6.1.4.1.3942.5`.
- Notes: `INFINET-OCTOPUS-MIB` last updated `202003200700Z` and `INFINET-OCTOPUS-RADIO-MIB` last updated `202202030752Z` were downloaded from the vendor FTP directory. Both passed `smilint -l 3` with the stored `INFINET-MIB` on the search path, compiled with mibdump, and resolved with `snmptranslate`. The vendor `INFINET-OCTOPUS-MIB` imports `infinet` twice; the committed copy is otherwise unchanged. PR #14 does not contain these two module names.
- Source: https://ftp.infinet.ru/pub/Firmware/MIBS/INFINET-OCTOPUS-MIB.my
- Source: https://ftp.infinet.ru/pub/Firmware/MIBS/INFINET-OCTOPUS-RADIO-MIB.my

## ServiceNow use

For WANFleX units, use `sysModel`, `sysSerialNumber`, and `sysSoftwareVersion` after confirming the device answers under `1.3.6.1.4.1.3942.1.1.3`. For Octopus, confirm `octRadio` at `1.3.6.1.4.1.3942.5.1` and use `octDeviceType`, `octDeviceRole`, and `octTemperature`. Do not invent a local Octopus serial OID.
