# Unique Broadband Systems and Technetix

SNMP identification notes for ServiceNow Discovery.

## Unique Broadband Systems

- PEN: 12135. IANA spells the registrant `Unique Broadbank Systems`. oid-base uses the same spelling. The company name in product literature is Unique Broadband Systems.
- sysObjectID: not published in the sources checked
- Serial OID: not published in the sources checked
- SNMP versions: not published in the sources checked
- Notes: The DVM-2000D modulator datasheet lists an SNMP control interface and says MIBs are provided. No public Unique MIB file or numeric product OID was found. The 1 kW satellite repeater manual says the X75 controller MIB is available from the UNIPOWER operating-manuals page and that the SNMP feature is status and traps only. That UNIPOWER page returned HTTP 404 in this pass, and the UNIPOWER home page says the company closed operations on 2024-07-01. UNIPOWER IPS is a separate IANA registration, 13169.
- Source: https://www.uniquesys.com/pdf/DVM-2000D-OEM%20Universal%20Modulator.pdf
- Source: https://www.manualshelf.com/manual/unique-broadband-systems/dru1kw/user-s-manual-english/page-45.html
- Source: https://www.iana.org/assignments/enterprise-numbers/?page=122

## Technetix

- PEN: 18063, Technetix BV, formerly Tratec Telecom b.v.
- sysObjectID: not published in the sources checked
- Serial OID: not published in the sources checked. The AIMA3000 ASMM manual says to record the module serial number and MAC address from the label. It does not print SNMP OIDs for those values.
- SNMP versions: ASMM manual says the agent is SNMPv2c compatible and supports up to 5 trap addresses.
- Notes: The ASMM manual configuration table lists read community `Public` and write community `Private`. Software downloads on the Technetix Americas site are password protected. DataMiner documents an NCC-1222 SNMP connector and lists MIB version 1.6. Its public/private communities are connector defaults. No public Technetix MIB file was retrieved.
- Source: https://www.iana.org/assignments/enterprise-numbers/?page=181
- Source: https://emea.technetix.com/wp-content/uploads/sites/2/2023/02/AIMA3000-ASMM.pdf
- Source: https://americas.technetix.com/software-downloads/
- Source: https://docs.dataminer.services/connector/doc/Technetix_NCC-1222.html

## ServiceNow use

Walk `1.3.6.1.4.1.12135` or `1.3.6.1.4.1.18063` before classifying these devices. Do not invent serial OIDs. Treat the IANA spelling `Unique Broadbank Systems` as the registered name for PEN 12135.
