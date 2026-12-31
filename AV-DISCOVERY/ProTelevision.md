# ProTelevision

SNMP identification notes for ServiceNow Discovery. Every OID below is taken from the ProTelevision MIBs or the cited source. The `PT-MIB` root is tracked on pull request #14.

## PT3080 DVB-T/H modulator

- PEN: 18086, ProTelevision Technologies A/S
- sysObjectID: LibreNMS detection matches `.1.3.6.1.4.1.18086.8` and labels the device `DVB-T Transmitter`.
- sysDescr pattern: LibreNMS detection text is `DVB-T Transmitter`. A device-specific sysDescr string was not published in the sources checked.
- Model OID: `pt3080SystemInstrumentType` `1.3.6.1.4.1.18086.3080.1.2`. The MIB describes this as the product type designation. LibreNMS maps the same object as hardware.
- Serial OID: `pt3080SystemInstrumentKU` `1.3.6.1.4.1.18086.3080.1.1`. The MIB describes this as the instrument serial number.
- Firmware OID: `pt3080SystemInstrumentSWRev` `1.3.6.1.4.1.18086.3080.1.3`. The MIB describes this as the software revision currently running.
- MAC OID: not published in the sources checked
- Other useful OIDs: input TS primary status `1.3.6.1.4.1.18086.3080.3.36`, output mode `1.3.6.1.4.1.18086.3080.4.1`, GPS 1PPS status `1.3.6.1.4.1.18086.3080.7.1`. Full index is `OID/P/ProTelevision/OIDS.csv`.
- SNMP versions: the PT3000 product manual says traps use SNMPv2. The same manual says the SNMP port defaults to 161.
- Default community/notes: the PT3000 manual lists default communities read-only `public`, read-write `private`, and trap `private`. The MIB can be downloaded from the device SNMP menu. Up to five trap destinations can be configured.
- Notes: The repository already stored `P/ProTelevision/PT3080-MIB.mib`, which imports `pt` from `PT-MIB`. The previous OID index resolved that import against Ericsson `E/Ericsson/PT-MIB.mib` and placed PT3080 objects under `1.3.6.1.4.1.193.223.2`. The ProTelevision root module `PT-MIB`, last updated 2014-08-08, is tracked on pull request #14 as `P/ProTelevision/PT-MIB.mib`. It passed `smilint -l 3` and compiled with pysmi. With that root present, pysmi placed `pt3080SystemInstrumentKU` at `1.3.6.1.4.1.18086.3080.1.1`. `snmptranslate` did not resolve PT3080 names because the module references missing `PT2080-MIB` and undefined object `pt3080ChannelFiltersSelect`. The PT3080 file was already in the repository and was left unchanged. Load the ProTelevision `PT-MIB` ahead of the Ericsson `PT-MIB`, because both modules use the name `PT-MIB`.
- Source: https://github.com/librenms/librenms/tree/master/mibs/protelevision
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/protelevision-t1.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/protelevision-t1.yaml
- Source: https://tera.pro/wp-content/uploads/2022/09/PT_3000_Product_Manual_V_1.0.3-1.pdf
- Source: `P/ProTelevision/PT-MIB.mib`
- Source: `P/ProTelevision/PT3080-MIB.mib`

## ServiceNow use

Classify from sysObjectID `1.3.6.1.4.1.18086.8` when that value is returned. Then read model, serial, and firmware from the PT3080 identity objects. Do not use the Ericsson `PT-MIB` root when resolving ProTelevision names.
