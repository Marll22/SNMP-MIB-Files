# SatService and Novella SatCom

SNMP identification notes for ServiceNow Discovery.

## SatService IO-FEP

- PEN: 12811, SatService GmbH
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: `srno` `1.3.6.1.4.1.12811.4.3`
- Firmware OID: `sver` `1.3.6.1.4.1.12811.4.2`
- MAC OID: not published in the sources checked
- Other useful OIDs: board temperature `tmp0` `1.3.6.1.4.1.12811.4.5`; capabilities `caps` `.4.4`; LNA supply values `lnas` `.4.16`.
- SNMP versions: IO-FEP manual says the agent listens on UDP port 161. The public MIB uses SMIv1 traps together with SMIv2 `MAX-ACCESS` and `STATUS current`.
- Notes: Public file `https://satservicegmbh.de/files/satnms/mibs/IO-FEP2.MIB` failed `smilint -l 3` and was not committed. Antenna-controller MIBs `ACUODM.MIB`, `ACU2.MIB`, and `ACU3.MIB` are downloaded from the device. Those URLs under `/files/satnms/mibs/` returned HTTP 404. sat-nms M&C generates `satnms.mib` on the server. No public copy of that generated file was found. Default SNMP community named in the ACU manuals is `public`.
- Source: https://satservicegmbh.de/files/satnms/mibs/IO-FEP2.MIB
- Source: https://satservicegmbh.de/files/satnms/doc/io-fep/topic4400.html
- Source: https://satservicegmbh.de/files/satnms/manuals/ACU2-ODM-UM.pdf

## Novella SatCom

- PEN: 30078, Novella SatComs Limited. IANA also assigns 59270 to Novella Satcoms ltd.
- sysObjectID: not published in the sources checked
- Model, serial, firmware, and MAC OIDs: not published in the sources checked
- Other useful OIDs: sat-nms driver pages name SNMP variables such as attenuation, frequency, software version, and serial for the redundancy controller, but they do not print numeric OIDs.
- SNMP versions: driver pages say port 161. If both community names are omitted, the driver uses `public`.
- Notes: sat-nms drivers cover Novella block downconverters BD501S, BD511S, and BD702S, block upconverters BU501 and BU731, and redundancy controllers RU03 and RU04. No public Novella MIB file was found.
- Source: https://satservicegmbh.de/files/satnms/doc/MNC/manual/device-driver-descriptions-novella-blockdownconverter.html
- Source: https://satservicegmbh.de/files/satnms/doc/MNC/manual/device-driver-descriptions-novella-blockupconverter.html
- Source: https://satservicegmbh.de/files/satnms/doc/MNC/manual/device-driver-descriptions-novella-ru03.html

## ServiceNow use

Classify a SatService IO-FEP only after a walk confirms `1.3.6.1.4.1.12811.4`. Use `srno` for serial and `sver` for software version. Do not classify a Novella converter from enterprise 30078 alone until a numeric model or serial OID is confirmed on the device.
