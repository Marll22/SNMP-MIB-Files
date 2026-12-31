# Uniview

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## NVRs and cameras

- PEN: IANA 39747 is Zhejiang Uniview Technologies. The repository NVR MIB uses enterprises 25506, which IANA assigns to H3C.
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not a separate scalar. `univiewSystemInfo` `1.3.6.1.4.1.25506.20.1` returns a string that includes `DevModel`.
- Serial OID: the same system-info string includes `DevSeqNumber`.
- Firmware OID: the same system-info string includes `SoftwareVersion`.
- MAC OID: not published in the sources checked
- Other useful OIDs: IPC info `.20.4` returns camera model and software strings. Runtime, memory, and CPU objects are `.20.6`, `.20.7`, and `.20.8`. Index is `OID/U/Uniview/OIDS.csv`.
- SNMP versions: camera FAQ says SNMPv3 is the default and SNMPv2 is optional. NVR note documents enabling SNMP under Setup, Platform, SNMP.
- Notes: Camera FAQ says the default SNMPv2 read-only community is `public`. A 2025 IP Cam Talk walk shows the same string objects on a later NVR. The repository already contains `U/Uniview/UNIVIEW-TEC-NVR-MIB.mib`. `smilint -l 3` reports a missing MODULE-IDENTITY clause.
- Source: https://www.univiewtechnology.com/wp-content/uploads/2024/12/TN1034-POS-and-SNMP.pdf
- Source: https://www.uniview.com/id/Support/Download_Center/FAQ/IPC/201906/877534_388513_0.htm
- Source: U/Uniview/UNIVIEW-TEC-NVR-MIB.mib

## ServiceNow use

Parse model, serial, and firmware from the system-info string after a walk confirms `1.3.6.1.4.1.25506.20.1`. Do not treat PEN 25506 as an IANA Uniview registration.
