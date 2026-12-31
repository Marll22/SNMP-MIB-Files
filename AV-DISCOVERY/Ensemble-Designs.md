# Ensemble Designs

SNMP identification notes for ServiceNow Discovery. Values below are taken from the cited sources.

## Avenue frames

- PEN: 19021
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: the Avenue system overview says SNMP reports CPU status, power supply status, cooling, master reference, and per-slot module, signal, and reference status. The overview does not print numeric OIDs. It says traps are not supported.
- SNMP versions: SNMP v1, described as future compatible with SNMP v2
- Notes: Ensemble publishes MIB definition PDFs for modules including 4455, 5400/5405, 7455, and 8500/8400. Those PDFs describe control indexes used by both the serial protocol and SNMP. An ASN.1 MIB file was not found. The support page returned HTTP 500 to one fetch, and the PDF downloads succeeded separately.
- Source: https://www.ensembledesigns.com/file_download/Avenue_System_Overview_R9_sw2214.pdf
- Source: https://www.ensembledesigns.com/file_download/85008400_MIB.pdf

## ServiceNow use

Do not invent Avenue OIDs. Obtain the numeric MIB from Ensemble before building a private-OID pattern.
