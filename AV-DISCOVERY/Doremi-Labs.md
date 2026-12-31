# Doremi Labs

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## DCP-2000, ShowVault, IMS, and related cinema servers

- PEN: 24391
- sysObjectID: product registration nodes are published, including DCP-2000 at 1.3.6.1.4.1.24391.3.1.1.1.1.1.1 and ShowVault at .3. A live sysObjectID value was not published in the sources checked.
- sysDescr pattern: not published in the sources checked
- Model OID: 1.3.6.1.4.1.24391.4.1.2.1.0 dcpIDProductName
- Serial OID: 1.3.6.1.4.1.24391.4.1.2.2.0 dcpIDSerialNumber
- Firmware OID: 1.3.6.1.4.1.24391.4.1.2.4.0 dcpIDFirmwareVersion. Software version is .2.3.0 and decoder version is .2.5.0.
- MAC OID: not published in the sources checked
- Other useful OIDs: full extracted index is in OID/D/Doremi Labs/OIDS.csv. The SNMP description lists fans, temperatures, voltages, storage, and traps.
- SNMP versions: the description says the agent supports v1, v2c, and v3, and is configured for version 1 only until the configuration file is changed.
- Notes: The agent is documented as present and enabled by default. MIB files are stored on the server at /doremi/etc/snmp/. Public pastes of DOREMI-HQ-REG-MIB and DOREMI-DC-DCPLAYER-MIB compiled with pysmi. Both files state that redistribution is not permitted, so the MIB files were not added. smilint reported revision-order and textual-convention warnings.
- Source: https://smart-story.ru/files/products/multimedia/mediaplayers/Dolby/Dolby_ShowVault-IMB2K4/Docs/Dolby_Doremi_Digital_Cinema_Server_MIB_and_SNMP_Description_000494_v1_2.pdf
- Source: https://pastebin.com/JrPJgbj7
- Source: https://pastebin.com/Tws2dxe1

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.
