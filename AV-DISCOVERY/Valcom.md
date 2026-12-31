# Valcom

SNMP identification notes for ServiceNow Discovery. Values below are taken from the cited sources.

## IP Solutions endpoints

- PEN: 32546
- sysObjectID: `1.3.6.1.4.1.32546.1`
- sysDescr pattern: example `Name:Speaker, MAC:00:d0:5f:12:25:21, SW Ver:4.00.26`
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: software revision is embedded in sysDescr
- MAC OID: MAC address is embedded in sysDescr
- Other useful OIDs: MIB-II system group. sysServices is 64.
- SNMP versions: not named separately in the VIP-102B manual
- Notes: SNMP must be enabled in the VIP-102B Network tab. The checked manual does not print a factory community string. Wahsega InformaCast speakers use a separate enterprise, PEN 47315.
- Source: https://www.valcom.com/wp-content/uploads/2025/12/VIP-102B-Reference-Manual-09112025.pdf

## ServiceNow use

Add SNMP System OID `1.3.6.1.4.1.32546.1` only after a walk confirms that value. Parse MAC and software revision from sysDescr. Confirm SNMP is enabled before Discovery.
