# Avocent

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

Avocent console servers and KVM switches are stored in this repository under `C/Cyclades`, because the ACS product line came from Cyclades and later Vertiv. The IANA enterprise number is 10418, Avocent Corporation.

## ACS 6000 console servers

- PEN: 10418
- sysObjectID: LibreNMS matches prefix `.1.3.6.1.4.1.10418.16`. The ACS-MIB product nodes are acs6016 `1.3.6.1.4.1.10418.16.1.1`, acs6032 `.16.1.2`, acs6048 `.16.1.3`, acs6004 `.16.1.4`, and acs6008 `.16.1.5`. The MIB comment says each product reports its unique acsProducts identifier in sysObjectID.
- sysDescr pattern: LibreNMS also matches sysDescr regex `/^Avocent/` and `/^AlterPath/`.
- Model OID: acsProductModel `1.3.6.1.4.1.10418.16.2.1.2`
- Serial OID: acsSerialNumber `1.3.6.1.4.1.10418.16.2.1.4`
- Firmware OID: acsFirmwareVersion `1.3.6.1.4.1.10418.16.2.1.7`
- MAC OID: not published as a private object in the sources checked
- Other useful OIDs: acsHostName `1.3.6.1.4.1.10418.16.2.1.1`; bootcode `1.3.6.1.4.1.10418.16.2.1.6`; power supply states `.16.2.1.8.2` and `.16.2.1.8.3`.
- SNMP versions: not restated in this pass beyond the MIB and LibreNMS detection.
- Notes: `C/Cyclades/ACS-MIB.mib` and `PM-MIB.mib` are already in the repository. A LibreNMS copy of ACS-MIB differs only in comment punctuation and was not used to replace the repository file.
- Source: `C/Cyclades/ACS-MIB.mib`
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/avocent.yaml

## ACS 8000 console servers

- PEN: 10418
- sysObjectID: product nodes under `1.3.6.1.4.1.10418.26.1`: acs8048 `.1`, acs8032 `.2`, acs8016 `.3`, acs8008 `.4`, acs808 `.5`, acs804 `.6`, acs802 `.7`.
- sysDescr pattern: not published in the sources checked
- Model OID: acsProductModel `1.3.6.1.4.1.10418.26.2.1.2`
- Serial OID: acsSerialNumber `1.3.6.1.4.1.10418.26.2.1.4`
- Firmware OID: acsFirmwareVersion `1.3.6.1.4.1.10418.26.2.1.7`
- MAC OID: not published as a private object in the sources checked
- Other useful OIDs: acsHostName `1.3.6.1.4.1.10418.26.2.1.1`; bootcode `.26.2.1.6`.
- SNMP versions: the ACS 800/8000 installer guide documents SNMP v1/v2 and v3, MIB-II, and the enterprise MIB.
- Notes: The guide says the enterprise MIB files are on the appliance at `/usr/local/mibs/ACS8000-MIB.asn` and `/usr/local/mibs/ACS8000-TRAP-MIB.asn`, and also at Vertiv. The public v2.0.3 zip `SW0322-ACS8000-MIB_v2.0.3.zip` contains ACS8000-MIB revision 2.0.2, last updated October 2017. After comment and line-ending normalization, that file matches `C/Cyclades/ACS8000-MIB.mib`. The Vertiv download page lists later firmware releases, but those MIB downloads required a partner account in this pass. A LibreNMS issue records the same serial and firmware OIDs.
- Source: https://www.vertiv.com/globalassets/shared/avocent-acs-8000-installer-userguide.pdf
- Source: http://downloads2.vertivco.com/SerialACS/ACS8000/v2.0.3/SW0322-ACS8000-MIB_v2.0.3.zip
- Source: https://github.com/librenms/librenms/issues/9069

## MergePoint Unity KVM

- PEN: 10418
- sysObjectID: LibreNMS matches `.1.3.6.1.4.1.10418.18.1`
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: the repository already contains `C/Cyclades/DELLRCSG2-TRAP-MIB.mib` under `1.3.6.1.4.1.10418.18`. That trap MIB is not the same object as the LibreNMS sysObjectID `.18.1`.
- SNMP versions: the MergePoint Unity installer guide says the switch answers SNMP on UDP port 161 when SNMP is enabled, and that managers can read MIB-II and the public portion of the enterprise MIB.
- Notes: The guide says the trap MIB can be saved from the appliance. Vertiv lists a TRAP-MIB download dated July 9, 2014, behind the partner download page. No public MergePoint Unity MIB file was retrieved in this pass. Community names are configured on the appliance; the guide says the read and write strings cannot be left blank and does not state a factory default.
- Source: https://www.vertiv.com/495a34/globalassets/shared/vertiv-avocent-mergepoint-unity-kvm-over-ip-and-serial-console-switch-installer-user-guide.pdf
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/avocent-mp.yaml

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware. ACS 6000 and ACS 8000 use different private trees, so the pattern must select the tree from sysObjectID.
