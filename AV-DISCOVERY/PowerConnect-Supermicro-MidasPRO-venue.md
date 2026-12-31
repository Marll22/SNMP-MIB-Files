# Dell PowerConnect, Supermicro switches, Midas PRO, and Fulcrum rechecks

SNMP identification notes for ServiceNow Discovery. Numeric OIDs are from stored modules, LibreNMS discovery files, and `snmptranslate` where noted. Pull request #14 updates Dell MIB and OID files, so this branch does not change those files.

## Dell PowerConnect

- PEN: 674, Dell Inc. The PowerConnect tree is `1.3.6.1.4.1.674.10895`.
- sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.674.10895` and excludes sysDescr `SONiC`.
- Model OID: `productIdentificationDisplayName` `1.3.6.1.4.1.674.10895.3000.1.2.100.1`. `snmptranslate` resolved instance `.0`.
- Serial OID: `productIdentificationSerialNumber` `1.3.6.1.4.1.674.10895.3000.1.2.100.8.1.2`. LibreNMS reads instance `.1`. `snmptranslate` resolved that instance.
- Firmware OID: `productIdentificationVersion` `1.3.6.1.4.1.674.10895.3000.1.2.100.4`. `snmptranslate` resolved instance `.0`.
- Hardware also comes from sysDescr regex in the PowerConnect discovery file.
- Notes: Pull request #14 updates Dell files. This branch does not change them.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/powerconnect.yaml
- Source: D/Dell/DELL-VENDOR-MIB.mib

## Supermicro switches

- sysDescr: LibreNMS matches `/^Supermicro Switch/`, `/^SuperSwitch/`, `/^SSE-/`, and `/^SBM-/`.
- Serial: the switch detection file does not name a serial object. Stored SUPERMICRO-SSM-MIB defines motherboard serial `mbSerialNumber`, which is a server object and was not confirmed for SSE or SBM switches.
- Notes: Supermicro switch modules are already stored under `S/Supermicro`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/supermicro-switch.yaml

## Midas PRO series

- Notes: Midas support describes PRO series remote control as OSC. A community reply records the remote-control server on port 10002, and a later community OSC list uses port 10023. The sources checked do not document SNMP or a PRO series MIB. The existing Behringer / Midas row covers X32, M32, and WING.
- Source: https://github.com/bitfocus/companion-module-requests/issues/371
- Source: https://github.com/muffeeee/midas-pro-series-osc-commands

## Fulcrum Acoustic Driveflex

- Notes: The Driveflex manual and Fulcrum One support pages document Ethernet control, Dante/AES67, and Q-SYS plugin monitoring. The manual text checked in this pass does not mention SNMP. No public Driveflex MIB was found.
- Source: https://support.fulcrum-acoustic.com/docs/driveflex/Driveflex_Manual.pdf
- Source: https://support.fulcrum-acoustic.com/one/amplifiers

## ETC Eos recheck

- Notes: ETC SiteLink monitors Eos consoles with ACN discovery and OSC on port 3037. A 2021 Eos feature request asked for SNMP support. The existing ETC row already records that no ETC SNMP MIB was found.
- Source: https://support.etcconnect.com/ETC/Networking/SiteLink/SiteLink_Eos_Console_Monitoring
- Source: https://community.etcconnect.com/control_consoles/eos-family-consoles/i/feature-requests/snmp-support

## ServiceNow use

Classify Dell PowerConnect switches on prefix `1.3.6.1.4.1.674.10895` and read `productIdentificationSerialNumber.1`. Classify Supermicro switches from the recorded sysDescr patterns and confirm serial on a walk. For Midas PRO, Fulcrum Driveflex, and ETC Eos, use the documented OSC or vendor control path. Those sources do not publish SNMP identity OIDs.
