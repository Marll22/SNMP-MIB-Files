# Christie LW555 and LX505 communities, Barco iQ PRO Windows SNMP, Powersoft Verso and SNMP specs, and LivePremier SNMP recheck

SNMP identification notes for ServiceNow Discovery. Pull request #14 head `e28abec0` was current before this commit. That branch changes Christie MIB files, Analog Way MIB files, and the Barco, Christie, and Analog Way OID indexes. This commit does not change those files or `OID/README.md`.

## Christie LW555, LX505/LX605, and L2K1000

- PEN: 25766.
- The LW555 network setup manual says the projector allows Refer read-only access only. Community name refer default is `public`. Trap community default is `public`. Up to 10 trap addresses can be registered.
- The LX505/LX605 network setup manual and the L2K1000 network manual print the same read-only `public` community default, trap community default `public`, and 10 trap-address limit.
- The LX505/LX605 PJ Network Manager manual says the default community name is `public`, and that the default value of those network products is `public`.
- These manuals do not print numeric OIDs.
- Source: https://www.christiedigital.com/globalassets/resources/public/020-000251-christie-lw555-user-manual-network-set-up.pdf
- Source: https://www.christiedigital.com/globalassets/resources/public/020-000236-01-christie-lx505-and-lx605-network-set-up-operation.pdf
- Source: https://www.christiedigital.com/globalassets/resources/public/020-000395-01-christie-l2k1000-user-manual-net.pdf
- Source: https://www.christiedigital.com/globalassets/resources/public/020-000234-01-christie-lx505-lx605-pj-network-manager-user-manual.pdf

## Barco iQ PRO G500 and R500

- The iQ PRO G500 owner's manual page 177 says SNMP uses the Microsoft SNMP service and the extension `IQProSNMP.dll`, registered as `iqpro`. The Security tab default community is `public` and is read-only. Control Server SNMP support must be enabled. The MIB command list on that page names `PROJECTORTYPE` and `SERIALNUMBER` as READ. Numeric OIDs were not printed.
- The R500 user manual page 185 prints the same Windows SNMP procedure and default community `public`. The fetched R500 page names `PROJECTORTYPE` as READ. Numeric OIDs were not printed.
- This Windows Control Server agent is not the ClickShare SNMPv3 agent and not the DP cinema MIB set.
- Source: https://www.manualslib.com/manual/452188/Barco-Iq-Pro-G500.html?page=177
- Source: https://www.manualsdir.com/manuals/52256/barco-r500.html?page=185

## Powersoft SNMP specifications and Verso

- PEN: 55933.
- SNMP specifications revision 1.2 dated 14 September 2021 list starting firmware: Mezzo 1.3.2.2; Quattrocanali, Duecanali DSP, Ottocanali, X Series, T Series, and Loto 1.10.0.68; TTM 1.10.0.112.
- The same document prints the legacy MIB objects `standby`, `overTemperature`, `mainsAlarm`, `hwProtection`, and `hwFault` under `powersoftAmpliStatus`. Those objects were already indexed from the public MIB zip. The specifications PDF does not print a community string.
- The Verso user guide says Verso supports SNMP. The security page `https://<device-IP>/security` turns SNMP on or off and selects the SNMP version. Readable objects named in the guide are System Uptime, Sysname, ETH 1 and ETH 2 connection status, Firmware Version, Hardware Fault, Cloud Connection Status, Power Status, and Temperature Status. Numeric OIDs and a community string were not printed.
- Source: https://www.powersoft.com/api/media/file/PS_SNMP_Specs.pdf?v=ms9fkml6
- Source: https://www.powersoft.com/api/media/file/PS_VERSO_UG.pdf?v=ms9fk956

## Analog Way LivePremier

- PEN: 60391.
- The LivePremier user manual v4.2 prints default IP `192.168.2.140`, subnet `255.255.255.0`, and port 80. Control uses Web RCS, AWJ, and REST. The fetched manual text does not mention SNMP.
- Source: https://s3.eu-west-3.amazonaws.com/aw.store01/Site+Internet/Series/LivePremier/Common/User+Manual/user-manual-LivePremier+v4.2.pdf

## ServiceNow use

Use community `public` for the Christie LW555, LX505/LX605, and L2K1000 projectors after confirming the live community. Treat Barco iQ PRO and R500 SNMP as a Windows Control Server agent with default community `public`, and do not classify those projectors from the ClickShare sysObjectID. Enable Verso SNMP on the security page before expecting a response. Do not classify LivePremier as an SNMP agent from the v4.2 manual.
