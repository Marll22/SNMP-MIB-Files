# Avigilon

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## H4 and later cameras

- PEN: 46202
- sysObjectID: a LibreNMS device request proposes discovery on prefix `1.3.6.1.4.1.46202`. A live sysObjectID value was not published in the sources checked. A later LibreNMS comment says one camera returned the generic Linux sysObjectID.
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked. Firmware 5.34.0.36 release notes say improved MIB OIDs include model number.
- Serial OID: not published in the sources checked. The same release notes say improved OIDs include serial number.
- Firmware OID: not published in the sources checked. The same release notes say improved OIDs include version number.
- MAC OID: not published in the sources checked
- Other useful OIDs: a LibreNMS walk lists `tempSensorValue`, `bootCount`, `uptime`, `storageState`, and `memAvailable` from AVIGILON-CAMERA-MIB. Numeric OIDs for those names were not printed in the thread.
- SNMP versions: the camera web guide documents SNMP v2c and v3. Only one version can be enabled at a time.
- Notes: The camera guide says MIB files are on the Avigilon website. The fetched software-downloads table did not list a MIB. A public MIB file was not retrieved.
- Source: https://www.avigilon.com/fs/documents/avigilon-camera-web-interface-user-guide-en.pdf
- Source: https://community.librenms.org/t/support-for-avigilon-cameras/17345
- Source: https://docs.avigilon.com/bundle/camera-release-notes/page/avigilon-release-notes/h5a-multisensor.htm

## ServiceNow use

Enable SNMP on the camera before Discovery. Do not add a sysObjectID classifier until a walk records the value. Use standard ENTITY-MIB or IF-MIB only after a walk shows those objects are populated.
