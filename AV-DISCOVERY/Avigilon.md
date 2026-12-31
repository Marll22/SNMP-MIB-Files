# Avigilon

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## H4 and later cameras

- PEN: 46202
- sysObjectID: a LibreNMS device request proposes discovery on prefix `1.3.6.1.4.1.46202`. A live sysObjectID value was not published in the sources checked. A later LibreNMS comment says one camera returned the generic Linux sysObjectID.
- sysDescr pattern: not published in the sources checked
- Model OID: not present in `AVIGILON-CAMERA-MIB` revision 2016-11-22. Firmware 5.34 release notes say later MIBs add model number. The numeric OID for that later object was not published in the sources checked.
- Serial OID: not present in the 2016 camera MIB. Firmware 5.34 release notes say later MIBs add serial number. The numeric OID was not published.
- Firmware OID: not present in the 2016 camera MIB. Firmware 5.34 release notes say later MIBs add version number. The numeric OID was not published.
- MAC OID: not published in the sources checked
- Other useful OIDs: `bootCount` `1.3.6.1.4.1.46202.1.1.1.2`; `uptime` `.1.1.1.3`; `storageState` `.1.1.1.5`; `memAvailable` `.1.1.1.6`; `tempSensorValue` `.1.1.1.1.1.4`. Full list is in `OID/A/Avigilon/OIDS.csv`.
- SNMP versions: the camera web guide documents SNMP v2c and v3. Only one version can be enabled at a time.
- Notes: The official software-downloads page lists per-model MIB zips, including H6A/H6X 5.66.0.44. The download endpoint redirected to a Motorola Solutions login, and the CDN URL returned HTTP 403 without a signed key. The committed modules are the public LibreNMS pull-request copies of `AVIGILON-ROOT-MIB` and `AVIGILON-CAMERA-MIB`. Both passed `smilint -l 3`, mibdump, and `snmptranslate`. Those copies match the 2016 camera MIB and do not contain the later identity objects.
- Source: https://www.avigilon.com/software-downloads
- Source: https://github.com/librenms/librenms/pull/17723
- Source: https://community.librenms.org/t/support-for-avigilon-cameras/17345
- Source: https://docs.avigilon.com/bundle/camera-release-notes/page/avigilon-release-notes/h6a-fisheye.htm
- Source: A/Avigilon/AVIGILON-CAMERA-MIB.mib

## ServiceNow use

Enable SNMP on the camera before Discovery. Do not add a sysObjectID classifier until a walk records the value. Use `bootCount`, `uptime`, and temperature only after a walk confirms the `1.3.6.1.4.1.46202` tree. Do not invent model, serial, or firmware OIDs for firmware 5.34 and later until a walk or the matching MIB prints them.
