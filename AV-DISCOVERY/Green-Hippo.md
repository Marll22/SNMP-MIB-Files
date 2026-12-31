# Green Hippo

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## Estuary

- PEN: not confirmed in this pass
- Notes: The Estuary manual says SNMP can be enabled under Settings, System Services, SNMP. The operator enters a community string, manager address, and agent port, and can download the MIB from the device. SNMP is documented as read-only. No public Estuary MIB file or numeric OID was found.
- Source: https://www.manula.com/manuals/green-hippo/estuary/1.0.1.3/en/topic/snmp

## Hippotizer

- Notes: Green Hippo documents a REST API and HippoNet API for Hippotizer. No Hippotizer SNMP MIB was found in this pass.
- Source: https://www.green-hippo.com/hippotizer-key-features/rest-api/

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.
