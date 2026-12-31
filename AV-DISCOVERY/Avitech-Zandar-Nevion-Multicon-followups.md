# Avitech, Zandar, Nevion Multicon, and Hamlet Enterprise notes

SNMP identification notes for ServiceNow Discovery. Numeric OIDs are recorded only when a checked source published them. Pull request #14 head `678774df` was current at the start of this pass. This branch does not change Nevion MIB or OID files, because pull request #14 already updates those files. PESA, NVISION, RFOptic, and the earlier intercom and optical notes were already on the remote branch in `66772dc9`.

## Avitech

- PEN: 18348 and 18355. IANA lists both numbers as Avitech International Corp.
- The Avitech downloads page lists manuals, datasheets, and HTTP command documents for Pacific MS Plus and Sequoia. It says Pacific MS Plus APIs are available on request. The page does not list an SNMP MIB.
- The ASCII Z command guide describes Ethernet and serial control for Pacific, Sequoia, Rainier, and Titan products. The fetched guide text does not mention SNMP.
- No public Avitech MIB, sysObjectID, or numeric private OID was found. Do not classify an Avitech multiviewer from AVTECH Software PEN 20916.
- Source: https://avitechvideo.com/Downloads.html
- Source: http://avitechvideo.com/manuals/ASCII%20Z%20Command%20Reference%20Guide_08162016.pdf
- Source: https://www.iana.org/assignments/enterprise-numbers.txt

## Zandar Technologies

- PEN: 17909. IANA lists Zandar Technologies. IANA 17962 is Zandan, a different registrant.
- 2006 and 2007 product notes say Predator HD multiviewers and Z-Controller support SNMP alarm messaging and SNMP reporting. Those notes do not print a MIB filename, a community default, or numeric OIDs.
- oidref lists enterprise `1.3.6.1.4.1.17909` and shows no published child objects. No public Zandar MIB was found.
- Source: https://www.tvtechnology.com/news/driving-hd-monitoring-forward-with-zandar-at-ibc
- Source: https://oidref.com/1.3.6.1.4.1.17909
- Source: https://www.iana.org/assignments/enterprise-numbers.txt

## Nevion Multicon and VikinX

- PEN: 8768. The existing Nevion OID index already records `1.3.6.1.4.1.8768` as Nevion, formerly Network Electronics. PEN 13130 is Nevion AS.
- The Multicon SNMP data model manual revision 0 prints the supported tree as `1.3.6.1.4.1.8768.1.4`, named `nwork.products.nworktwo`. Under that node it lists bus `(1)`, netInterface `(2)`, router `(3)`, gydaBus `(4)`, module `(5)`, partition `(6)`, level `(7)`, and event `(8)`. The manual says netInterface and event are not in use, gydaBus is internal, and partition is deprecated.
- A module is either a Flashlink card or a VikinX router. The manual prints the walk example `NWORK-MIB::moduleAlarmCount.gyda.1.4`. It does not print the numeric OID of `moduleAlarmCount`.
- VikinX crosspoints are controlled through `crosspointTable`. The manual prints `NWORK-MIB::crosspointInputNum.3.0`. Flashlink matrix levels use the formula `10000 + card position x 10 + matrix subindex`.
- The manual also prints a generic log tree at `1.3.6.1.4.1.8768.4`.
- The Multicon controller manual says the agent supports SNMP v1, v2c, and v3, with user-defined community strings. It does not print a factory community default. When password protection is enabled, the manual says SNMP v1 and v2c access is prevented and only SNMP v3 is allowed.
- GitHub code search for `NWORK-MIB moduleAlarmCount` returned no file. Pull request #14 already updates Nevion MIB and OID files, so this branch does not add a Nevion OID row.
- Source: https://www.manualsdir.com/manuals/782182/nevion-multicon-snmp.html?page=6
- Source: https://www.manualsdir.com/manuals/782182/nevion-multicon-snmp.html?page=8
- Source: https://manualzz.com/doc/7126441/nevion-gyda--vx-slc--vx-mod-system-controller-user-manual

## Hamlet Enterprise VX1

- The Enterprise VX1 operators manual, March 2015, says the SNMP tab enables or disables SNMP alarms and sets trap destination IP addresses. The specification lists SNMP among Ethernet protocols.
- The checked manual pages do not print a community string, a MIB filename, or numeric OIDs. No Hamlet enterprise number was confirmed. The existing Hamlet row already records the alarm and trap behavior.
- Source: https://www.hamlet.co.uk/images/files/manuals/Hamlet%20Enterprise%20operator%20manual%200315.pdf

## ServiceNow use

Record Avitech and Zandar as enterprise roots until a product OID is sourced. Classify a Multicon controller from the printed tree `1.3.6.1.4.1.8768.1.4` only after a walk confirms that tree. Do not invent a numeric OID for `moduleAlarmCount`. Do not change Nevion MIB or OID files on this branch while pull request #14 updates them.
