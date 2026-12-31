# Philips PPDS

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## Signage displays with an SNMP toggle

- PEN: 1776 is Koninklijke Philips Electronics NV. The signage manuals checked do not say the display agent uses that PEN.
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: not published in the sources checked
- SNMP versions: not published in the sources checked
- Notes: The 10BDL4151T manual says SNMP default is disabled. BDL3650Q and BDL4650D manuals say SNMP can be enabled or disabled under Signage Display, Server Settings, and refer to a separate SNMP user manual. The Japanese BDL4050Q manual screenshot shows SNMP disabled. A public copy of that SNMP user manual or a signage MIB was not found. Public SICP documents describe RS-232 and TCP port 5000 control, including a serial-code get. Default signage display name in the manuals is `PD_{Ethernet_MAC_Address}`.
- Source: https://www.documents.philips.com/assets/20240207/5a696946735d4e5aa572b10f0055d2c1.pdf
- Source: https://www.documents.philips.com/assets/20241017/383fdc8875804d72a2e2b20c006c8e1a.pdf
- Source: https://cambias.co.jp/wp-content/uploads/2026/03/43-50-55-BDL4050Q%E3%83%9E%E3%83%8B%E3%83%A5%E3%82%A2%E3%83%AB.pdf

## ServiceNow use

Enable SNMP on the display before Discovery. Do not classify from PEN 1776 until a walk records a sysObjectID.
