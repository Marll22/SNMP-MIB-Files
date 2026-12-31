# Verint and Witness Systems

SNMP identification notes for ServiceNow Discovery. Numeric OIDs are recorded only when a checked source published them or when a committed MIB resolved them.

## Nextiva S1800e encoders

- PEN: 1815. IANA lists Verint Systems, Inc., formerly Witness Systems, Inc. IANA also lists 24230 as Verint Systems Canada Inc. and 50177 as Nextiva. Do not classify a Nextiva encoder from PEN 50177 unless a walk returns that enterprise.
- Notes: The S1800e user guide says the devices are SNMP-compliant and that the MIB can be downloaded from Configuration > SNMP with Download Verint SNMP MIBs. The guide names a coldStart trap and three Verint traps: `edVinMediaStateAnalogNotif` for analog video connect or disconnect, `edDigitalinPinStateNotif` for a dry-contact change, and `edVinCamtampOofAlarmStateNotif` for out-of-focus. It does not print numeric trap OIDs. The guide documents SNMPv3 user name, MD5 or SHA authentication, and DES or AES privacy. A public Nextiva MIB file was not retrieved. The S5503 page repeats the same trap names.
- SNMP versions: the guide documents community name and SNMPv3 authentication and privacy. It does not print a default community.
- Source: https://www.manualslib.com/manual/2121365/Verint-Nextiva-S1800e-Series.html
- Source: https://www.manualshelf.com/manual/verint/nextive-s5503/1-user-guide-english/page-106.html

## Witness ContactStore

- PEN: 1815.
- Serial OID: `witscsSerial` `1.3.6.1.4.1.1815.1.1.1.2`. The public `WITS-CS-MIB` text describes this as the ContactStore serial number. `snmptranslate` resolved that OID.
- Firmware OID: `witscsVersion` `1.3.6.1.4.1.1815.1.1.1.3`, described as the ContactStore software version.
- Other useful OIDs: `witscsMajorAlarms` `1.3.6.1.4.1.1815.1.1.1.6.1`. Channel state is `witscscmChannelState` `1.3.6.1.4.1.1815.1.1.2.1.2.1.4`. Root disk space is `witscscmRootSpace` `1.3.6.1.4.1.1815.1.1.2.4.1`.
- Notes: Public copies of `WITS-PRODUCTS-MIB`, `WITS-CSFAMILY-MIB`, and `WITS-CSCM-MIB` passed `smilint -l 3`, compiled with mibdump, and translated with snmptranslate. They were committed under `V/Verint/`. `WITS-CS-MIB` was not committed because `smilint -l 3` reported that `witscsAlarmIndex` uses `Integer32 (1..999999999999)`, which exceeds Integer32. `WITS-TRAP-MIBv1` was not committed because it imports `RFC-1215`. These modules describe ContactStore recording servers, not Nextiva S1800e encoders.
- Source: https://github.com/TechBjumper/mibs/blob/main/WITS-CS-MIB.mib
- Source: https://github.com/TechBjumper/mibs/blob/main/WITS-CSCM-MIB.mib
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## Classification

Classify a ContactStore from enterprise 1815 together with `witscsSerial` or `witscscmChannelState` after a walk. Do not treat a Nextiva encoder as a ContactStore from the trap names alone. Do not use PEN 50177 as the Nextiva encoder enterprise unless the device returns it.
