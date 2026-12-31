# Matrox ConvertIP ports without SNMP and Netgear M4250 community defaults

SNMP identification notes for ServiceNow Discovery. Pull request #14 head `2cf53b37` was current before this commit. That branch changes Netgear MIB files and `OID/N/Netgear/OIDS.csv`. This commit does not change Netgear MIB files, Netgear OID files, Matrox MIB files, or `OID/README.md`.

## Matrox ConvertIP

- PEN: 900, Matrox Electronic Systems Limited.
- ConvertIP Installation and User Guide, last updated November 7, 2025, documents Command Center over HTTPS, ConvertIP Manager, ConductIP, NMOS, and mDNS discovery. The firewall port table lists DNS 53, DHCP 68, HTTP 80, NTP 123, PTP 319 and 320, HTTPS 443, DHCPv6 546, LDAPS 636, NMOS 3210 and 3211, RTP 5004, NMOS 5050, mDNS 5353, LLMNR 5355, HTTP alternate 8080, and HTTPS alternate 8443. The fetched guide text does not mention SNMP or UDP 161.
- Do not copy the Maevex community `public` onto ConvertIP.
- Source: https://video.matrox.com/wp-content/uploads/2026/04/ConvertIP-Installation-and-User-Guide.pdf

## Netgear M4250 AV Line

- PEN: 4526.
- M4250 user manual page Manage SNMPv1 and SNMPv2 communities, last updated December 23, 2026, says that by default no SNMP communities exist. Communities must be defined before SNMPv1 or SNMPv2 access works.
- M4250 page Set up SNMPv3 access says SNMP is enabled by default. SNMPv3 access requires the admin password to be changed first. After that change, SNMPv3 is configured with SHA512 authentication and the new admin password.
- Do not assume community `public` on a factory M4250.
- Source: https://docs.enterprise.netgear.com/en/switches/fully-managed-switches/m4250/user-manual/simple-network-management-protocol/manage-snmpv1-and-snmpv2-communities
- Source: https://netgear-enterprise.portal.heretto.com/en/switches/fully-managed-switches/m4250/user-manual/get-started-with-the-main-ui/set-up-snmpv3-access

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.
