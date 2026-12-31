# Luxul

SNMP identification notes for ServiceNow Discovery. Values below are taken from the cited sources.

## AMS and XMS managed switches

- PEN: 42010 is the IANA registration for Luxul Corporation. The public switch MIB files place `luxl` at `{ enterprises 6603 }`, which IANA assigns to Vitesse Semiconductors. Discovery should treat 6603 as the MIB root printed in those files, and should not assume a walk returns 42010.
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: luxlFirmwareStatusImageVersion `1.3.6.1.4.1.6603.1.28.1.3.1.1.4`
- MAC OID: not published in the sources checked
- Other useful OIDs: luxlSwitchMgmt `1.3.6.1.4.1.6603.1`; PoE module luxlPoeMib `1.3.6.1.4.1.6603.1.43`; power-supply state luxlSysutilStatusPowerSupplyState `1.3.6.1.4.1.6603.1.24.1.3.2.1.3`. A public monitoring note says AMS switches also answer standard IF-MIB and POWER-ETHERNET-MIB.
- SNMP versions: Luxul switch documentation describes SNMP configuration. A public AMS-1208P monitor uses SNMPv2c.
- Notes: Legrand AV publishes `LUXL_MIBs_ALL.zip` and `LUXL_MIBs_POE.zip` for AMS-2600, AMS-4424P, AMS-2624P, AMS-1816P, AMS-1208P, XMS-7048P, XMS-5248P, XMS-2624P, and XMS-1208P. 63 modules passed smilint level 3 and compiled with pysmi, and are stored under `L/Luxul/`. `LUXL-TC.mib` failed smilint level 3 because DISPLAY-HINT `2x` is invalid and the SMIv2 module has no MODULE-IDENTITY. That file was not committed. Other modules import LUXL-TC. The MIB headers carry a Vitesse copyright notice.
- Source: https://res.cloudinary.com/avd/raw/upload/v1603910569/Resources/Luxul/Switches/Installation%20and%20Connection/LUXL_MIBs_ALL.zip
- Source: https://res.cloudinary.com/avd/image/upload/v132796116/Resources/Luxul/Switches/Installation%20and%20Connection/Luxul_Page-Switch_SNMP_MIBs.pdf
- Source: https://github.com/dougschaefer6/swamp-luxul-switch

## ServiceNow use

After a walk, classify on the enterprise root the device actually returns. Use the firmware image version column and standard IF-MIB counters when those objects are present. Do not invent a sysObjectID that the sources did not print.
