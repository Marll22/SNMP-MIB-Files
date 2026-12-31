# Telos Alliance / Axia

SNMP identification notes for ServiceNow Discovery. Values below are taken from the cited sources.

## Axia xNode Livewire

- PEN: 42463. IANA lists the registrant as TLS Corp. The MIB organization is The Telos Alliance.
- sysObjectID: not published in the sources checked
- sysDescr pattern: Observium issue OBS-4989 says xNodes were detected as generic Linux before a device addition. The sysDescr string itself was not quoted in the sources checked.
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: destination name dstName 1.3.6.1.4.1.42463.12.2.1.1.1.2, source name srcName 1.3.6.1.4.1.42463.12.2.2.1.1.2, source enable srcEnable .1.1.3. A Zabbix template for ZIPStream-X2 uses product-name 1.3.6.1.4.1.42463.333.1.0 and product-version .333.1.1.
- SNMP versions: Telos Alliance page says the MIB files are for xNode v1.6.4e or higher
- Notes: TLS-SMI and TLS-LIVEWIRE-MIB are already in this repository under `N/Nortel`. Pull request #14 now also stores those modules under `T/Telos Alliance`, so this branch does not change Telos files. The xNode user guide says the System page has an SNMP community name field and does not print a factory community. The RaBe Zabbix template default community is `public`. That template default is not labeled as an xNode factory default. The official download page is https://telosalliance.com/xnode-mib-snp.
- Source: https://telosalliance.com/xnode-mib-snp
- Source: https://mibs.observium.org/mib/TLS-LIVEWIRE-MIB/
- Source: https://jira.observium.org/browse/OBS-4989

## ServiceNow use

Use the Livewire table OIDs after a walk confirms the xNode implements TLS-LIVEWIRE-MIB. Do not treat a generic Linux sysObjectID as an Axia classifier by itself.
