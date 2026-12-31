# Lightware

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## Taurus UCX HC40 and related Taurus devices with SNMP firmware

- PEN: 66014, Lightware Zrt. IANA lists 60652 as LibreNMS, not Lightware.
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: serialNumber 1.3.6.1.4.1.66014.1.1.2
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: deviceLabel 1.3.6.1.4.1.66014.1.1.1; cpuTemperature .1.1.3; healthStatus .1.1.4; Ethernet link status .1.2.<port>. The manual also lists HOST-RESOURCES hrProcessorLoad and UCD memAvailReal 1.3.6.1.4.1.2021.4.6.0. sysName is the host name.
- SNMP versions: UCX manual says the documented UCX firmware accepts SNMPv3 only.
- Notes: SNMP monitoring is disabled by default. The UCX manual says the feature is available from firmware v2.23.0 on HC40 models. Taurus news says SNMPv3 monitoring is available from firmware v1.20.0 on selected Taurus UCX, TPX, and TPN devices. SNMP is enabled through LDC, WebLDC, REST, or LW3. No public MIB file was listed on the product download table checked.
- Source: https://assets.prod.pim.lightware.com/assets/File-Downloads/Guides-and-Manuals/User-Manual/UCX_series_UserManual.pdf
- Source: https://www.lightware.com/en/news/lightware-adds-snmpv3-monitoring-to-taurus-devices

## MX2-HDMI20 security ports

- Notes: The MX2-HDMI20 security application note lists firewall-open ports SSH 22, HTTP 80, ping, LDAP, and Avahi 5353, and says LW3 6107 and LW2 10001 are closed by the firewall. The fetched note and the Lightware Open API page do not mention SNMP. Default LW3 user is `lw3user` / `lw3password`.
- Source: https://assets.prod.pim.lightware.com/assets/File-Downloads/Guides-and-Manuals/Application-Note/MX2_security_white_paper.pdf
- Source: https://www.lightware.com/en/support/open-api

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.
