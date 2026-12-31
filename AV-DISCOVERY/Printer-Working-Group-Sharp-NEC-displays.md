# Printer Working Group / Sharp NEC displays

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## NEC and Sharp NEC professional displays using the PWG PDM MIB

- PEN: 2699 (Printer Working Group). The displays implement the PWG MIB; the sources checked do not publish a separate NEC display sysObjectID.
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: `1.3.6.1.4.1.2699.1.4.1.2.1` (`pdmGeneralProductName`). NEC lists say GET returns `NEC/model name`.
- Serial OID: `1.3.6.1.4.1.2699.1.4.1.2.2` (`pdmGeneralSerialNumber`)
- Firmware OID: not usable from the published NEC lists. `pdmCtlrFirmwareVersion` `1.3.6.1.4.1.2699.1.4.1.3.1.1.4` is marked supported, and the same lists say GET always returns null data or spaces.
- MAC OID: not published in the sources checked
- Other useful OIDs: power state `pdmPowerCurrentState` `1.3.6.1.4.1.2699.1.4.1.4.2`; input `pdmDisplaySetInputSource` `1.3.6.1.4.1.2699.1.4.1.6.1.1.3`; brightness `.6.1.1.4`; light-source age `.7.1.1.5`; fan status `.8.1.1.3`; temperature `.10.1.1.4`. The 2021 SNMP Guide appendix marks 85 listed objects supported and 46 unsupported.
- SNMP versions: M491 and MA series manuals document SNMP v1 and v2c
- Notes: Those manuals say the default community name is `public` and read-only, with up to three community names. The 2021 SNMP Guide says SNMP is enabled in the display web interface and cannot be enabled from the OSD. The public `SharpNECDisplaySolutions/NEC-SNMP` repository publishes `wd-pdmmib10-20080613.necmod_210304.mib`, a combined PWG textual-convention and MIB file with NEC comments. Object assignments match the repository `PWG-PROJECTOR-DISPLAY-MIB` and `PWG-PROJECTOR-DISPLAY-TC` modules, so that annotated file was not added as a separate MIB. Older Sharp Japan and NEC lists say the PDM MIB is obtained from the sales company.
- Source: https://github.com/SharpNECDisplaySolutions/NEC-SNMP
- Source: https://sharp-displays.jp.sharp/support/webdl/dl_service/data/display/manual/SNMP_PDM-MIB_Rev1.2(G4).pdf
- Source: https://www.manualsdir.com/manuals/853358/nec-multisync-m491-49-class-hdr-4k-uhd-commercial-ips-led-display.html?page=62

## ServiceNow use

Classify these displays with `pdmGeneralProductName` or sysDescr until a walk records a sysObjectID. Use the serial OID above. Do not expect a firmware string from `pdmCtlrFirmwareVersion` on the NEC lists checked.
