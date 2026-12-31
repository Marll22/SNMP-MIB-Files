# Promethean

SNMP identification notes for ServiceNow Discovery. Values below are taken from the cited sources.

## ActivPanel

- PEN: no Promethean organization was found in the IANA enterprise file checked
- Notes: ActivPanel 9 control is documented as RS-232 and as the same command set over TCP port 5000. Fleet management is documented through Promethean Admin Tools and Panel Management. The pages checked do not document SNMP or a private MIB.
- Source: https://support.prometheanworld.com/s/article/2312?language=en_US
- Source: https://www.prometheanworld.com/products/software/admin-tools/

## ServiceNow use

Do not add an SNMP classifier for ActivPanel from these sources. Serial, model, and firmware are returned by the documented TCP/RS-232 get commands, not by a published SNMP OID.
