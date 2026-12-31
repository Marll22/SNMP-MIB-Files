# Logitech

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## CollabOS conference devices

- PEN: 49847
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: not published in the sources checked
- SNMP versions: Logitech states SNMP is not supported on CollabOS devices
- Notes: The Rally Bar FAQ says SNMP is not supported and that CollabOS devices are managed with Logitech Sync and Sync APIs. A later Sync community post requests SNMP support, which is consistent with the feature being absent. The original Rally kit specification lists wired network support as N/A. No Logitech MIB was found.
- Source: https://hub.sync.logitech.com/Rally-Bar/post/common-pre-sales-faqs-for-rally-bar-0JORikEGbKCv07Z
- Source: https://hub.sync.logitech.com/discussions/post/snmp-monitoring-on-collabos-devices-hYeBMRZ82zqKcNt

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.
