# Kiloview

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## NDI encoders and converters

- PEN: 59155, Changsha KILOVIEW Electronics Co., Ltd.
- sysObjectID: not published in the sources checked
- Notes: Kiloview download pages publish firmware, manuals, and an HTTP API. No public Kiloview MIB or private OID table was found. A public SNMPViewer checklist only lists standard MIB-II identity OIDs and example communities public and private. Those communities are checklist defaults in that document, not a Kiloview factory-default statement. E3 firmware notes for version 1.26, released 2026-08-07, say preset import and export include SNMP settings. The E3 user manual checked documents web login with default username and password admin and does not publish a MIB.
- Source: https://www.kiloview.com/en/download/
- Source: https://github.com/ogafsou/TAV-SNMPViewer/blob/master/kiloview.md
- Source: https://www.kiloview.com/en/download/e3-firmware-downloadlatest-11/
- Source: https://enstatic.kiloview.com/wp-content/uploads/2025/08/User-Manual_E3.pdf
- Source: IANA PEN 59155

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.
