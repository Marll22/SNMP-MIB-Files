# Aiphone

SNMP identification notes for ServiceNow Discovery. Values below are taken from the cited sources.

## IX Series

- PEN: 43483
- sysObjectID: not published in the sources checked
- Notes: The IX Series network summary lists HTTP, HTTPS, SIP, RTP, RTSP, ONVIF, SFTP, SMTP, DHCP, NTP, and DNS. SNMP ports 161 and 162 are not listed. No public MIB was found. oid-base lists the enterprise root only.
- Source: https://aiphone.com/wp-content/uploads/IX-Series-Network-Security-Summary-2.pdf
- Source: https://oid-base.com/get/1.3.6.1.4.1.43483

## ServiceNow use

Do not add an Aiphone SNMP System OID from this catalog. IX stations are identified by the IX Support Tool and MAC address, not by a published sysObjectID.
