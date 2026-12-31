# Rane

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source.

## NM 1 network mic preamp

- PEN: objects sit under Peak Audio / CobraNet enterprise 2680, manufacturer extension 7. No separate Rane PEN was found in the IANA file checked.
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- Other useful OIDs: `micPreampGain` `1.3.6.1.4.1.2680.1.2.7.3.1`; `microphoneMute` `.3.2` with instance `.3.2.0` in the RaneNote example; talk, cough, override, and private-mode objects `.3.3` through `.3.10`.
- SNMP versions: RaneNote 161 describes SNMPv1 message construction for the NM 1 and says SNMP uses UDP 161.
- Notes: The NM 1 MIB is printed in RaneNote 161 and in the NM 1 manual. The extracted module `RANE-NM1-MIB-V1` passed `smilint -l 3`, pysmi, and snmptranslate. The published node name `NM1` starts with an uppercase letter. The RaneNote GetRequest example uses community `private`.
- Source: https://www.ranecommercial.com/legacy/pdf/ranenotes/SNMP_Simple_Network_Management_Protocol.pdf
- Source: https://www.ranecommercial.com/legacy/pdf/old/nm1_manual.pdf

## NM 48 and NM 84

- Other useful OIDs: the NM 48 user guide lists channel objects under `1.3.6.1.4.1.2680.1.2.7.1.1`. Mute is `.1.2.<channel>`. NM 84 also lists phantom, line mode, mic gain, line gain, trim, filter, and limiter at `.1.3` through `.1.9`. The same guide says NM 48 SNMP ActiveX control was still pending because CobraNet firmware needed further revisions.
- Notes: No standalone NM 48 or NM 84 MIB file was retrieved. Those OIDs are indexed as web-documented rows.
- Source: https://www.manualshelf.com/manual/rane/nm-48/user-guide-english/page-16.html

## HAL

- Notes: HAL documentation describes TCP/IP ASCII control for AMX, Crestron, and Stardraw. SNMP is not listed in the HAL overview checked.
- Source: https://www.ranecommercial.com/legacy/hal/index.html

## ServiceNow use

Probe CobraNet enterprise 2680 and the Rane manufacturer branch `.1.2.7` only after a walk shows those objects. Use Peak Audio firmware objects already indexed for CobraNet identity when they are populated.
