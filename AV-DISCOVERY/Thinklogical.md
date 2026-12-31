# Thinklogical

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## TLX matrix switches

- PEN: 17658 (`Thinklogical, Inc`, formerly Logical Solutions Inc.)
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: trap manual Rev J publishes SFP traps under `1.3.6.1.4.1.17658.2.2.2.0`. High temperature alarm begin is `.1` and clear is `.2`. SFP removed is `.41` and inserted is `.42`. Switch hardware alarms are under `1.3.6.1.4.1.17658.3.14.0`. TLX12/TLX24 power-supply failure begin is `.1` and clear is `.2`. Low fan speed begin is `.5`. Numeric trap OIDs from that manual are in `OID/T/Thinklogical/OIDS.csv`.
- SNMP versions: TLX80 manual says the switch supports SNMPv2c and SNMPv3 USM.
- Notes: TLX FAQ says the community strings are `router-public` and `router-private`, not `public` and `private`. Interface manual Rev H names MIB files `LSI-ROOT.mib`, `LSI-ROUTER-API-INTERFACE.mib`, `LSI-SFP.mib`, and `LSI-TLXSWITCH.mib`, and says those files are on the switch at `/usr/share/snmp/mibs/`. thinklogical.com/downloads listed manuals in this pass and did not list the MIB files. Guessed MIB URLs returned 404. ftp.thinklogical.com did not respond. GitHub code search for `LSI-TLXSWITCH` and `LSI-VXROUTER` returned no file. VX/HDX manuals name `LSI-VXROUTER` or `LSI-HDXROUTER` and the same FTP site.
- Source: https://www.thinklogical.com/wp-content/uploads/2018/01/Manual_TLX_Matrix_Switch_SNMP_Traps_Rev_J.pdf
- Source: https://www.thinklogical.com/wp-content/uploads/2018/01/Manual_TLX_Matrix_Switch_Interfaces_Rev_H.pdf
- Source: https://thinklogical.com/wp-content/uploads/2018/01/Manual_TLX_Matrix_Switch_FAQ_Rev_D.pdf
- Source: https://www.thinklogical.com/wp-content/uploads/2018/01/Manual_TLX80_Rev_G.pdf

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. Use the trap OIDs for event mapping after a walk confirms the switch is a TLX. Do not invent inventory OIDs until a MIB file is obtained.
