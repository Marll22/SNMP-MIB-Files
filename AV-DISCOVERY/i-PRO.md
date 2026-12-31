# i-PRO

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## Network cameras

- PEN: 57501, recorded by IANA as Panasonic i-PRO Sensing Solutions Co., Ltd.
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: 1.3.6.1.4.1.57501.1.2 (`model`)
- Serial OID: 1.3.6.1.4.1.57501.1.3 (`serialNumber`)
- Firmware OID: 1.3.6.1.4.1.57501.1.4 (`firmwareVersion`)
- MAC OID: not published in the sources checked
- Other useful OIDs: manufacturer 1.3.6.1.4.1.57501.1.1. Camera capability tree is under 1.3.6.1.4.1.57501.100, including hour meter .100.1.1.9, temperature sensor .100.1.11, PTZ .100.1.13, and fan state column .100.1.16.2.1.3. Trap event ID is .100.3.2.1. The official camera and trap MIB files failed syntax checks, so those camera objects are indexed as web-documented rows.
- SNMP versions: i-PRO EXTREME series supports GET for v1, v2c, and v3, and v2c traps. WV-SUD638 supports GET for v1 and v2c only.
- Notes: Official camera MIB zip downloaded from the i-PRO SNMP MIB page. `I-PRO-MIB` revision 2022-08-22 passed smilint and pysmi and was added as `I/i-PRO/I-PRO-MIB.mib`. The camera package also shipped an older `I-PRO-MIB` revision 2021-06-21 whose `firmwareVersion` syntax is SIZE (0..255); the 2022 revision uses SIZE (0..47). `I-PRO-CAM-MIB` failed smilint because INTEGER enumerations contain comments, Unsigned32 and Integer32 are not imported, and several table indexes do not resolve. `I-PRO-CAMTRAP-MIB` uses Gauge32 with an enumeration. Those files were not added.
- Source: https://i-pro.com/products_and_solutions/en/surveillance/learning-and-support/device-integration/snmp-mib
- Source: https://i-pro.com/products_and_solutions/en/media/documentation_file/iprocamera_snmp_mib_enpdf

## Network recorders

- PEN: 57501
- sysObjectID: the recorder MIB comment says `iproRecorder` `1.3.6.1.4.1.57501.200.1.1` is for sysObjectID. No live walk was published in the sources checked.
- sysDescr pattern: not published in the sources checked
- Model OID: use the shared `model` object 1.3.6.1.4.1.57501.1.2 when the recorder implements I-PRO-MIB. The recorder MIB itself did not define a separate model scalar in the objects resolved here.
- Serial OID: 1.3.6.1.4.1.57501.1.3 when the recorder implements I-PRO-MIB
- Firmware OID: 1.3.6.1.4.1.57501.1.4 when the recorder implements I-PRO-MIB
- MAC OID: not published in the sources checked
- Other useful OIDs: recorder temperature 1.3.6.1.4.1.57501.200.1.16.1. HDD size objects are under the recorder tree. The official recorder MIB failed smilint because identifiers such as `hddRecRangeOldest` are redefined. The MIB file was not added. Resolved numeric OIDs are in `OID/I/i-PRO/OIDS.csv` as web-documented rows.
- SNMP versions: not published in the recorder sources checked in this pass
- Notes: Recorder MIB zip is published on the same i-PRO SNMP MIB page. Older WJ-ND400, WJ-ND300, WJ-ND200, and WJ-NV200 MIB specification PDFs are also linked there.
- Source: https://i-pro.com/products_and_solutions/en/surveillance/learning-and-support/device-integration/snmp-mib

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.
