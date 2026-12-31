# WolfVision and Mersive

SNMP identification notes for ServiceNow Discovery. Values below are taken from the cited sources.

## WolfVision Cynap

- PEN: 26408
- Notes: Cynap network integration guides list TCP/IP, IGMP, RTP, RTSP, UDP, and ARP. SNMP and UDP 161 are not in those protocol lists. Control uses WolfProt over TCP 50915 or TLS 50917, or WebSocket. Fleet management is vSolution Link Pro. No public WolfVision MIB was found.
- Source: https://wolfvision.com/media/1347/download/Cynap_Network_Integration_en.pdf
- Source: https://wolfvision.com/api_wolfprot/Cynap_commands_1.76a.html

## Mersive Solstice

- PEN: no Mersive organization was found in the IANA enterprise file checked
- Notes: Solstice monitoring uses the OpenControl HTTP API, for example `/api/stats`, and Solstice Cloud. A Zabbix example polls that HTTP API and ICMP. The Solstice documents checked do not document SNMP or a private MIB.
- Source: https://www.mersive.com/docs/solstice/solstice-integrations/opencontrol-api-v1-for-solstice/stats-api-v1
- Source: https://monitoreverything.net/2020/06/15/monitoring-mersive-solstice-pods-with-zabbix/

## ServiceNow use

Do not add SNMP classifiers for these products from the sources checked.
