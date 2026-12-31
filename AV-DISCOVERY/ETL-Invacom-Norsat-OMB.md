# ETL Systems, Global Invacom, Norsat, OMB, and Crown Broadcast

SNMP identification notes for ServiceNow Discovery.

## ETL Systems

- PEN: 20938
- sysObjectID: not published in the sources checked
- Serial OID: not published in the sources checked. The DataMiner GRF-C900-1U note says the default hostname is the unit serial number. That is a hostname default, not an SNMP serial OID.
- SNMP versions: not published in the sources checked
- Notes: The Griffin chassis datasheet lists remote control and monitoring over Ethernet with SNMP and a web browser. The DataMiner connector defaults are read community `public` and set community `private`. No public ETL MIB file or numeric product OID was retrieved.
- Source: https://www.etlsystems.com/app/uploads/2026/02/GRF-chassis.pdf
- Source: https://docs.dataminer.services/connector/doc/ETL_Systems_GRF-C900-1U.html
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## Global Invacom and Global Foxcom

- PEN: 40889 is Global Invacom Ltd. IANA lists Foxcom Ltd. as 5103. Apogee and Sat-Light management cards are Foxcom products. Classify those cards from PEN 5103 after a walk confirms that enterprise.
- sysObjectID: not published in the sources checked
- Notes: The Apogee 2052-7182 datasheet says the management card supports SNMPv2C, RFC 1213 MIB-II, and private MIB files supplied with the product. FibreIRS optical converters checked in this pass do not document an SNMP agent. No public Foxcom or Invacom MIB file was retrieved. Later Foxcom notes are in `TT1260-Foxcom-Cavena-HQSound-followups.md`.
- Source: https://foxcom.com/wp-content/uploads/2024/09/2052-Data-Sheet-_v2_GF.pdf
- Source: https://foxcom.com/product/apogee-snmp-management-system-2052-7182/
- Source: https://oid-base.com/get/1.3.6.1.4.1.40889
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## Norsat International

- PEN: 40560
- sysObjectID: not published in the sources checked
- Serial OID: not published as an SNMP object. The ATOM manual says a serial command returns part number, software revision, and serial number.
- SNMP versions: ATOM Ku GaN manual says the integrated agent is SNMPv1 on ports 161 and 162.
- Notes: Default IP is 192.168.77.30. Default read/write community is `public`. Default manager address 192.168.77.255 means broadcast traps on that subnet and access from any host on the subnet. No public Norsat MIB file or numeric product OID was retrieved.
- Source: https://www.manualslib.com/manual/1969617/Norsat-Atom-Ku-Gan-Series.html?page=27
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## OMB Broadcast

- PEN: 26637, OMB Sistemas Electrónicos S.A.
- Notes: OMB DAB transmitter pages list SNMP v2c, with v3 on request, plus a web interface. The REM EXC-DIG telemetry sheet says the system manages FM and TV transmitters with SNMP and a web server. No public OMB MIB file or numeric product OID was retrieved.
- Source: https://omb.com/dab/
- Source: https://omb.com/wp-content/uploads/2026/02/REM-EXC-DIG_ING.pdf
- Source: https://www.iana.org/assignments/enterprise-numbers/?page=267

## Crown Broadcast

- PEN: 37415, International Radio and Electronics Corp. IANA also lists 41455 as International Radio and Electronics Corporation, formerly Chrisso Technologies.
- Notes: The Crown Broadcast E-Series datasheet lists an optional TCP/IP board with web, SNMP, and MIB-file access. Crown Broadcast is a division of International Radio and Electronics Corp. This is separate from Crown amplifier PEN 4326. No public Crown Broadcast MIB file was retrieved. Crown also distributes Ecreso transmitters, whose MIB is already indexed under Ecreso PEN 6404.
- Source: https://www.crownbroadcast.com/wp-content/uploads/2015/03/E-Serieslow-midpower.pdf
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## ServiceNow use

Walk the enterprise root after confirming the vendor. Use standard ENTITY-MIB serial only when a walk shows the device populates it. Do not invent product OIDs for these vendors.
