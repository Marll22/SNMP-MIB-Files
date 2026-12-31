# Avid

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## NEXIS

- PEN: 526
- sysObjectID: a published NEXIS walk records `1.3.6.1.4.1.8072.3.2.10`
- sysDescr pattern: the same walk records a sysDescr that begins with `Linux`
- Model OID: not published in the sources checked
- Serial OID: the administration guide does not publish a serial OID. Serial numbers are shown in the NEXIS management pages.
- Firmware OID: AvidNEXISVersion `1.3.6.1.4.1.526.20.1.2.0`
- MAC OID: not published in the sources checked
- Other useful OIDs: product name `1.3.6.1.4.1.526.20.1.1.0`; System Director state `.20.2.1.0`; active client count `.20.3.6.0`; highest disk used percentage `.20.4.1.0`. The full web-documented list is in `OID/A/Avid/OIDS.csv`.
- SNMP versions: SNMPv2, read-only
- Notes: SNMP is enabled on the NEXIS SNMP settings page. The default community is `public`. The MIB file downloads from that page. A public copy of the MIB file was not retrieved. Because sysObjectID is the generic net-snmp value, classify with the private product-name OID or sysDescr after a walk.
- Source: https://resources.avid.com/SupportFiles/attach/AvidNEXIS/AvidNEXIS_2025_10_0_Administration_Guide.pdf
- Source: https://kb.avid.com/pkb/sfc/servlet.shepherd/document/download/0696e00000SgmtKAAR?operationContext=S1
- Source: https://resources.avid.com/SupportFiles/attach/AvidNEXIS/AvidNEXIS_2026_6_0_Administration_Guide.pdf

## FastServe Ingest

- PEN: 526
- Notes: The FastServe Ingest administrator guide says SNMP can be enabled, the default community is `public`, and the default trap community is `ro_community` in Version 1. The MIB downloads from the unit. No public FastServe MIB, serial OID, or sysObjectID was retrieved.
- Source: https://resources.avid.com/SupportFiles/attach/FastServe/FastServe_Ingest_AG_v2023.11.2.pdf

## Maestro Graphics

- PEN: 526. IANA 50385 is Maestro Digital Mine, a different organization.
- Notes: The Maestro Graphics administrator guide checked in this pass does not mention SNMP. Do not classify Maestro Graphics from the NEXIS product-name OID.
- Source: https://resources.avid.com/SupportFiles/attach/MaestroGraphics/Maestro_Graphics_AG_v2022.3.8.pdf

## ServiceNow use

Do not classify NEXIS from sysObjectID `1.3.6.1.4.1.8072.3.2.10`. Use the product-name OID `1.3.6.1.4.1.526.20.1.1.0` and the version OID after the device is otherwise identified.
