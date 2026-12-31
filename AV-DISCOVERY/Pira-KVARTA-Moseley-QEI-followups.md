# Pira RDS encoders, Magic RDS 4, KVARTA, Moseley LanLink, and QEI follow-ups

SNMP identification notes for ServiceNow Discovery. Numeric OIDs are from the P132 communication guide, the Magic RDS 4 SNMP guide, and the public KVARTA demo MIB text. No new MIB file was committed in this pass.

## Pira.cz P132 and P332 RDS encoders

- sysDescr pattern: the communication guide says OID `1.3.6.1.2.1.1.1` returns `P132` for both the P132 and the P332.
- Other useful OIDs: `1.3.6.1.2.1.1.5` returns the current PI. `1.3.6.1.2.1.1.6` returns the static PS. `1.3.6.1.2.1.2.2.1.8.5` returns RDS output enabled `1` or disabled `2`. `1.3.6.1.2.1.2.2.1.8.6` returns pilot tone present `1` or not `2`. `1.3.6.1.2.1.2.2.1.5.5` returns RDS level 0 to 255. `1.3.6.1.2.1.2.2.1.9.1` through `.9.4` return minutes since the last data on ports 1 to 4.
- Notes: The guide says the encoder supports SNMP version 1 on UDP port 161, ignores the community string, and must be enabled with `SETSNMP=1`. The listed OIDs reuse standard MIB-II and IF-MIB numbers with RDS meanings. Do not treat `sysName` as a hostname on these encoders. The guide prints object OIDs without an instance suffix. No Pira enterprise number was found in the local IANA list, and no private MIB file was published in the guide.
- Source: https://www.pira.cz/rds/p132com.pdf

## Magic RDS 4

- Notes: Magic RDS 4 runs an SNMP agent for the application and for each encoder connection. The SNMP guide says the enterprise ID is configurable and that a generated MIB must be exported after the enterprise ID or connection OIDs change. The guide screenshot shows example OIDs under `1.3.6.1.4.1.1`, including connection name `1.3.6.1.4.1.1.3.1.0`, RDS level `1.3.6.1.4.1.1.3.3.0`, and current PI `1.3.6.1.4.1.1.3.5.0`. Those screenshot values are examples of a locally assigned enterprise ID. Do not classify Magic RDS from enterprise 1. The guide says scalar instances end in `.0`. Traps are SNMPv1 for connected, disconnected, exception, and resume. Default ports are 161 and 162.
- Source: https://magicrds.com/documents/m4snmp.pdf

## KVARTA RDS Encoder V4 and RF Power Monitor

- PEN: 34565. IANA lists KVARTA SOFT EOOD.
- Model OID: the public demo MIB text assigns `generalModel` to `{ general 10 }`. With `kvarta` under enterprise 36434, `rdsEncoderV4` under `kvarta 2`, and `general` under `rdsEncoderV4 1`, that object is `1.3.6.1.4.1.36434.2.1.10`.
- Firmware OID: `generalVersion` is `{ general 11 }`, which resolves to `1.3.6.1.4.1.36434.2.1.11`.
- Notes: The demo MIB header says RDS ENCODER V4 and SNMP versions 1 and 2c. The same file assigns `kvarta` to enterprise 36434. IANA lists 36434 as Inovit GmbH. Do not classify KVARTA from PEN 36434 alone, and confirm the live enterprise on a walk. The RF Power Monitor manual says the unit stores a MIB file and supports SNMP traps. This pass could not download the demo MIB again because the demo server returned an empty reply, so the MIB was not validated or committed. The KVARTA site returned a Cloudflare challenge to this environment.
- Source: http://demo.kvarta.net:2140/RDS-ENCODER-V4-001-MIB.mib
- Source: https://www.kvarta.net/products/rf-power-monitor
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## Moseley LanLink HS-900D

- PEN: 4866. IANA lists Moseley Associate Inc.
- Notes: The LanLink HS-900D specification lists SNMPv1, SNMPv2, and SNMPv3, MIB II, and an enterprise MIB. No public LanLink MIB file or numeric enterprise OID was retrieved. The quick setup guide names the default LanLink Management System password `admin`.
- Source: https://www.sonifex.com.au/?media_dl=4414
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## QEI ePAQ gateways

- PEN: 57126 and 57131. IANA lists both numbers as QEI, LLC.
- Notes: The ePAQ-9410/9420 datasheet lists SNMP with NTP, PTP, SNTP, and IRIG-B under network and time. The datasheet does not print a MIB filename or numeric OID. No public QEI MIB file was retrieved. These gateways are substation and transmitter-site RTUs rather than audio processors.
- Source: https://www.qeiinc.com/wp-content/uploads/2024/09/6-ePAQ-9410-9420-rev-V-4.8-9-9-2024.pdf

## Orban Optimod 5500 and 9300

- PEN: 41877. IANA lists Orban.
- Notes: The 5500 manual says `orban5500.mib` is installed with PC Remote and that the SNMP agent is disabled by default. The 9300 manual says `orban9300.mib` is installed with PC Remote. The 9400 specification sheet says the MIB ships with the remote-control application and that SNMP is SNMPv2. `ftp://ftp.orban.com/` accepts a directory change into `Optimod SNMP MIB files`, but the data connection returns FTP 425 from this host, so the MIB files were not downloaded. Existing Orban rows and `OID/O/Orban/OIDS.csv` remain the source for 8700 numeric OIDs.
- Source: https://www.manualslib.com/manual/1249715/Orban-Optimod-Fm-5500.html
- Source: https://www.manualslib.com/manual/1274735/Orban-Optimod-Am-9300.html?page=130

## ServiceNow use

Classify a Pira P132 or P332 only after a walk shows sysDescr `P132` and the RDS objects listed above. Do not use sysName as the CI name on those encoders. Classify Magic RDS only from the enterprise ID configured on that installation. For KVARTA, prefer IANA PEN 34565 only after a walk confirms it, because the published RDS Encoder V4 MIB uses 36434. Classify Moseley LanLink from PEN 4866 only after a walk confirms a Moseley sysObjectID. Classify QEI ePAQ-9410 or 9420 only after a walk shows PEN 57126 or 57131.
