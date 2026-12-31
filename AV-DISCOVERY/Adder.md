# Adder

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## ADDERLink Infinity Manager

- PEN: 25119
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: endpoint deviceType is column 1.3.6.1.4.1.25119.1.1.1.2
- Serial OID: endpoint deviceSerialNum is column 1.3.6.1.4.1.25119.1.1.1.10
- Firmware OID: endpoint deviceFirmware is column 1.3.6.1.4.1.25119.1.1.1.3. AIM serverSoftwareVersion is 1.3.6.1.4.1.25119.1.3.3.0.
- MAC OID: deviceMAC1 column 1.3.6.1.4.1.25119.1.1.1.7
- Other useful OIDs: device status, lock, and Ethernet status columns are in OID/A/Adder/OIDS.csv. AIM totals include receiver and transmitter counts.
- SNMP versions: the AIM guide documents SNMPv3 modes Authentication + Privacy, Authentication Only, and No Authentication. Authentication types are SHA or MD5. Privacy types are AES or DES.
- Notes: The MIB is served by the appliance at http://<AIM>/AIM-MIB.txt. The copy added here was published in a public mailing-list message and passed smilint. Adder support says the MIB download is available on Ethernet port 1, and that SNMP itself operates on both ports. From AIM firmware v5.5, SNMP works on the primary or acting primary.
- Source: https://www.adder.com/sites/default/files/2023-10/MAN-000016%20v5.9.pdf
- Source: https://www.mail-archive.com/prometheus-users@googlegroups.com/msg12186.html
- Source: https://support.adder.com/tiki/tiki-view_articles.php

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.
