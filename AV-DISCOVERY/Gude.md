# Gude

SNMP identification notes for ServiceNow Discovery. Serial OIDs below are taken from the stored Gude MIB index. Community and protocol facts are taken from the cited Gude wiki.

## Expert Power Control and PDU

- PEN: 28507, Gude Analog- und Digitalsysteme GmbH
- Serial OID examples: `epc8021SerialNumber` `1.3.6.1.4.1.28507.77.1.1.2.5`; `epc8031SerialNumber` `1.3.6.1.4.1.28507.81.1.1.2.5`; `epc1104SerialNumber` `1.3.6.1.4.1.28507.68.1.1.2.5`
- EPC 8025 serial OID: `epc8025SerialNumber` `1.3.6.1.4.1.28507.79.1.1.2.5`. Firmware `epc8025FWVersion` `1.3.6.1.4.1.28507.79.1.1.2.2`. Product name `epc8025ProdName` `1.3.6.1.4.1.28507.79.1.1.2.1`. MAC `epc8025PhysAddress` `1.3.6.1.4.1.28507.79.1.1.2.4`. Pull request #14 adds `GUDEADS-EPC8025-MIB.mib`, so this branch does not add that file. The MIB says the serial is not available for all devices.
- SNMP versions: the Gude EPC SNMP wiki says Expert Power Control NET devices support SNMPv1 and SNMPv2c on UDP port 161.
- Notes: The same wiki says the read community is `public` and the write community is `private`. It also says the device-specific MIB downloads from `http://<device-ip>/config_snmp.html`. The repository already stores 40 Gude modules under `G/Gude/`.
- Source: https://wiki.gude-systems.com/EPC_SNMP
- Source: `OID/G/Gude/OIDS.csv`
