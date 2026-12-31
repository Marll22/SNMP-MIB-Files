# EuroTel ETL3100, OMB telemetry, and BBEF notes

SNMP identification notes for ServiceNow Discovery. Numeric OIDs below are printed in the cited manual. Pull request #14 updates TRedess files, so this branch does not change those files.

## EuroTel ETL3100

- PEN: 27874. IANA lists eurotel spa. IANA 2770 is Eurotel Praha s.r.o., a different registration.
- Notes: The ETL3100 manual says the exciter contains an SNMP agent defined by enterprise number 27874 and supports SNMPv2c. The NMS setup example uses port 161 and community `public`. Factory defaults say the Ethernet interface, DHCP client, and HTTP server are disabled.
- Base OIDs printed in Table 4: ETL3100 `1.6.3.1.4.1.27874.3.2.1`, Supervisor A `1.6.3.1.4.1.27874.3.2.2`, Amplifier A `1.6.3.1.4.1.27874.3.2.3`, GPS option `1.6.3.1.4.1.27874.3.2.8`. The printed prefix starts with `1.6`, while the standard enterprise prefix is `1.3.6.1.4.1`. Confirm the live sysObjectID before classifying.
- Other useful objects named in the manual: `antennaFwdPeakPwrValue`, `antennaFwdAveragePwrValue`, `antennaRflPeakPwrValue`, and `antennaRflAveragePwrValue`. The manual does not print numeric OIDs for those names. It says power measures are read-only strings in watts or Integer32 values in milliwatts, depending on the OID.
- Serial: the SNMP section checked does not name a serial object.
- Source: https://manualzz.com/doc/70577611/eurotel-moe143--moe224--moe255-operating-and-technical-ma...

## OMB telemetry

- PEN: 26637, OMB Sistemas Electrónicos S.A.
- Notes: The REM EXC / REM DIG telemetry sheet says the system manages FM and TV transmitter parameters with SNMP and a web server. The existing OMB row already records PEN 26637. No public MIB or numeric product OID was found in this pass.
- Source: https://broadcasterswarehouse.com/wp-content/uploads/2024/12/OMB-TELEMETRY-SYSTEM-REM-DIG-1.pdf

## BBEF

- Notes: BBEF product pages and shortwave transmitter listings checked in this pass do not mention SNMP or publish a MIB. No BBEF enterprise number was found in the local IANA list.
- Source: https://www.transmitter.be/bbe.html

## ServiceNow use

Classify EuroTel ETL3100 only after a walk confirms the live sysObjectID. Do not treat the printed `1.6.3.1.4.1` prefix as confirmed until that walk. Keep Eurotel Praha PEN 2770 separate from eurotel spa PEN 27874.
