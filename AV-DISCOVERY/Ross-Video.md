# Ross Video

SNMP identification notes for ServiceNow Discovery. Values below are taken from the cited source.

## openGear frames and Ultrix routers

- PEN: 27399
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: openGear frame serial is `openGearFrameSerialNumber` 1.3.6.1.4.1.27399.1.1.2.1.2.1.8. Card serial examples from the 2022 MIB pack are `amx8952SerialNumber` 1.3.6.1.4.1.27399.1.1.41.1.132770.1.1262, `gatorSyncSerialNumber` 1.3.6.1.4.1.27399.1.1.37.1.132770.1.1262, `gatorToolboxSerialNumber` 1.3.6.1.4.1.27399.1.1.40.1.132770.1.1262, `dra8902SerialNumber` 1.3.6.1.4.1.27399.1.1.36.1.2.1.5, and `sra8901SerialNumber` 1.3.6.1.4.1.27399.1.1.35.1.2.1.5.
- Firmware OID: openGear frame firmware is `openGearFrameFirmwareRev` 1.3.6.1.4.1.27399.1.1.2.1.2.1.11. `amx8952FirmwareRev` is 1.3.6.1.4.1.27399.1.1.41.1.132770.1.1268.
- MAC OID: not published in the sources checked
- Other useful OIDs: Repository openGear card MIBs are under `R/Ross Video`. The public pack `ROSS-MIBS-20220314.zip` adds AMX8952, Gator Sync, Gator Toolbox, DRA8902, and SRA8901 modules. ACO-2200, ACO-4500, SRG-2200, SRG-4500, MC1-UHD, and the 2021 `OPEN-GEAR-FRAME` revision failed `smilint -l 3` and were not committed. DMX8259AO and MUX8258AO reuse the DMX8259 and MUX8258 module names and OID roots, so they were not stored as separate modules.
- SNMP versions: v1 and v2c on MFC-OG3-N; v2 on ULTRIX-FR12
- Notes: Ultrix guide says default SNMP community is `ultricore` and SNMP requires the Ultricore-SNMP license. openGear MFC guide says SNMP is a licensed feature and documents example communities `public` and `private`.
- Source: https://www.rossvideo.com/support/software-downloads/ross-video-snmp-mibs/
- Source: https://documentation.rossvideo.com/files/software/mibs/ROSS-MIBS-20220314.zip
- Source: https://documentation.rossvideo.com/files/Manuals/Signal%20Processing/openGear/MFC_8300.pdf

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.
