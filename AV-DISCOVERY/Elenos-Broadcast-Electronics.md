# Elenos and Broadcast Electronics

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## Elenos FM transmitters

- PEN: 31946
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: `softwareVersion` `1.3.6.1.4.1.31946.3.1.2` in `ELENOS-PRO-MAIN-V105-MIB`. The MIB description says the object contains the software version number.
- MAC OID: not published in the sources checked
- Other useful OIDs: `telemetryVersion` `1.3.6.1.4.1.31946.3.1.1`; `transmitterLocation` `.3.1.5`; `transmitterIdentity` `.3.1.6`; `radioName` `.3.1.7`.
- SNMP versions: not published in the sources checked
- Notes: Broadcast Electronics support publishes Elenos MIB zips by telemetry version. The 1.013 zip contains `ELENOS-PRO-MAIN-V105-MIB`, Indium, Combo, and changeover modules. The MIB header says the file is Elenos property and that copying or distribution is not permitted without written permission. The MIB files were not committed. `ELENOS-PRO-MAIN-V105-MIB` passed `smilint -l 3` when standard modules were available. The Indium, Combo, and changeover modules reported `smilint` errors, including SMIv1 enumerations that contain zero. Identification OIDs from the main module were indexed as web-documented rows.
- Source: https://support.bdcast.com/support/solutions/articles/48001077864-elenos-fm-mib-files

## Marti GTX / GRX remote control board

- PEN used by the published MIB: 17096. IANA registers 17096 as Invesco Institutional, Fixed Income Group. Do not treat 17096 as an IANA assignment to Broadcast Electronics.
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: `model` `1.3.6.1.4.1.17096.1.2`
- Serial OID: `serial` `1.3.6.1.4.1.17096.1.7`, printed in the SEXC30REMC manual appendix for the same agent tree
- Firmware OID: `fwver` `1.3.6.1.4.1.17096.1.9`
- MAC OID: `macaddress` `1.3.6.1.4.1.17096.5.4`, printed in the SEXC30REMC manual appendix
- Other useful OIDs: `manufacturer` `1.3.6.1.4.1.17096.1.6`; `verAgent` `.1.11`.
- SNMP versions: the SEXC30REMC manual says the agent supports GET and SET on UDP 161 and traps on UDP 162.
- Notes: The support article publishes `BE_Mib_V102.mib`. The module name is `BEagent`. The file failed `smilint -l 3` because SMIv1 enumerations contain zero and `DisplayString` size restrictions did not resolve. The file was not committed. Model and firmware OIDs were indexed as web-documented rows. The Sielco SEXC30REMC manual prints serial and MAC objects on the same `1.3.6.1.4.1.17096` tree. The Marti community example is `BE`. The Sielco community is `sielco`.
- Source: https://support.bdcast.com/support/solutions/articles/48001210770-marti-gtx-grx-remote-control-board-user-manual-fw-and-snmp-mibs
- Source: https://manuals.plus/m/72e46a3841eb2adff4d2b9ff1862f04fdc290589214d4a893f9ec931a5b7f6b8.pdf

## ServiceNow use

For Elenos transmitters, use PEN 31946 and the software-version OID after a walk confirms that tree. For the Marti remote-control MIB, record the published 17096 objects only with the IANA mismatch noted. Do not create a Discovery sysObjectID row until a source publishes one.
