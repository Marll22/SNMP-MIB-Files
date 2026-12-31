# Pakedge and Araknis

SNMP identification notes for ServiceNow Discovery. Every OID below is taken from the cited source.

## Pakedge P20 / P20E / P2E PDU

- PEN: 39221
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: a Home Assistant community post uses outlet OIDs `1.3.6.1.4.1.39221.3.2.1.1.0` through `.20.0`, group A current `1.3.6.1.4.1.39221.3.1.3.0`, group B current `.3.1.4.0`, temperature `.3.1.5.0`, and optional humidity `.3.1.7.0`. Later posts say the same outlet OIDs worked on P2E units.
- SNMP versions: the P20/P20E user guide documents an SNMP agent and does not name v1/v2c/v3 separately.
- Notes: The P8 and P20/P20E guides say the MIB file is downloaded from the device System Control page with Get SNMP MIB File. SNMP community choices printed in the guide are Public for read-only and Private for read-write. A public copy of the device MIB was not retrieved. The community OIDs are indexed in `OID/P/Pakedge/OIDS.csv` as web-documented rows.
- Source: https://adeogroup.it/sites/default/files/prodotti_allegati_pubblici/pakedge_user_manual_p20e.pdf
- Source: https://community.home-assistant.io/t/configuration-pakedge-control4-p20-and-p20e-integration/815750

## Pakedge MS switches

- PEN: 39221
- sysObjectID: the MS Series CLI guide example for MS-1212 prints System Object ID `1.3.6.1.4.1.39221.1.1`
- sysDescr pattern: the same example prints `MS-1212 Gigabit Ethernet POE Switch(12 GE + 2 XE), 0.01.0.100045, Linux 3.6.5`
- Notes: The CLI guide lists private MIBs including `PAKEDGE-SWITCHING-MIB`, `PAKEDGE-POWER-ETHERNET-MIB`, and `PAKEDGE-BOXSERVICES-PRIVATE-MIB`. The switch SNMP agent complies with SNMP versions 1, 2c, and 3. Public copies of those MIB files were not retrieved.
- Source: https://www.ambertech.com.au/Documents/BRAND%20Documents%202018%20onwards/Pakedge/MS%20Series/ms-series-pakedge-cloud-managed-switches-command-line-interface-guide-rev-b.pdf

## Araknis managed switches

- PEN: 46419
- sysObjectID: not published in the sources checked
- Notes: Araknis managed-switch manuals document SNMP v1, v2c, and v3. The AN-300 manual prints default read community `public` and default write community `private`, and says SNMP must be enabled first. The 920 switch guide says community view must be filled or no access is granted. No public Araknis MIB file was found.
- Source: https://www.snapav.com/wcsstore/ExtendedSitesCatalogAssetStore/attachments/documents/Networking/ManualsAndGuides/AN-300-SW_Manual.pdf
- Source: https://docs.control4.com/docs/product/araknis-managed-switches/manual/english/latest/araknis-managed-switches-manual-rev-d.pdf
- Source: https://docs.control4.com/docs/product/araknis-920-switch/user-guide/english/latest/araknis-920-switch-user-guide-rev-b.pdf

## ServiceNow use

Enable SNMP on Pakedge PDUs and Araknis switches before Discovery. Classify Pakedge MS-1212 switches with the printed sysObjectID. Classify P20-series PDUs from PEN 39221 together with a walk of the outlet tree after confirming those objects respond.
