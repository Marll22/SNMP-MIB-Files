# Teradici, Scopia, SCALANCE, Phoenix Contact, iBoot, Watchdog, and venue facility devices

SNMP identification notes for ServiceNow Discovery. Modules named here are already stored unless noted. Pull request #14 updates Fortinet, Cambium, and Ubiquiti MIB or OID files, so this branch does not change those files. Numeric OIDs below were resolved with `snmptranslate` or taken from the stored OID indexes and LibreNMS discovery files.

## Teradici PCoIP

- PEN: 25071, Teradici Corporation.
- sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.25071.1`.
- Model OID: LibreNMS reads `pcoipGenDevicesPartNumber` column `1.3.6.1.4.1.25071.1.2.6.1.1.5` instance `.1`.
- Serial OID: `pcoipGenDevicesSerialNumber` column `1.3.6.1.4.1.25071.1.2.6.1.1.7`. LibreNMS reads instance `.1`. The stored Teradici index records that column.
- Firmware OID: `pcoipGenDevicesFirmwareVersion` column `1.3.6.1.4.1.25071.1.2.6.1.1.9`. LibreNMS reads instance `.1`.
- Notes: `snmptranslate` did not adopt the stored PCoIPv2 MIB in this pass because of an index definition error, so the numeric columns come from the stored OID index and the LibreNMS discovery file.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/teradici-pcoip.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/teradici-pcoip.yaml
- Source: `OID/T/Teradici/OIDS.csv`

## Avaya Scopia

- PEN: 903. IANA lists 903 as RAD Vision. LibreNMS labels the OS Avaya Scopia.
- sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.903.31.`.
- Serial OID: no LibreNMS discovery file was present for Scopia in the local copy checked.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/scopia.yaml

## Siemens SCALANCE

- PEN: 4329, Siemens AG.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.4329.6.1.2.1` and `1.3.6.1.4.1.4329.6.1.2.3`.
- sysDescr pattern: LibreNMS discovery regex `/SCALANCE (?<hardware>[^,]+), (?<features>[^,]+)/`.
- Serial OID: `automationSerialNumber` `1.3.6.1.4.1.4329.6.3.2.1.1.3`. LibreNMS reads instance `.0`. `snmptranslate` resolved that instance.
- Firmware OID: `automationSwRevision` `1.3.6.1.4.1.4329.6.3.2.1.1.5`. LibreNMS reads instance `.0`. `snmptranslate` resolved that instance.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/scalance.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/scalance.yaml
- Source: `OID/S/Siemens/OIDS.csv`

## Phoenix Contact switches

- PEN: 4346, Phoenix Contact GmbH & Co. KG.
- sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.4346.11.` or `1.3.6.1.4.1.4346.99.1`.
- Model OID: `issSwitchModelName` `1.3.6.1.4.1.4346.99.1.2.121.128`. LibreNMS reads instance `.0`. `snmptranslate` resolved that instance.
- Serial OID: `issSwitchSerialNo` `1.3.6.1.4.1.4346.99.1.2.121.123`. LibreNMS reads instance `.0`. `snmptranslate` resolved that instance.
- Firmware OID: `issSwitchFWVersion` `1.3.6.1.4.1.4346.99.1.2.121.124`. LibreNMS reads instance `.0`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/phoenixcontact.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/phoenixcontact.yaml

## Dataprobe iBoot PDU

- PEN: 1418, Dataprobe Inc.
- sysObjectID: LibreNMS matches net-snmp `1.3.6.1.4.1.8072.3.2.10` with sysDescr regex `/ibootpdu/`. A LibreNMS recording uses sysDescr `Linux ibootpdu 4.4.9`.
- Model OID: `deviceModelName` `1.3.6.1.4.1.1418.6.1.4`. LibreNMS reads instance `.0`. `snmptranslate` resolved that instance.
- Firmware OID: `firmwareVersion` `1.3.6.1.4.1.1418.6.1.1`. LibreNMS reads instance `.0`.
- Serial OID: LibreNMS discovery does not name a serial object. The stored iBoot PDU MIB names console serial-port settings, not a chassis serial.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/iboot.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/iboot.yaml

## Geist Watchdog

- PEN: 21239. IANA lists 21239 as Vertiv, formerly Geist Manufacturing.
- sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.21239`, excluding IMD products `1.3.6.1.4.1.21239.42.1.52`, `.53`, and `.55`, and excluding sysDescr `RCM-O`.
- Serial OID: LibreNMS reads `climateSerial` `1.3.6.1.4.1.21239.2.2.1.2` instance `.1` from `GEIST-MIB-V3`. `snmptranslate` resolved that instance.
- Firmware OID: `productVersion` `1.3.6.1.4.1.21239.2.1.2`. LibreNMS reads instance `.0`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/geist-watchdog.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/geist-watchdog.yaml

## Schneider PowerLogic

- PEN: 3833, Schneider Electric.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.3833.1.7.255.15`.
- Model OID: `midDeviceName` column `1.3.6.1.4.1.3833.1.7.255.15.1.4.1.1.5`. LibreNMS reads instance `.1`. `snmptranslate` resolved that instance.
- Serial OID: `midSerialNumber` column `1.3.6.1.4.1.3833.1.7.255.15.1.4.1.1.2`. LibreNMS reads instance `.1`. The stored index types that column as INTEGER.
- Firmware OID: `midFirmwareVersion` column `1.3.6.1.4.1.3833.1.7.255.15.1.4.1.1.3`. LibreNMS reads instance `.1`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/powerlogic.yaml

## Microsemi SSU 2000

- PEN: 601. IANA lists 601 as Bancomm. LibreNMS labels the OS Microsemi Synchronization Supply Unit.
- sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.601.3.1.`.
- Serial OID: `inSerial` column `1.3.6.1.4.1.601.3.1.1.1.1.1.5`. LibreNMS reads instance `.1.2`. `snmptranslate` resolved that instance.
- Model OID: LibreNMS combines `inName.1.2` and `inHwPart.1.2`.
- Firmware OID: `inSwPart` column `1.3.6.1.4.1.601.3.1.1.1.1.1.10`. LibreNMS reads instance `.1.2`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/ssu2000.yaml
- Source: `OID/M/Microsemi/OIDS.csv`

## nVent SpectraCool

- PEN: 26609. IANA lists 26609 as Pentair, Inc. LibreNMS labels the OS nVent SpectraCool. The stored MIB is under `P/Pentair`.
- sysObjectID: LibreNMS matches `0.0` with sysDescr regex `/^RTCS version 0x/`.
- Model OID: LibreNMS combines `unitModelNum.0` and `stationName.0`. `unitModelNum` is `1.3.6.1.4.1.26609.2.21.6`.
- Serial OID: `unitSerialNum` `1.3.6.1.4.1.26609.2.21.5`. LibreNMS reads instance `.0`. `snmptranslate` resolved that instance.
- Firmware OID: LibreNMS combines `commRev.0` `1.3.6.1.4.1.26609.2.21.2.0` and `controlRev.0` `1.3.6.1.4.1.26609.2.21.3.0`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/spectracool.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/spectracool.yaml

## Fortinet FortiVoice

- PEN: 12356, Fortinet, Inc.
- sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.12356.115`.
- Model OID: `fvSysModel` `1.3.6.1.4.1.12356.115.1.1`. LibreNMS reads instance `.0`. `snmptranslate` resolved that instance.
- Serial OID: `fvSysSerial` `1.3.6.1.4.1.12356.115.1.2`. LibreNMS reads instance `.0`. `snmptranslate` resolved that instance.
- Firmware OID: `fvSysVersion` `1.3.6.1.4.1.12356.115.1.3`. LibreNMS reads instance `.0`.
- Notes: Pull request #14 updates other Fortinet modules and the Fortinet OID index. This branch does not change those files. The stored FortiVoice MIB resolved the three instances.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/fortivoice.yaml

## Eltek Valere

- PEN: 13858, Eltek Valere Inc.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.13858`.
- Model OID: `vpwrIdentModel` `1.3.6.1.4.1.13858.2.1.2`. LibreNMS reads instance `.0`. `snmptranslate` resolved that instance.
- Firmware OID: `vpwrIdentControllerVersion` `1.3.6.1.4.1.13858.2.1.3`. LibreNMS reads instance `.0`.
- Serial OID: LibreNMS discovery does not name a chassis serial. The stored index records module serial column `vpwrModuleSerialNumber` `1.3.6.1.4.1.13858.6.1.1.1`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/valere.yaml

## Toshiba RemotEye

- PEN: 186, Toshiba Corporation.
- RemotEye4 classification: LibreNMS matches net-snmp sysObjectID `1.3.6.1.4.1.8072.3.2.10` when `upsIdentAgentSoftwareVersion.0` contains `RemotEye4`.
- RemotEye5 classification: the same net-snmp sysObjectID when the agent version contains `RemotEye5`.
- RemotEye5 serial OID: `upsIdentSerialNumber` `1.3.6.1.4.1.186.1.19.2.6.6.1.2`. LibreNMS reads instance `.0`. `snmptranslate` resolved that instance.
- RemotEye4 model OID: LibreNMS reads UPS-MIB `upsIdentName.0`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/remoteye5.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/remoteye5.yaml

## Janitza, Stulz, ServersCheck, and Vutlan

- Janitza PEN: 34278. LibreNMS matches prefix `1.3.6.1.4.1.34278.10.` and UMG96 prefix `1.3.6.1.4.1.34278.8.`. Hardware comes from sysDescr regex `/^Janitza electronics GmbH, (?<hardware>\S+)/`.
- Stulz PEN: 29462. LibreNMS matches prefix `1.3.6.1.4.1.29462.`. Discovery does not name a serial object.
- ServersCheck PEN: 17095. IANA lists 17095 as Microchip Technology Inc. LibreNMS matches `1.3.6.1.4.1.17095`. Firmware `productversion` is `1.3.6.1.4.1.17095.1.2`. `snmptranslate` resolved instance `.0`. Hardware comes from sysName regex `/Sensor Gateway: (?<hardware>.*)/`.
- Vutlan PEN: 39052. LibreNMS matches `1.3.6.1.4.1.39052` and sysDescr regex `/Vutlan EMS/`. The stored Vutlan index does not define a serial object.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/janitza.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/stulz.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/serverscheck.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/vutlan.yaml

## Cambium PTP 250, Ubiquiti EdgeSwitch, Cisco SPA, and OmniPCX

- PTP 250 sysObjectID: LibreNMS matches `1.3.6.1.4.1.17713.250`. Firmware `softwareVersion` is `1.3.6.1.4.1.17713.250.10.1`. `snmptranslate` resolved instance `.0`. Hardware version is `1.3.6.1.4.1.17713.250.10.2`. The stored PTP 250 index does not define a serial object. Pull request #14 updates the Cambium OID index, so this branch does not change that file.
- EdgeSwitch: LibreNMS classifies on sysDescr starting `EdgeSwitch`, `EdgePoint`, `USW`, or `UBNT US`, including sysObjectID prefixes `1.3.6.1.4.1.41112` and `1.3.6.1.4.1.4413`. Discovery uses the sysDescr hardware and version captures. Pull request #14 updates Ubiquiti files.
- Cisco SPA: LibreNMS matches sysObjectID `1.3.6.1.4.1.9.6.1.23.1.1.1`. No discovery file was present in the local copy checked.
- OmniPCX: LibreNMS matches sysObjectID `1.3.6.1.4.1.637.64.4400.1.1.10`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/ptp250.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/edgeswitch.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/ciscospa.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/omnipcx.yaml

## Wiesemann and Theis, and UniPing

- W&T PEN: 5040, Wiesemann & Theis GmbH. LibreNMS matches prefix `1.3.6.1.4.1.5040.1.2.`. Hardware comes from order-number or device-type objects.
- UniPing sysObjectID: LibreNMS matches `1.3.6.1.4.1.25728`. IANA lists 25728 as ZAO Light Communication. LibreNMS labels the OS UniPing.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/wut.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/uniping.yaml

## ServiceNow use

Classify Teradici on PEN 25071 and read serial instance `.1`. Classify SCALANCE and Phoenix Contact on the documented sysObjectIDs and read the private serial objects. Classify iBoot, RemotEye, and SpectraCool with the documented sysDescr or agent-version checks because those agents return a generic or empty sysObjectID. Classify FortiVoice on `1.3.6.1.4.1.12356.115` and read `fvSysSerial.0`.
