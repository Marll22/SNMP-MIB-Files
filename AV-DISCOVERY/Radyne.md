# Radyne

SNMP identification notes for ServiceNow Discovery. Numeric OIDs below are taken from the MIB text printed in the cited manuals. No standalone MIB file was retrieved, so no `.mib` file was committed.

## DMD20, DMD15, and related satellite modems

- PEN: 2591, Radyne Corporation. IANA still lists 2591 as Radyne Corporation. Later manuals are published by Comtech EF Data.
- sysObjectID: not published in the sources checked. The DMD20 manual says the SNMPv3 public context allows a host to see only the sysoid of the unit.
- sysDescr pattern: not published in the sources checked
- Model OID: not published as a separate scalar in the objects checked
- Serial OID: not published in the MIB objects checked. The front panel Ethernet menu displays the Ethernet address.
- Firmware OID: `radDmd20CommonFirmwareName` `1.3.6.1.4.1.2591.15.1.6.8`
- MAC OID: not published as an SNMP object in the MIB text checked. The manual says the Ethernet address is displayed on the front panel.
- Other useful OIDs: `radDmd20CommonPos5VDcX10` `1.3.6.1.4.1.2591.15.1.6.5`; `radDmd20CommonPos12VDcX10` `.15.1.6.6`; `radDmd20CommonNeg12VDcX10` `.15.1.6.7`. Module `dmd20` is `1.3.6.1.4.1.2591.15`.
- SNMP versions: DMD20 manual lists SNMP version choices `V1 & V2` and `V3`. SNMPv3 contexts named in the manual are public, mib2, and dev.
- Notes: Appendix C of the DMD20/DMD20 LBST manual prints `DMD20-MIB`, LAST-UPDATED `200406211100Z`. The printed text is a manual appendix, not a retrieved MIB file, and it was not committed. The same appendix says the MIB applies to DMD20, DMD15, DMD15L, DMD10, and DMD10L. Comtech download center is password-protected. GitHub code search did not find a standalone `DMD20-MIB` file.
- Source: https://www.mcbia.com/auction/randy/dmd20-manual.pdf
- Source: https://www.comtechefdata.com/files/manuals/radyne/modems/mn-dmd20-20lbst.pdf

## SFC upconverters

- PEN: 2591
- Module: the SFC1800A and SFC6400A manuals print `CONVERTER-MIB` with `converter` assigned as `{ radyne 12 }`, so the module root is `1.3.6.1.4.1.2591.12`.
- Model, serial, firmware, and MAC OIDs: the manual pages checked print the group nodes and do not print a serial or firmware scalar with a numeric OID.
- Notes: No standalone converter MIB file was found.
- Source: https://www.manualsdir.com/manuals/761355/comtech-ef-data-sfc1800a.html?page=93
- Source: https://www.manualslib.com/manual/1535873/Radyne-Comstream-Sfc6400a.html?page=130

## ServiceNow use

Classify a Radyne DMD20-family modem only after a walk confirms `1.3.6.1.4.1.2591.15`. Use `radDmd20CommonFirmwareName` for the firmware name. Do not treat the front-panel Ethernet address as an SNMP MAC OID until a walk shows that object. Classify an SFC upconverter only after a walk confirms `1.3.6.1.4.1.2591.12`.

## DM240XR modulator

- PEN: 2591
- Notes: The Comtech EF Data DM240XR manual prints a preliminary Radyne MIB under enterprise 2591. Default read and read/write communities are `public`. `radUnitID` is a user-entered identifier, not a factory serial. See `DM240XR-DCH4000P-BNP-followups.md`.
- Source: https://www.manualsdir.com/manuals/761314/comtech-ef-data-dm240xr.html?page=150
