# Middle Atlantic

SNMP identification notes for ServiceNow Discovery. Values below are taken from the cited sources.

## Premium+ RackLink PDUs

- PEN: 28679
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: pduModel `1.3.6.1.4.1.28679.18.3.2.1.1.3`
- Serial OID: pduSerialNumber `1.3.6.1.4.1.28679.18.3.2.1.1.4`
- Firmware OID: boardFirmwareVersion `1.3.6.1.4.1.28679.18.3.2.3.1.6`
- MAC OID: not published in the sources checked
- Other useful OIDs: the PDU2-MIB tree is rooted at `1.3.6.1.4.1.28679.18`. Outlet, inlet, sensor, and circuit objects are indexed in `OID/M/Middle Atlantic/OIDS.csv`.
- SNMP versions: the Premium+ RackLink manual documents SNMP v1/v2c and v3
- Notes: Read-only SNMP v1/v2c is enabled by default. The manual names the default read community `public` and says the write community is usually `private`. The MIB can be downloaded from the PDU web interface. A public copy hosted at https://raw.githubusercontent.com/gotshaykes/Legrand-AV-MIBs/main/PDU2-MIB.txt uses MODULE-IDENTITY `middleatlanticproducts` and revision 2020-07-22. That file passed smilint level 3, compiled with pysmi, and snmptranslate resolved pduSerialNumber. It is stored as `M/Middle Atlantic/PDU2-MIB.mib`. This module name matches the Raritan PDU2-MIB already in the repository, but the enterprise number and object tree are different. Newer Legrand PDUs also publish a Raritan-platform PDU2 MIB under PEN 13742; that file was not substituted for the Middle Atlantic module.
- Source: https://res.cloudinary.com/avd/image/upload/v133577172/Resources/Middle%20Atlantic/Power/User%20manual/I-00826.pdf
- Source: https://raw.githubusercontent.com/gotshaykes/Legrand-AV-MIBs/main/PDU2-MIB.txt
- Source: https://community.librenms.org/t/middle-atlantic-rlnk-p415-pdu/22641

## ServiceNow use

Classify these PDUs with the private model and serial columns after a walk confirms PEN 28679. Do not reuse the Raritan PEN 13742 classifier for a Middle Atlantic unit that answers on 28679.
