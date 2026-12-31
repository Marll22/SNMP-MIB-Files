# Magewell, Teradek, Brompton, and Colorlight

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## Magewell

- Notes: Pro Convert and Ultra Encode documentation publishes HTTP APIs and multicast discovery. No Magewell PEN or SNMP MIB was found in the IANA CSV checked.
- Source: https://magewell.com/api-docs/pro-convert-encoder-api/

## Teradek

- Notes: Teradek developer documentation publishes a REST API for device model, serial, and firmware. No Teradek SNMP MIB was found.
- Source: https://teradekdev.com/docs/api-reference

## Brompton

- PEN: 56632
- Notes: Tessera processors document HTTP on port 80 and Telnet on port 23. The IP control API returns device serial, firmware, and temperature. Syslog is also documented. No SNMP MIB was found.
- Source: https://www.bromptontech.com/online-help/Content/Tessera%20User%20Manual/03.%20Feature%20Topics/13.2.7%20-%20IP%20Control.htm
- Source: https://dl.bromptontech.com/tessera/docs/TesseraIPControlAPI3_5_2_r2.pdf

## Colorlight

- PEN: 61314 is Colorlight Cloud Tech Ltd.
- Notes: Colorlight developer documentation publishes an HTTP API on port 8086. No Colorlight SNMP MIB was found.
- Source: https://developer.colorlightcloud.com/CLTServer/en/intro.html

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.
