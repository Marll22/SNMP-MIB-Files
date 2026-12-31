# Sony

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## Professional projectors with SNMP service

- PEN: 122
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: Sony protocol manual says SNMP is supported and IPv6 is not. The public manual does not list private OIDs. Domotz lists SONY-PROJECTOR-MIB and SONY-PRO-MIB, but those files were not found in LibreNMS, hsnodgrass, or the repository. The existing S/Sony/SONY-MIB.mib is the generic Sony enterprise MIB, not a projector MIB.
- SNMP versions: not published in the sources checked
- Notes: Sony help guide for VPL-XW series says the factory community name is public and SNMP must be started in Advanced Settings.
- Source: https://helpguide.sony.net/vpl/xw8100/v1/en/contents/TP1001689514.html

## SNC network cameras

- PEN: 122
- sysObjectID: `1.3.6.1.4.1.122.8501`
- sysDescr pattern: CGI inquiry returns the model name. The SNC-CS3 example is `SONY Network Camera SNC-CS3`.
- Notes: The camera manuals say MIB-2 objects can be read and that coldStart and authentication-failure traps are supported. Default read community is `public`. A private camera MIB is obtained from a Sony sales office.
- Source: https://www.sony.com/electronics/support/res/manuals/4199/b3745793957606ad9e40e6e3f18ad27f/41992701M.pdf

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.
