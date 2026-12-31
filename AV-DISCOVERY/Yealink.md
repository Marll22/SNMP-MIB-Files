# Yealink

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## Older SIP-T2x/T3x/T4x and W52P phones on firmware that still includes SNMP

- PEN: 37459
- sysObjectID: not published in the sources checked
- sysDescr pattern: 1.3.6.1.2.1.37459.2.1.7.0
- Model OID: not published in the sources checked
- Serial OID: 1.3.6.1.2.1.37459.2.1.5.0
- Firmware OID: 1.3.6.1.2.1.37459.2.1.8.0
- MAC OID: Hardware version .2.1.6.0; phone name .2.1.2.0; IP address .2.1.9.0. The vendor PDF publishes these OIDs under 1.3.6.1.2.1.37459, not the enterprise branch.
- Other useful OIDs: SNMPv1 and SNMPv2c, GET only.
- SNMP versions: The 2015 guide says SNMP is configured in the phone web UI and takes effect after reboot. A Spiceworks post says community public must be lowercase and that firmware after 2.71.0.165 removed the SNMP setting. Later phones should not be assumed to answer SNMP.
- Notes: https://support-cdn.yealink.com/attachment/upload/attachment/2015-3-10/3/b07214b3-853d-49ef-a59e-438239f36969/SNMP+Feature+on+Yealink+IP+Phones.pdf
- Source: None

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.
