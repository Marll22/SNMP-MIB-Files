# PBI

SNMP identification notes for ServiceNow Discovery. Every OID below is taken from the cited source or from a public MIB file.

## 4000P / 5000P and earlier MG modules

- PEN: 1070. IANA assigns 1070 to DMH Software. The repository PBI modules place `pbi` at that enterprise.
- Serial OID: `serialNumber` `1.3.6.1.4.1.1070.3.1.1.2`
- Firmware OID: `mcuVersion` `1.3.6.1.4.1.1070.3.1.1.4`
- MAC OID: `macAddress` `1.3.6.1.4.1.1070.3.1.1.5`
- Other useful OIDs: `unitName` `1.3.6.1.4.1.1070.3.1.1.1`; `fpgaVersion` `1.3.6.1.4.1.1070.3.1.1.3`
- Notes: The repository already stores `PBI-MAIN-MIB`, `PBI-MGSYSTEM-MIB`, `PBI-MGSIGNALCHARACTERISTICS-MIB`, and `PBI-4000P-5000P-MIB`. The public snr.systems 4000P, 5000P, 1400P, and 5100P archives contain those same module names.
- Source: repository files `P/PBI/*.mib`
- Source: https://snr.systems/site/data-files/PBI/SNMP%20MIBs/

## Later modulators and receivers under PEN 38295

- PEN: 38295, Pro Broadband Inc.
- Model OID: DMM2210P device label `dmm2210pSystemDeviceLabel` `1.3.6.1.4.1.38295.2210.4.1`
- Serial OID: DMM2210P `dmm2210pSystemSerialNumber` `1.3.6.1.4.1.38295.2210.4.2`. DMM1510P serial `1.3.6.1.4.1.38295.20.4.3`. DCH3200P serial `1.3.6.1.4.1.38295.3200.3.1.3`. DCP-3000 serial `dcp3000SystemSN` `1.3.6.1.4.1.38295.10.3.1`.
- Firmware OID: DMM2210P main version `dmm2210pSystemMainVersion` `1.3.6.1.4.1.38295.2210.4.3.4`. DCP-3000 firmware `dcp3000SystemFirmwareVersion` `1.3.6.1.4.1.38295.10.3.2.6`.
- MAC OID: the DMM2210P MIB defines `dmm2210pNetworkLocalSettingMACAddress`. The numeric assignment is in `OID/P/PBI/OIDS.csv`.
- Notes: The public directory `https://snr.systems/site/data-files/PBI/SNMP%20MIBs/` lists product archives and raw MIB files, including DMM2210P, DCP3000MF, C01ASI, DXP3800D, DXP8000D, DMM1510P, DMM1701, DMM1710, DMM2200P, DMM2400D, DCH3100P, and DCH3200P. The software directory also publishes `dcp3000_mibs.zip`, which adds `PBI-C01MOD-MAIN-MIB`, `PBI-D01S2-MAIN-MIB`, `PBI-D01T2-MAIN-MIB`, and `PBI-P01CI-MAIN-MIB`. Those modules failed `smilint -l 3` for reasons that include `MODULE-IDENTITY` order, missing imports, underscore identifiers, and syntax errors. They were not committed. Resolved assignments were added to `OID/P/PBI/OIDS.csv` as web-documented rows. The raw `PBI_C01ASI_MAIN_MIB_v1_1.mib` file was checked again. It has no `MODULE-IDENTITY` clause and imports slot nodes from `PBI-DCP3000MF-MAIN-MIB`. It failed `smilint -l 3` and was not committed. Its slot objects, including `module1C01ASI` at `1.3.6.1.4.1.38295.10.5.5` and `module6C01ASISystemSN` at `1.3.6.1.4.1.38295.10.10.5.2.6`, were added to the PBI OID index.
- Source: https://snr.systems/site/data-files/PBI/SNMP%20MIBs/
- Source: https://snr.systems/site/data-files/PBI/Software/DCP-3000/MIB%20files/dcp3000_mibs.zip
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## ServiceNow use

Use PEN 1070 objects for the older MG modules already indexed from committed MIBs. Use PEN 38295 serial and version objects for the later product MIBs only after a walk confirms the device answers on that enterprise.

## DCH-4000P

- Serial OID: `serialNumber` `1.3.6.1.4.1.1070.3.1.1.2`
- Model OID: `deviceType` `1.3.6.1.4.1.1070.3.1.1.13`, where the stored MIB says `4000p = 4444`
- Notes: iControl plug-in `IC-SNMP-240`. The checked DCH-4000P manual pages do not print a community default. See `DM240XR-DCH4000P-BNP-followups.md`.
