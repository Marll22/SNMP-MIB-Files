# Extron DMP 128 Plus SNMP defaults, Bose ControlSpace ESP serial control, Ashly ne8800, and Symetrix Prism rechecks

SNMP identification notes for ServiceNow Discovery. Pull request #14 head `2cf53b37` was current before this commit. This commit does not change Extron MIB files, Bose MIB files, or `OID/README.md`.

## Extron DMP 128 Plus

- PEN: 18026.
- User guide 68-2826-01 Rev. N says SNMP Access default is Disabled. SIS command `EP SNMP` resets the read-only community to default and the printed response is `SnmpP*public`. SNMP port map default is 161.
- The Object ID tables in that guide list DSP gain OIDs such as 40000. Those are SIS object IDs, not SNMP OIDs.
- Source: https://media.extron.com/public/download/files/userman/dmp_128_plus_68-2826-01_N.pdf

## Bose ControlSpace ESP-880 and related processors

- PEN: 6036 is Bose Corporation. Videobar SNMP remains a separate product family.
- ControlSpace Serial Control Protocol v5.14.1 lists ESP-880, ESP-1240, ESP-4120, ESP-1600, EX, PowerMatch, and PowerShare serial-over-Ethernet on TCP port 10055. The fetched protocol text does not mention SNMP.
- The ESP-880 installation guide fetched earlier says fixed-I/O ESP processors are set to DHCP. That fetched guide text does not mention SNMP. A later direct download of the same Bose URL returned HTTP 502.
- Source: https://assets.boseprofessional.com/m/3f75dade2573b467/original/ControlSpace-Serial-Protocol-v5-14-1.pdf
- Source: https://assets.bose.com/content/dam/Bose_DAM/Web/pro/global/discontinued_products/dsp/ControlSpace_ESP-880/AM372643_02_Viewable.pdf

## Ashly ne8800, ne4800, and ne4400

- The ne processor operating manual R-10 documents Ethernet control, Protea software, RS-232, and default user ID Admin with no password until one is entered. The fetched manual text does not mention SNMP.
- Source: https://ashly.com/wp-content/uploads/2018/05/Ne-Processors-R10.pdf

## Symetrix Prism 0x0

- The Prism 0x0 Composer help page documents Ethernet control, ARC-WEB, and a published ASCII control protocol. The fetched page does not mention SNMP. Server D100 SNMP remains an iLO function, already recorded.
- Source: https://composer-docs.symetrix.co/hardware/dsp-hardware/Prism_0x0_Hardware.html

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.
