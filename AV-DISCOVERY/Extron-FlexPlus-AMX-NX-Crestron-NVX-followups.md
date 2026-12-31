# Extron DMP 128 FlexPlus SNMP defaults, AMX NX SET SNMP example, and Crestron DM NVX snmpallowall default

SNMP identification notes for ServiceNow Discovery. Pull request #14 head `2cf53b37` was current before this commit. That branch changes SVSI MIB files. This commit does not change SVSI MIB files, Extron MIB files, Crestron MIB files, or `OID/README.md`.

## Extron DMP 128 FlexPlus

- PEN: 18026.
- User guide 68-3428-01 Rev. F says SNMP Access default is Disabled. Resetting the read-only community prints `SnmpP*public`.
- Source: https://media.extron.com/public/download/files/userman/dmp_128_flexplus_68-3428-01_F.pdf

## AMX NX-Series NetLinx controllers

- The NX-Series WebConsole and Programming Guide SET SNMP example shows `SNMP Enabled (Y or N)? N`. The same example prints current System Description `NetLinx VxWorks SNMPv1/v2c Agent`, System Contact `AMX LLC`, System Location `Richardson, TX USA`, Read community string `public`, and Write community string `private`. The guide says the master must be rebooted after the new values are entered.
- The official AMX product page lists this programming guide. The full guide PDF used for the SET SNMP text was fetched from a document mirror of that guide.
- Source: https://www.amx.com/en-US/products/nx-3200
- Source: https://dextra.com.mx/img/files/PRODUCTOS/AMX/NX-3200/NX-Series.WebConsole-ProgrammingGuide.pdf

## Crestron DM NVX and DM NAX

- PEN: 3212.
- Security reference guide Doc. 8560H says SNMP is enabled with `snmp enable`. A manager is added with `snmpmanager`, and for SNMPv2 the community name parameter is the SNMP community string. `snmpallowall` default is off. The fetched guide does not print a factory community named `public`.
- Source: https://www.crestron.com/getmedia/30a90f0f-e6d6-4fd5-b1ac-0ea83f13ba81/mg_sr_dm-nvx-systems

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.
