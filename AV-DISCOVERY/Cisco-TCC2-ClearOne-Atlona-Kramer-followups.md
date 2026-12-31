# Cisco RoomOS empty SNMP community default, Sennheiser TCC2 ports without SNMP, ClearOne CONVERGE Pro 2 blank community defaults, Atlona AT-OME-MS42, and Kramer VP-551X rechecks

SNMP identification notes for ServiceNow Discovery. Pull request #14 head `2cf53b37` was current before this commit. That branch changes `OID/C/Cisco/OIDS.csv`. This commit does not change Cisco MIB files, Cisco OID files, ZeeVee MIB files, or `OID/README.md`.

## Cisco RoomOS CommunityName default

- PEN: 5596.
- RoomOS 10.19 administration guide D15473.05 says NetworkServices SNMP CommunityName default value is an empty string. An empty string means SNMPv2c is not supported. NetworkServices SNMP Mode default remains Off, which is already recorded.
- Do not assume community `public` on a factory RoomOS endpoint.
- The Cisco PDF URL returned HTTP 403 to curl from this environment. The same official PDF text was retrieved by the search fetch of that URL.
- Source: https://www.cisco.com/c/dam/en/us/td/docs/telepresence/endpoint/roomos-1019/desk-room-board-administration-guide-roomos-1019.pdf

## Sennheiser TeamConnect Ceiling 2

- The TeamConnect Ceiling 2 specification v4.4 port table lists HTTPS 443 for the Control Cockpit web UI and SSC update service, SCP/SSH 22, SSC Sound Control Protocol UDP/TCP 45, and mDNS UDP 5353. The fetched specification text does not mention SNMP or UDP 161.
- Source: https://assets.sennheiser.com/download/assets/TeamConnect_Ceiling_2_Specification_v.4.4_EN.pdf/8ab39df4e7cd11f0ae307aeaa9c3764a?attachment=true

## ClearOne CONVERGE Pro 2

- PEN: 21831.
- Serial commands reference DOC-0293-001 revision 1.8 lists STACK SNMP_MGR READ_PASSWORD and WRITE_PASSWORD. The Default column for both is N/A. The fetched command text does not print `public` or `private`.
- Do not copy the CONVERGE Pro SNMPREADCOMM default `public` and SNMPWRITECOMM default `private` onto CONVERGE Pro 2 without a printed Pro 2 source.
- Source: https://api.meleven.de/out/sea/ec.eb.db.CONVERGEPro2SerialCommandsReferenceen.PDF

## Atlona AT-OME-MS42

- The AT-OME-MS42 manual says the unit ships with DHCP enabled and uses static IP `192.168.1.254` if no DHCP server is found. The fetched manual text does not mention SNMP.
- Source: https://ts.atlona.com/pdf/manuals/AT-OME-MS42.pdf

## Kramer VP-551X

- PEN: 45986.
- The VP-551X user manual lists default IP `192.168.1.39`, TCP port 5000, UDP port 50000, and username/password Admin/Admin. The fetched manual text does not mention SNMP.
- Source: https://cdn.kramerav.com/web/downloads/manuals/kramer-vp-551x_um_rev_10.pdf

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.
