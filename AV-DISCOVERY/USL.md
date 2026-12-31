# USL

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## JSD-100 cinema sound processor

- PEN: 38012
- sysObjectID: 1.3.6.1.4.1.38012, shown in the manual walk as enterprises.38012
- sysDescr pattern: digital cinema sound processor
- Model OID: 1.3.6.1.4.1.38012.1.1.0 modelNumber
- Serial OID: 1.3.6.1.4.1.38012.1.2.0 serialNumber
- Firmware OID: 1.3.6.1.4.1.38012.1.4.0 picVer, with DSP versions at .1.5.0 and .1.6.0
- MAC OID: not published in the sources checked
- Other useful OIDs: host name .2.1.0; fader .4.3.0; mute .4.4.0. The MIB is USL-JSD100-MIB, added as U/USL Inc/USL-JSD100-MIB.mib.
- SNMP versions: the manual walk uses SNMPv1. Control and traps are documented as not supported.
- Notes: The manual walk uses community public. That walk is an example, not a stated factory default. Read and write community strings are limited to 8 characters. The device serves the MIB at http://JSD-100/JSD100.MIB. The public copy used here is the 2012-07-02 MIB from the USL FTP mirror.
- Source: https://www.qscaudio.com/resource-files/productresources/dn/usl/usl_jsd-100/q_dn_usl_jsd_100_manual.pdf
- Source: https://hallikainen.org/usl/ftp.uslinc.com/Products/JSD-100/Documents/Technical/SnmpMib/USL-JSD100-120702.zip

## JSD-60 cinema sound processor

- PEN: 38012
- sysObjectID: USL, which the sample walk equates with the enterprise root
- sysDescr pattern: digital cinema sound processor
- Model OID: 1.3.6.1.4.1.38012.1.1.0 ModelNumber. The 2019-07-12 sample walk shows USL JSD-60D.
- Serial OID: 1.3.6.1.4.1.38012.1.2.0 SerialNumber
- Firmware OID: 1.3.6.1.4.1.38012.1.4.0 PicVer
- MAC OID: not published in the sources checked
- Other useful OIDs: same numeric tree as JSD-100. The published JSD-60 MIB uses uppercase descriptors and failed smilint, so the MIB file was not added. The OIDs are recorded as web-documented rows.
- SNMP versions: the sample walk uses SNMPv1 and community public. That is an example from the walk file.
- Notes: The JSD-60 manual says the MIB is served at http://JSD-60/JSD60.MIB and that status can be polled.
- Source: https://hallikainen.org/usl/ftp.uslinc.com/Products/JSD-60/Documents/Technical/SNMP/USL-JSD60-MIB_190712.txt
- Source: https://hallikainen.org/usl/ftp.uslinc.com/Products/JSD-60/Documents/Technical/SNMP/SampleWalk.190712.txt
- Source: https://www.qscaudio.com/resource-files/productresources/dn/usl/usl_jsd-60/q_dn_usl_jsd_60_usermanual.pdf

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.
