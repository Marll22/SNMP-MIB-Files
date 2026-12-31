# Cross Technologies

SNMP identification notes for ServiceNow Discovery. Numeric OIDs below come from committed MIB files that passed `smilint -l 3` and compiled with mibdump.

## Upconverters, downconverters, and redundancy switches

- PEN: 31210, Cross Technologies, Inc.
- sysObjectID: not published as a single recorded value. Each product MIB registers its own module under `1.3.6.1.4.1.31210`.
- sysDescr pattern: not published in the sources checked
- Model OID: example `modelDescription1582x225` `1.3.6.1.4.1.31210.114.1.1`. Other committed modules publish a model-description scalar under their own product node. 35 of the 82 committed modules use a name beginning with `modelDescription`.
- Serial OID: not published in the modules checked
- Firmware OID: not published in the modules checked
- MAC OID: not published in the modules checked
- Other useful OIDs: product-specific switch position, alarm, frequency, and mute objects are in `OID/C/Cross Technologies/OIDS.csv`.
- SNMP versions: product manuals describe SNMP option W18. Community strings are set over Telnet port 9999. A July 2024 2015-0925-316 manual says to contact Cross for the MIB when the public list does not include that model.
- Notes: The public page `https://www.crosstechnologies.com/mibs` lists product MIB files under `/sites/default/files/mibs/`. 185 files downloaded. 82 passed `smilint -l 3` and mibdump and were committed under `C/Cross Technologies/`. 103 downloaded files failed `smilint` and were not committed. 21 listed filenames returned HTTP 404 or 406 and were not retrieved. Eight module names are shared by two product files; both files were kept because the published contents differ. Some product numbers are reused across modules. For example, both `model2016-25EX1004` and `model2083-1919-02` are registered at `1.3.6.1.4.1.31210.106`. Classify from the model-description string, not from the product number alone. `snmptranslate` resolved `modelDescription1582x225` to `1.3.6.1.4.1.31210.114.1.1`.
- Source: https://www.crosstechnologies.com/mibs
- Source: https://www.crosstechnologies.com/sites/default/files/mibs/cross1582-225.mib

## ServiceNow use

Classify a Cross Technologies unit only after a walk confirms `1.3.6.1.4.1.31210`. Use the model-description scalar for the matching product module. Do not expect a shared serial or firmware OID across these product MIBs.
