# GE MDS, Nera, and other satcom follow-ups

SNMP identification notes for ServiceNow Discovery.

## GE MDS / Microwave Data Systems

- PEN: 4130
- sysObjectID: not published as a fixed value in the sources checked
- Model OID: not published as a dedicated scalar in the stored index. `mSysProductConfiguration` is `1.3.6.1.4.1.4130.10.1.1.1.2.3`.
- Serial OID: `mSysSerialNumberCore` `1.3.6.1.4.1.4130.10.1.1.1.2.1` and `mSysSerialNumberPlatform` `.2.2`. Radio serial columns include `mIfLnSerialNumber` `1.3.6.1.4.1.4130.10.2.5.1.2.1.1.5` and `mIfLwSerialNumber` `1.3.6.1.4.1.4130.10.2.6.1.2.1.1.5`.
- Firmware OID: `mSysVersion` `1.3.6.1.4.1.4130.10.1.1.1.2.7.1.2`
- Other useful OIDs: `mSysTemperature` `1.3.6.1.4.1.4130.10.1.1.1.2.6`
- Notes: The repository already stores the twelve MDS Orbit modules under `G/GE MDS` and indexes them in `OID/G/GE MDS/OIDS.csv`. The LibreNMS copies match those stored files byte for byte. mibdump compiled the set. Some modules report smilint issues, including revision dates and unrestricted index sizes. The stored files were left unchanged. No MIB file was added in this pass.
- Source: G/GE MDS/MDS-SYSTEM-MIB.mib
- Source: https://github.com/librenms/librenms/tree/master/mibs/gemds

## Nera and Nera Satcom

- PEN: 2378 Nera. 3286 Nera Satcom AS.
- Notes: Oracle Unified Assurance lists Nera fault support for `MWRM2-NMS-MIB` under microwave-radio-2 `1.3.6.1.4.1.2378`. The Ceragon NetMaster guide says the NetMaster SNMP agent supports MIB-II, Entity-MIB, and MWRM2-NMS-MIB, and that `netmasterHWinventorySerialNo` holds hardware serial numbers. The printed OID in that guide is redacted as `[Link]`, so no numeric serial OID is recorded here. Ceragon radio serials remain under PEN 2281. The Nera SatLink manual says SNMP management is supported and refers the reader to the system operator for MIB details. No public Nera MIB file was retrieved.
- Source: https://docs.oracle.com/en/industries/communications/unified-assurance/7.0/device-support/device-support-overview.html
- Source: https://www.scribd.com/document/762880706/Ceragon-NetMaster-User-Guide-R23B00-Rev-A
- Source: https://www.manualslib.com/manual/1622715/Nera-Satlink-Series.html

## Swedish Microwave

- PEN: 65694
- Notes: Product monitoring pages document Modbus RTU over RS-485, including serial number and software version in the monitor examples. The checked pages do not document SNMP. No public MIB was found.
- Source: https://smw.se/our-services/monitoring-control

## Jersey Microwave, TRAK Microwave, and Optimal Satcom

- Jersey Microwave PEN: 64530. Datasheets list RS-485 and Ethernet monitoring. No public MIB or product OID was found.
- TRAK Microwave PEN: 21599. No public MIB or product OID was found.
- Optimal Satcom PEN: 31064. No public MIB or product OID was found.
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## Advantech Wireless

- PEN: 55860. Advantech Co., Ltd. PEN 10297 is the automation registration, not the wireless satcom registration.
- Notes: The existing AMT modem row records MIB-II only. SatService driver pages for Advantech SSPB SNMP and GCP say the driver reads serial and software version over SNMP on port 161, with default community `public`. Those pages do not print numeric OIDs. No Advantech Wireless MIB file was retrieved.
- Source: https://satservicegmbh.de/files/satnms/doc/MNC/manual/device-driver-descriptions-advantech-sspb-snmp.html

## ServiceNow use

For GE MDS, query the stored serial and firmware objects after a walk confirms the Orbit tree. For Nera NetMaster, use ENTITY-MIB serial only when a walk shows `entPhysicalSerialNum` is populated. Do not invent numeric OIDs from redacted guide text.
