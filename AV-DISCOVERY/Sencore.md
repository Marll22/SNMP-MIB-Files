# Sencore

SNMP identification notes for ServiceNow Discovery. Every statement below is taken from the cited source.

## Impulse 300D, Impulse 300E, Impulse 400D, and MRD 7000

- PEN: 9986, Sencore
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- SNMP versions: the Impulse 400D manual documents SNMP communities and trap managers. It does not state v1, v2c, or v3.
- Default community: the Impulse 400D manual lists read-only community `public` and read-write community `private`.
- Notes: The Impulse 400D manual says the unit stores SNMP MIB files for the installed software and that they can be downloaded from the unit. The printed directory listing includes `SENCORE-GLOBAL-REG.MIB`, `SENCORE-CSP-MIB.MIB`, `SENCORE-IMPULSE400D-MIB.mib`, and `SENCORE-SCP2100-MIB.mib`. Impulse 300D, Impulse 300E, and MRD 7000 manuals likewise say the MIBs download from the unit. No public copy of those MIB files was found. GitHub code search and the LibreNMS catalog checked in this pass did not list them.
- Source: https://www.sencore.com/wp-content/uploads/2025/03/Impulse-400D-Manual-8231C.pdf
- Source: https://www.sencore.com/wp-content/uploads/2024/07/Impulse-300E-Manual-8234.pdf
- Source: https://www.sencore.com/wp-content/uploads/2024/12/Impulse-300D-Manual-8222B.pdf

## ServiceNow use

Do not add a Sencore SNMP System OID row until a walk or a retrieved MIB publishes a sysObjectID. Enable Discovery credentials for communities `public` and `private` only where the site still uses those defaults.

## MRD 4400 and MRD 3187B

- Default community: the MRD 4400 manual lists read-only `public` and read-write `private`. The MRD 3187B manual screens show the same names.
- Notes: Both manuals say the MIB modules download from the unit. No public IRD MIB was retrieved. See `MTM400-Route6000-VF0037-Sencore-followups.md`.
- Source: https://www.sencore.com/wp-content/uploads/2025/05/MRD-4400-Manual-8032Z.pdf

## TXS 3800

- PEN: 9986
- Notes: The TXS 3800 user manual revision 1.0 says the Admin tab has SNMP Community, for manual entry of read and write communities, and SNMP Trap Manager, for the trap destination IP address. The fetched manual text does not print factory community names, a MIB filename, or numeric OIDs. Appendix D lists Net-SNMP 5.7.1. Do not copy Impulse community defaults onto a TXS 3800 unless a walk or a later manual prints them.
- Source: https://www.sencore.com/wp-content/uploads/2021/08/TXS-3800-Manual-8226.pdf
