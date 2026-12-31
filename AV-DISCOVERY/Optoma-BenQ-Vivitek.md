# Optoma, BenQ, and Vivitek

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## Optoma

- PEN: not confirmed in this pass
- Notes: Optoma Management Suite is the documented fleet-management product. No public Optoma projector MIB or sysObjectID was found.
- Source: https://www.optomausa.com/product/optoma-management-suite

## BenQ

- PEN: 3797 is registered to BENQ Corporation
- Notes: The BenQ network operation guide documents web control, Crestron eControl, and PJLink. It does not document SNMP. BenQ DMS and MDA are the documented management tools. No public BenQ projector MIB was found.
- Source: https://esupportdownload.benq.com/esupport/Projector/UserManual/Projector_um_User%20Manual_20120920_123347Network-Operation-LAN1_EN.pdf
- Source: https://www.benq.com/en-us/business/resource/trends/lan-control-for-projectors.html

## Vivitek

- PEN: not confirmed in this pass
- Notes: A Vivitek projector manual documents SNMP sysLocation, sysName, and sysContact fields, plus AMX discovery. The DU7099Z/DU7299Z communication manual documents RS-232 and Telnet on TCP 7000, not a vendor MIB. No public Vivitek projector MIB or numeric private OID was found.
- Source: https://www.manualsdir.com/manuals/859124/vivitek-4000-lumen-full-hd-ultra-short-throw-projector.html?page=47
- Source: https://www.vivitekusa.com/_gendownloads/0924cbcf-663d-402e-a687-845269dd4b0c/DU7099Z_DU7299Z_%20Serial%20and%20IP%20Communications.pdf

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.
