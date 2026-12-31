# Robe, Clay Paky, and Elation

SNMP identification notes for ServiceNow Discovery. Values below are taken from the cited sources.

## Robe

- PEN: no Robe lighting IANA enterprise number was found in the enterprise-numbers file checked
- Notes: Robe documents REAP, a web Ethernet Access Portal for fixture addressing, setup, and diagnostics. The fetched REAP pages and user manual do not mention SNMP or a private MIB.
- Source: https://www.robelighting.com/innovation/reap-tm-robe-ethernet-access-portal
- Source: https://www.robelighting.com/res/web/downloads/user_manuals/User_manual_REAP.pdf

## Clay Paky

- PEN: no Clay Paky IANA enterprise number was found in the enterprise-numbers file checked
- Notes: Clay Paky documents CloudIO for cloud monitoring, RDM setup, and fixture diagnostics. The fetched CloudIO pages do not mention SNMP or a private MIB.
- Source: https://www.claypaky.it/en/cloudio/

## Elation

- PEN: no Elation lighting IANA enterprise number was found in the enterprise-numbers file checked
- Notes: Elation documents RDM and Aria x2 wireless device management for fixture configuration and monitoring, including lamp hours and temperature. The fetched technology guide does not mention SNMP or a private MIB.
- Source: https://www.elationlighting.com/pages/faq-technology

## ServiceNow use

Do not expect a private SNMP MIB from these lighting fixtures based on the sources checked. Use the vendor management protocol named above, or standard network discovery only if a later walk shows an SNMP agent.
