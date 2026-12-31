# Junger flexAI, Triveni StreamScope, and Volicon SNMP follow-ups

SNMP identification notes for ServiceNow Discovery. Numeric OIDs are recorded only where a checked source published them. Pull request #14 head `37732e4f` was current before this commit. That branch does not change Junger, Triveni, Volicon, or Kaon files. The XOS and Cloud notes were already on the remote branch in `7a51e3e0`.

## Junger flexAI and AIXpressor

- PEN: 25999, Junger Audio-Studiotechnik GmbH.
- Notes: The flexAI network documentation says the SNMP agent default is On. The community default is `public`. Trap sink port default is 162. The same page says Host Name, System Location, and System Contact are shown as status fields. The checked page does not print a flexAI MIB filename, sysObjectID, serial OID, or firmware OID. The existing DAP and C8000 notes remain unchanged.
- Source: https://docs.junger.audio/books/flexai-software/page/network
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## Triveni Digital StreamScope

- PEN: 8716, Triveni Digital, Inc.
- Notes: The StreamScope RM-60 product page says the monitor sends error notifications by email, SMS, and SNMP v3 traps. The RM-60 literature repeats SNMP v3 traps. The checked pages do not print a MIB filename, community, serial OID, or sysObjectID. The existing GuideBuilder row remains separate.
- Source: https://www.trivenidigital.com/products/remote-mpeg-monitor.php
- Source: http://www.trivenidigital.com/literature/streamscope-transport-stream-monitors.pdf
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## Volicon SNMP receiver default

- PEN: 23522, Volicon, Inc.
- Notes: The Volicon 8.0 admin guide SNMP Receivers page says the implementation is read-only. It lists SNMP v1 and SNMP v2. The community default printed on that page is `public`. The existing Volicon row already records the published alert OIDs. No public MIB file was retrieved in this pass.
- Source: https://docs.snapstream.com/volicon-8.0-admin-guide/volicon-8.0-admin-guide-settings-snmp-receivers.html

## Kaon Media

- PEN: 27069, Kaon Media Co., Ltd. IANA 63251 is Kaon Ltd and is a different registration.
- Notes: A public Kaon Media set-top MIB, sysObjectID, and community default were not found in this pass.
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## ServiceNow use

For flexAI, start with the documented community `public` only after confirming the live community, and do not apply DAP temperature OIDs until a walk shows that tree. For StreamScope, expect SNMPv3 traps and do not invent a community. For Volicon, the receiver community default is `public` and polling is read-only.
