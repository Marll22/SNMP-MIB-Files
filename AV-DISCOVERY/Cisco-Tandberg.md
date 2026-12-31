# Cisco / Tandberg

SNMP identification notes for ServiceNow Discovery. Values below are taken from the cited source.

## TelePresence codec SX/EX/MX and Webex Board

- PEN: 5596
- sysObjectID: 1.3.6.1.4.1.5596.150.6.4.1
- sysDescr pattern: Cisco or TANDBERG Codec sysDescr includes MCU model and S/N
- Model OID: MXP `unitDesc` 1.3.6.1.4.1.5596.10.6.4.1 returns codec type and version. ServiceNow known-error KB0965300 records that this OID caused 95MXP, 6000MXP, and 880MXP units to be classified as IP switches.
- Serial OID: not published as a private object. The MXP MIB has no serial-number object; serial is carried in MIB-II sysDescr.
- Firmware OID: MXP `softwareConfig` 1.3.6.1.4.1.5596.10.6.4.6. `versionId` is 1.3.6.1.4.1.5596.10.6.4.2.
- MAC OID: not published in the sources checked
- Other useful OIDs: Cisco employee post says SX20 supports SNMPv2 and only RFC1213 system OIDs. BMC lists EX90, SX10, SX20, and Webex Board 55 with the same sysObjectID, so sysDescr is required to tell models apart. MXP codecs used TANDBERG-MIB under 1.3.6.1.4.1.5596.10. The D12190 application note says the document is not to be reproduced without written permission, so the MIB file was not committed. Numeric objects from the public Cisco paste and the application note are indexed as web-documented rows. The MXP MIB has no serial-number object; serial is carried in MIB-II sysDescr.
- SNMP versions: SNMPv2c in the posted SX20 example
- Notes: Posted walk used community public. That is an example from the forum, not a Cisco factory-default statement in that post.
- Source: https://community.cisco.com/t5/telepresence-and-video-infrastructure/how-we-can-got-cisco-telepresence-sx20-oid-and-mib/m-p/2939375
- Source: https://community.cisco.com/t5/telepresence-and-video-infrastructure/mibs-for-tandberg-mxp-and-c-series-codecs/td-p/1977668
- Source: https://support.servicenow.com/kb?id=kb_article_view&sysparm_article=KB0965300

## Room OS collaboration endpoints

- PEN: 5596
- sysObjectID: 1.3.6.1.4.1.5596.150.6.4.1
- sysDescr pattern: Cisco Codec sysDescr includes SoftW version, MCU model, Date, and S/N
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked. The published Codec Pro walk includes `S/N:` in sysDescr.
- Firmware OID: not published in the sources checked. The published walk includes `SoftW:` in sysDescr.
- MAC OID: not published in the sources checked
- Other useful OIDs: Cisco documents that Room OS exposes only sysDescr, sysObjectID, sysUpTime, sysContact, sysName, sysLocation, and sysServices.
- SNMP versions: SNMPv2c and SNMPv3. Cisco says SNMPv1 is not supported.
- Notes: Room OS xAPI lists NetworkServices SNMP Mode default Off. Community name and SNMPv3 user are configured on the endpoint. The same sysObjectID is used by older SX/EX/MX codecs, so sysDescr is required to tell models apart.
- Source: https://www.cisco.com/c/en/us/support/docs/ip/simple-network-management-protocol-snmp/222995-configure-snmp-on-cloud-registered.html
- Source: https://roomos.cisco.com/xapi/Configuration.NetworkServices.SNMP.Mode/

## RoomOS CommunityName default

- PEN: 5596
- Notes: RoomOS 10.19 administration guide says NetworkServices SNMP CommunityName default is an empty string. An empty string means SNMPv2c is not supported. Do not assume community `public` on a factory RoomOS endpoint.
- Source: https://www.cisco.com/c/dam/en/us/td/docs/telepresence/endpoint/roomos-1019/desk-room-board-administration-guide-roomos-1019.pdf
