# MOBOTIX

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## MOBOTIX cameras

- PEN: 21701
- sysObjectID: not published in the sources checked
- sysDescr pattern: the camera software manual says that if sysDescr is left empty, the camera sets it to the model name, for example `S16`
- Model OID: `1.3.6.1.4.1.21701.2.1.1.0` (`cameraModel` in the Zabbix template)
- Serial OID: `1.3.6.1.4.1.21701.2.1.2.0` (`cameraSerialNumber`)
- Firmware OID: `1.3.6.1.4.1.21701.2.4.1.1.0` (`softwareVersion`)
- MAC OID: not published in the sources checked
- Other useful OIDs: camera name `1.3.6.1.4.1.21701.2.1.3.0`; uptime `.2.7.1.2.0`; flash wear `.2.3.5.0`. The existing index is `OID/M/Mobotix/OIDS.csv`.
- SNMP versions: the manual says the agent can use SNMPv2c or SNMPv3, and that SNMP is read-only
- Notes: The MOBOTIX MIB is downloaded from the camera SNMP Configuration dialog when the agent is active. A public MIB file was not retrieved. The manual says to use the MIB that matches the camera software.
- Source: https://www.mobotix.com/sites/default/files/2020-01/mx_RM_CameraSoftwareManual_en_200131.pdf
- Source: https://github.com/zabbix/community-templates/blob/main/Network_Appliances/template_mobotix_security_camera/5.4/template_mobotix_security_camera.yaml

## ServiceNow use

Enable the SNMP agent before Discovery. Classify with sysDescr model text or the model OID after a walk confirms the instance. Use the serial and software OIDs from the Zabbix template.
