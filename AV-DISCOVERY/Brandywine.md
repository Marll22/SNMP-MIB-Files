# Brandywine Communications

SNMP identification notes for ServiceNow Discovery. Values below are taken from the cited sources.

## PTP-800, NTP-800, and RFS-700D

- PEN: 18954. IANA lists Brandywine Communciations.
- sysObjectID: not published as a single sysObjectID in the sources checked. The RFS-700D manual says the top-level OID is `1.3.6.1.4.1.18954`.
- sysDescr pattern: not published in the sources checked
- Model OID: `productType` `1.3.6.1.4.1.18954.500.1.1`. The PTP-800 manual enumerates `ntp800 (6002)` and `catu (6033)`. The RFS-700D walk returned INTEGER 6034, and the printed DINRail module identity is `{ products 6034 }`.
- Serial OID: `serialnumber` `1.3.6.1.4.1.18954.500.1.3`. The printed SYNTAX is `OCTET STRING (SIZE(0..6))`. A later revision note says the serial number was extended from 6 to 7 octets. The RFS-700D walk returned `"0AB34A"`.
- Firmware OID: `codeversion` `1.3.6.1.4.1.18954.500.1.5`. The RFS-700D walk returned `"v1.0"`.
- MAC OID: not published in the sources checked
- Other useful OIDs: `partNo` `1.3.6.1.4.1.18954.500.1.2`. The RFS-700D walk returned part number `"001-0509"`. Older NTP80plus manuals print a TFS MIB under enterprise 10784. IANA lists 10784 as Time & Frequency Solutions Ltd. Do not classify current Brandywine units from PEN 10784 unless a walk shows that tree.
- SNMP versions: the PTP-800 manual lists SNMPv1, SNMPv2c, and SNMPv3. If an SNMPv3 user is set, queries and traps use SNMPv3. The RFS-700D manual says the unit is configured via SNMPv3 and shows an authPriv walk with user `dinrailUser`.
- Notes: The PTP-800 manual prints `BRANDYWINECOMM-COMMON-MIB` in Appendix C. That printed text mixes SMIv1 `ACCESS` and `STATUS mandatory` with SMIv2 clauses, so a MIB file was not reconstructed or committed. The RFS-700D manual page lists a MIB file section; a standalone public MIB download was not retrieved. IANA spelling is Brandywine Communciations.
- Source: https://45225046.fs1.hubspotusercontent-na1.net/hubfs/45225046/Manuals/PTP800%20User%20Manual%20-%20PN%20900600200%20REV%20A.pdf
- Source: https://www.manualslib.com/manual/2231544/Brandywine-Rfs-700d.html
- Source: https://www.timefreq.com/wp-content/uploads/2021/06/NTP80-900000165-REV-J.pdf

## ServiceNow use

Classify from enterprise `1.3.6.1.4.1.18954` only after a walk confirms that tree. Use `productType`, `serialnumber`, and `codeversion` for model, serial, and firmware. Prefer SNMPv3 credentials when the device is configured for SNMPv3.
