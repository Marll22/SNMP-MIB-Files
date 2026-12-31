# Nokia Wavence

SNMP identification notes for ServiceNow Discovery. The radio MIB modules are already stored under `A/Alcatel/`. The LibreNMS copies downloaded in this pass add a confidentiality notice that forbids copying and distribution, so those copies were not committed.

## Wavence and 9500 MPR radios

- PEN: 637, Alcatel. The stored modules use the Alcatel enterprise tree.
- sysObjectID: the stored `OPTICSIM-RADIOREG-MIB` says each product identity is the mib-2 sysObjectID. Indexed values include Nokia UBT standalone `1.3.6.1.4.1.637.54.1.10.90.13`, Wavence MSS-E `.90.14`, Wavence MSS-HE `.90.15`, Wavence MSS-XE `.90.16`, and Wavence NIM `.90.17`. LibreNMS detects Wavence UBTSA by `1.3.6.1.4.1.637.54.1.10.90.13`.
- sysDescr pattern: not published in the sources checked
- Model OID: `tsdimNeInstallationType` `1.3.6.1.4.1.637.54.1.1.5.1.5`. LibreNMS example values are `Wavence-SA` and `WAVENCE-E`.
- Serial OID: not published in the stored `TSDIM-SNMPNE-MIB` text checked in this pass. Nokia NSP documentation says the Wavence NE properties form displays serial number, but it does not print the SNMP OID.
- Firmware OID: not published as a radio firmware string in the objects checked. Information-model version objects are `tsdimInfoModelVersionMajor` `1.3.6.1.4.1.637.54.1.1.5.1.25`, minor `.1.26`, and maintenance `.1.27`.
- MAC OID: not published as a chassis MAC in the objects checked
- Other useful OIDs: `tsdimSdhNeLabel` `1.3.6.1.4.1.637.54.1.1.5.1.13`. LibreNMS polls local transmit power at `1.3.6.1.4.1.637.54.1.10.1.1.4.1.2`.
- SNMP versions: Nokia NSP documentation says Wavence discovery uses SNMPv2 and SNMPv3.
- Notes: Stored modules include `TSDIM-SNMPNE-MIB`, `OPTICSIM-RADIOREG-MIB`, and the radio transmission modules. `OID/A/Alcatel/OIDS.csv` already indexes the product identities and installation-type object.
- Source: A/Alcatel/OPTICSIM-RADIOREG-MIB.mib
- Source: OID/A/Alcatel/OIDS.csv
- Source: https://github.com/librenms/librenms/pull/19750
- Source: https://mibs.librenms.org/mib/nokia/wavence/OPTICSIM-RADIOREG-MIB/

## ServiceNow use

Add Discovery sysObjectID rows for the Wavence product identities listed above. Use `tsdimNeInstallationType` as the model value. Do not invent a private serial OID.
