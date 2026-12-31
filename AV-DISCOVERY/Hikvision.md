# Hikvision

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## Cameras, NVRs, and DVRs

- PEN: 39165 for HIK-DEVICE-MIB. Older HIKVISION-MIB uses 50001. IANA assigns 50001 to Scildon.
- sysObjectID: BMC Helix lists `1.3.6.1.4.1.50001` for a Hikvision video device. An Observium walk of an NVR shows sysObjectID `.1.3.6.1.4.1.50001`. A ServiceNow community post says some cameras return no sysObjectID.
- sysDescr pattern: Observium and LibreNMS walks show `Hikvision company products`
- Model OID: `1.3.6.1.4.1.39165.1.1` (`deviceType`). LibreNMS test data returns `DS-2CD2185FWD-I`.
- Serial OID: not published as a dedicated serial object in HIK-DEVICE-MIB. Older HIKVISION-MIB has `hikEntityIndex`.
- Firmware OID: `1.3.6.1.4.1.39165.1.3` (`softwVersion`)
- MAC OID: `1.3.6.1.4.1.39165.1.4` (`macAddr`)
- Other useful OIDs: manufacturer `1.3.6.1.4.1.39165.1.6`. `hikEntityType` `1.3.6.1.4.1.50001.1.100` values are DVR(1), NVR(2), IPC(3).
- SNMP versions: not published in the sources checked
- Notes: The repository already contains `H/Hikvision/HIK-DEVICE-MIB.mib` and `H/Hikvision/HIKVISION-MIB.mib`. `smilint -l 3` reports that HIK-DEVICE-MIB is missing a MODULE-IDENTITY clause. LibreNMS comments say some cameras have incomplete standard MIB support.
- Source: https://docs.helixops.ai/bin/IT-Operations-Management/Discovery/BMC-Discovery/Configipedia/What-you-can-discover/Supported-SNMP-devices/Hikvision-1/
- Source: https://www.servicenow.com/community/developer-forum/snmp-discovery-no-sysobjectid/td-p/2372583
- Source: H/Hikvision/HIK-DEVICE-MIB.mib

## ServiceNow use

Do not rely on sysObjectID alone. Some cameras omit it. If a walk returns `1.3.6.1.4.1.39165.1.1`, use that object as the model. Treat sysObjectID `1.3.6.1.4.1.50001` as a Hikvision hint only after sysDescr or the private tree confirms the vendor, because IANA assigns 50001 to Scildon.
