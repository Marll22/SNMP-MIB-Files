# Kayenne and Karrera v7 public community procedure, and Menu Panel Processor Windows SNMP

SNMP identification notes for ServiceNow Discovery. Pull request #14 head `e28abec0` was current before this commit. That branch indexed Juniper chassis traps and Arris TI manufacturing objects, and updated `OID/README.md`. This commit does not change those files, Ross MIB files, or `OID/README.md`.

## Kayenne public community procedure

- PEN: 4947.
- The Kayenne installation and service manual says that if the operator is not using the `public` community, the community name to be used is entered. Up to three trap destination IP addresses can be entered. SNMP configuration fields stay grayed out without a valid license.
- The same manual lists SNMP v1 and SNMP v2c.
- An earlier Kayenne row said no factory community default was printed. The fetched Kayenne manual text does print the public community procedure. Use community `public` only as that documented procedure, and confirm the live community on the frame web page.
- Source: https://manualzz.com/doc/65926060/grass-valley-kayenne-installation-and-service-manual

## Karrera K-Frame installation manual v7.0

- PEN: 4947.
- Manual 071-8880-04 for software version 7.0 says the same procedure: enable SNMP, enter up to three trap destination IP addresses, and if the `public` community is not used, enter the community name. SNMP fields stay grayed out without a valid license.
- The manual lists SNMP v1 and SNMP v2c.
- The Menu Panel Processor, the PC running the Menu application, can be monitored separately with the built-in Windows SNMP agent. The manual says no unique Grass Valley MIB entries or traps are available for that PC.
- Source: https://wwwapps.grassvalley.com/docs/Manuals/switchers/karrera/071-8880-04_Karrera_Inst_Service_Manual_v7.0.pdf

## ServiceNow use

Classify a Kayenne or Karrera frame only after the SNMP license is present and a walk shows the Grass Valley switcher tree. Do not classify the Menu Panel Processor from the frame MIBs.
