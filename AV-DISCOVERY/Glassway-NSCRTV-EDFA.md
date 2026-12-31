# Glass Way and NSCRTV optical amplifiers

SNMP identification notes for ServiceNow Discovery. The NSCRTV MIB files were already stored under `N/NSCRTV` before this search.

## Glass Way WDM EYDFA

- PEN: Glass Way devices in LibreNMS use the NSCRTV tree, PEN 17409, assigned to the National Standardization Committee of Radio and Television
- sysObjectID: LibreNMS detection for Glass Way EYDFA matches `1.3.6.1.4.1.17409.1.11`
- Model OID: `commonDeviceModelNumber` `1.3.6.1.4.1.17409.1.3.3.2.2.1.4`, instance `.1`
- Serial OID: `commonDeviceSerialNumber` `1.3.6.1.4.1.17409.1.3.3.2.2.1.5`, instance `.1`
- Firmware OID: LibreNMS reads `commonDeviceVendorInfo` `1.3.6.1.4.1.17409.1.3.3.2.2.1.6`, instance `.1`
- Other useful OIDs: output optical power `oaOutputOpticalPower` `1.3.6.1.4.1.17409.1.11.2`, input optical power `oaInputOpticalPower` `.1.11.3`, pump temperature `oaPumpTemp` `.1.11.4.1.4`
- Notes: Repository already stores `NSCRTV-HFCEMS-OPTICALAMPLIFIER-MIB` and `OID/N/NSCRTV/OIDS.csv`. No Glass Way private MIB was found. No MIB file was added.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/gw-eydfa.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/gw-eydfa.yaml

## Generic NSCRTV EDFA

- sysObjectID: LibreNMS detection matches `1.3.6.1.4.1.17409.1` and excludes `.1.3.6.1.4.1.17409.1.11`
- Model OID: `commonDeviceModelNumber` instance `.1`
- Serial OID: `commonDeviceSerialNumber` instance `.1`
- Notes: The generic EDFA definition uses the same NSCRTV common device table. HFC serial `commonNESerialNumber` `1.3.6.1.4.1.17409.1.3.1.4` remains the object used on optical-transmitter walks.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/edfa.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/edfa.yaml

## ServiceNow use

Classify Glass Way EYDFA on sysObjectID `1.3.6.1.4.1.17409.1.11`. Classify other NSCRTV EDFA units on prefix `1.3.6.1.4.1.17409.1` after excluding that Glass Way value. Read model and serial from the common device table instance 1.
