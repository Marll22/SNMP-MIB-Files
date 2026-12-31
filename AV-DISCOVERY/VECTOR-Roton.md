# VECTOR and Roton

SNMP identification notes for ServiceNow Discovery.

## VECTOR Sp. z o.o. ROTON

- PEN: 11195. IANA registers `VECTOR sp. z o.o.`
- sysObjectID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- Other useful OIDs: `VECTOR-ROOT` places the enterprise at `1.3.6.1.4.1.11195`, `headend` at `.2`, `edge` at `.2.2`, `roton` at `.2.2.1`, and `RotonPAL` at `.2.2.1.1`. Board temperature is `boardTemperature` `1.3.6.1.4.1.11195.2.2.1.1.1.1.1.4`. FPGA temperature is `ducFpgaTemperature` `.1.5`. Amplifier power is `ampPowerLevel` `.200`.
- SNMP versions: the ROTON manual lists SNMP on UDP port 161 and alarm traps to a configured destination.
- Notes: Public MIB zips are on the NAG file server. `VECTOR-ROOT` compiled with mibdump. `smilint -l 3` reported a revision date after last update, a missing last-update revision, and the identifier `RotonPAL`. The product modules failed validation: `ROTON-PAL-ROOT-MIB` uses SMIv1 `TRAP-TYPE`, `ROTON-DEVICE-STATUS-MIB` has syntax errors and SMIv1 `ACCESS`, and `ROTON-ALARMS-MIB` has no `MODULE-IDENTITY`. The 2015 and 2019 zips contain the same four files. None of the files were committed. Numeric OIDs were indexed from the published file text.
- Source: https://data.nag.wiki/Archiwum/Vector/Roton/SNMP%20MIBs/
- Source: https://snr.systems/site/data-files/Archiwum/Vector/Roton/Manuals/ROTON_manual_eng.pdf
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## Vector Technologies LLC

- PEN: 58860
- Notes: IANA registers Vector Technologies, LLC as 58860. That registration is separate from VECTOR Sp. z o.o. PEN 11195 and from Nautel Vector transmitter MIBs already tracked on pull request #14. No public Vector Technologies MIB or product OID was found in this pass.
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## ServiceNow use

Walk `1.3.6.1.4.1.11195` before classifying a ROTON unit. Do not use PEN 58860 or the Nautel Vector modules for this Polish headend product. Do not invent a serial OID.
