# Marshall, Lumens, PTZOptics, and Vaddio

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## Marshall Electronics IP cameras and encoders

- PEN: not found in the IANA enterprise file checked
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: not published in the sources checked
- SNMP versions: VS-104-3GSDI, VS-7300, and VS-541 manuals say SNMP is compatible with SNMPv1 and SNMPv2c
- Notes: Those manuals document listen port 161, trap destination port 162, and that SNMP is unused when the port is 0. They do not publish a private MIB or default community.
- Source: https://marshall-usa.com/pdf/VS-104-3GSDI_v1.0_KM_03-29-16.pdf
- Source: https://marshall-usa.com/pdf/VS-7300_v1.0_KM_05-13-16.pdf

## Lumens PTZ cameras

- PEN: not confirmed in this pass
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: not published in the sources checked
- SNMP versions: not published in the sources checked
- Notes: Lumens download pages list HTTP, VISCA, and CGI command sets. The VC-A71P and VC-TR40 manuals checked do not document SNMP or a MIB.
- Source: https://www.mylumens.com/en/Downloads/4/technical-resource
- Source: https://www.mylumens.com/Download/VC-A71P_A71PN-User_Manual-English-2024-0422.pdf

## PTZOptics cameras

- PEN: not confirmed in this pass
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: the web UI device page displays the MAC address. It does not publish an SNMP MAC OID.
- Other useful OIDs: not published in the sources checked
- SNMP versions: not published in the sources checked
- Notes: PTZOptics documentation checked here covers HTTP, VISCA over IP on UDP 52381, and TCP 5678. It does not document SNMP.
- Source: https://docs.ptzoptics.com/docs/cameras/using-the-web-ui/device/

## Vaddio cameras

- PEN: not confirmed in this pass. Legrand is IANA 7239, but no source checked said Vaddio cameras use that PEN.
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: not published in the sources checked
- SNMP versions: not published in the sources checked
- Notes: The Vaddio HE120 manual documents an SNMP screen for community, system name, location, and contact. It says the community name must be entered and does not publish a MIB or numeric OIDs. No public Vaddio MIB was found.
- Source: https://www.manualsdir.com/manuals/459403/vaddio-he120-operating-instructions.html?page=80

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.
