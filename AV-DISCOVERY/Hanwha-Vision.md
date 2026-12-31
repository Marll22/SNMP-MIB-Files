# Hanwha Vision

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## Wisenet cameras, encoders, NVRs, and DVRs

- PEN: 36849
- sysObjectID: the SNMP MIB Guide walk of camera XNZ-6320 shows sysObjectID `1.3.6.1.4.1.36849.1.9`
- sysDescr pattern: the same walk shows sysDescr `Hanwha WiseNet IP Camera`
- Model OID: `1.3.6.1.4.1.36849.1.9.1` (`modelName`)
- Serial OID: `1.3.6.1.4.1.36849.1.9.2.1.9` (`serialNumber`)
- Firmware OID: `1.3.6.1.4.1.36849.1.9.2.1.1` (`fwVersionInfo`)
- MAC OID: `1.3.6.1.4.1.36849.1.9.2.3.1.1` (`macAddress01`)
- Other useful OIDs: older camera firmware uses model-specific product codes under `1.3.6.1.4.1.36849.1.2`. The product ID note says DVR model name is `36849.1.1.1` and NVR model name is `36849.1.3.1`. Full indexes are in `OID/H/Hanwha Vision/OIDS.csv`.
- SNMP versions: the MIB guide documents SNMP v1, v2c, and v3
- Notes: Guide examples use read community `public` and write community `write`. Public file `HANWHA-TECHWIN-MIB-VER22.txt`, LAST-UPDATED 2019-01-24, passed `smilint -l 3`, compiled with mibdump, and resolved with `snmptranslate`. It is stored as `H/Hanwha Vision/HANWHA-TECHWIN-MIB-VER22.mib`. Public `HANWHA-ENCODER-MIB`, `HANWHA-NVR-MIB`, and `HANWHA-DVR-MIB` texts failed `smilint` because descriptors start with an uppercase letter, so those files were not committed. Their numeric OIDs are indexed as web-documented rows. The network camera MIB named by Domotz as `HANWHA-NWC-MIB` was not found at the same public upload path.
- Source: https://upload.hanwhavision.com/hanwha-global/wp-content/uploads/2021/09/HANWHA-TECHWIN-MIB-VER22.txt
- Source: https://upload.hanwhavision.com/hanwha-global/wp-content/uploads/2021/09/Hanwha-Vision_SNMP_MIB_Guide_EN.pdf
- Source: https://upload.hanwhavision.com/hanwha-global/wp-content/uploads/2021/09/HTW_SNMP_Product_ID_en_181101.pdf

## ServiceNow use

Add a Discovery Definition SNMP System OID row for `1.3.6.1.4.1.36849.1.9` when a walk confirms that value. Use model, serial, firmware, and MAC OIDs above. Older cameras may answer on the nwCam branch instead of the products branch.
