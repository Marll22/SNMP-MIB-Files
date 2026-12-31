# Ardmore, AXIS audio, SIAE ALFO, Albentia, Ascom, and Anue

SNMP identification notes for ServiceNow Discovery. Numeric OIDs come from stored modules or the cited LibreNMS detection files.

## Exterity Ardmore encoder

- sysDescr pattern: LibreNMS matches regex `Ardmore-Encoder_VX`.
- Type: audiovisual. LibreNMS labels the device AvediaStream Encoder.
- Model, serial, and firmware OIDs: not published in the detection file checked.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/ardmore-encoder.yaml

## AXIS audio appliances

- sysDescr pattern: LibreNMS matches regex `AXIS .* (Network IO Audio Module|Network Speaker)`.
- sysDescr fields: LibreNMS discovery regex `(?<hardware>[^;]+); [^;]+; (?<version>[^;]+)`.
- Notes: AXIS video devices are already documented separately. Audio appliances should be classified from the sysDescr pattern above.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/axisaudio.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/axisaudio.yaml

## SIAE ALFOplus 80HD

- PEN: 3373, SIAE Microelettronica S.p.A.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.3373.1103` with sysDescr `ALFOplus80HD - SIAE Microelettronica`.
- Serial OID: parent serial column `unitParentSerialNumber` `1.3.6.1.4.1.3373.1103.6.2.1.13`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/alfo80hd.yaml

## Albentia Systems

- PEN: 28087.
- sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.28087`.
- Model OID: `albModel` `1.3.6.1.4.1.28087.12.10.1.5`. LibreNMS reads instance `.0`.
- Serial OID: LibreNMS uses `albHWAddr` `1.3.6.1.4.1.28087.12.10.1.4` as the serial field. The stored MIB names that object as the hardware address.
- Firmware OID: `albFWVersion` `1.3.6.1.4.1.28087.12.10.1.2`. LibreNMS reads instance `.0`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/albentiaaos.yaml

## Ascom IP-DECT

- PEN: 27614. LibreNMS matches sysObjectID prefix `1.3.6.1.4.1.27614`.
- sysDescr pattern: LibreNMS discovery regex extracts hardware from `Hardware[...]`.
- Serial OID: the stored `ASCOM-IPDECT-MIB` index checked in this pass lists alarm traps. A serial object was not confirmed.
- Notes: The stored Ascom directory also contains `ACOS-MIB` under enterprise 2221. IANA lists 2221 as Atlas Computer Equipment, Inc. Do not classify Ascom IP-DECT on PEN 2221.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/ascom.yaml

## Anue

- PEN: 32620. LibreNMS matches sysObjectID prefix `1.3.6.1.4.1.32620`.
- sysDescr pattern: LibreNMS discovery regex `^(?<hardware>.+?) (?<version>\d+(?:\.\d+)+\S*)`.
- Notes: The stored Anue OID index currently contains only the web-documented sysObjectID. Anue timing and test gear is used in broadcast plants.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/anue.yaml

## ServiceNow use

Classify Ardmore encoders from the sysDescr pattern `Ardmore-Encoder_VX`. Classify AXIS audio appliances from the Network IO Audio Module or Network Speaker sysDescr pattern. Classify ALFOplus 80HD on sysObjectID `1.3.6.1.4.1.3373.1103` plus the ALFO sysDescr. Classify Albentia on PEN 28087 and read `albModel` and `albFWVersion`. Classify Ascom IP-DECT on PEN 27614. Classify Anue on PEN 32620.
