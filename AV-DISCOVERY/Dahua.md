# Dahua

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## DVR, NVR, and IPC devices

- PEN: IANA 37496 is Zhejiang Dahua Technology. The repository MIB places `dahua` at enterprises 1004849. IANA does not list 1004849.
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: `1.3.6.1.4.1.1004849.2.1.2.6` (`deviceType`)
- Serial OID: `1.3.6.1.4.1.1004849.2.1.2.4` (`serialNumber`)
- Firmware OID: `1.3.6.1.4.1.1004849.2.1.2.5` (`systemVersion`)
- MAC OID: not published in the sources checked
- Other useful OIDs: device class `.2.1.2.7`; machine name `.2.1.2.9`. Product nodes are DVR `.2.10.1`, NVR `.2.10.2`, and IPC `.2.10.3`.
- SNMP versions: not published in the sources checked
- Notes: The repository already contains `D/Dahua/DAHUA-SNMP-MIB.mib`. The LibreNMS copy differs only by trailing commas in four SEQUENCE definitions. `smilint -l 3` reports syntax errors in the repository copy, so it was left unchanged. Dahua Product Management Information Library V1.2 publishes the same root `1.3.6.1.4.1.1004849.2`.
- Source: https://france.dahuatech.com/upload/fifth/Dahua%20Product%20Management%20Information%20Library%20.pdf
- Source: D/Dahua/DAHUA-SNMP-MIB.mib
- Source: https://www.iana.org/assignments/enterprise-numbers/

## ServiceNow use

Probe the `1004849` tree only after a walk confirms it. Do not classify from IANA PEN 37496 until a walk shows that enterprise number.
