# Afar Communications

SNMP identification notes for ServiceNow Discovery. Every OID below is taken from the committed MIB or the cited source.

## Point-to-multipoint radios

- PEN: 23195, Afar Communications Inc.
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: `afarSerialNo` `1.3.6.1.4.1.23195.1.1.1`. The MIB says this is the low 24 bits of the MAC address.
- Firmware OID: not published in the sources checked. `afarMibRev` `1.3.6.1.4.1.23195.1.1.7` reports the MIB flavor, with the example `AFAR-PMP 01.01`.
- MAC OID: not published as a separate object. The serial object is derived from the MAC address.
- Other useful OIDs: `afarVoltage` `1.3.6.1.4.1.23195.1.1.2` in tenths of a volt; `afarTemperature` `1.3.6.1.4.1.23195.1.1.3` in tenths of a degree C; `afarActiveLinks` `.1.1.5`; link peer serial column `afarLinkPeer` `1.3.6.1.4.1.23195.1.2.1.3`; local RSSI column `afarLinkMyRssi` `.1.2.1.8`; link quality column `afarLinkQuality` `.1.2.1.15`.
- SNMP versions: firmware 7.40 release notes say the enterprise MIB was added for radio status and RF link monitoring. The notes do not name v1, v2c, or v3.
- Notes: The public file is `https://afar.net/download/afar-pmp.mib`, revision AFAR-PMP 01.00 dated 2021-04-23. Direct download from this host returned a captcha page. The same file was retrieved from the Internet Archive copy of that URL. The vendor file failed `smilint -l 3` because `MODULE-IDENTITY` was not the first declaration and `DisplayString` was not imported. The committed copy adds the `DisplayString` import from `SNMPv2-TC` and places `afarMIB` first, assigned as `{ enterprises 23195 1 }`. Object assignments are unchanged. After that change the module passed `smilint -l 3`, compiled with mibdump, and `snmptranslate` resolved `afarSerialNo` and `afarLinkMyRssi`. Radios named in the downloads page are AR-9010E, AR-9027E, AR-24010E, AR-24027, AR-24027E, and AR-24110E.
- Source: https://afar.net/download/afar-pmp.mib
- Source: http://www.afar.net/software/downloads/
- Source: http://www.afar.net/support/sw-release-notes/radio-pmp/

## ServiceNow use

Classify an Afar radio only after a walk confirms `1.3.6.1.4.1.23195`. Use `afarSerialNo` for the serial value, and use `afarTemperature` and the link table for health. Do not treat `afarMibRev` as the radio firmware version.
