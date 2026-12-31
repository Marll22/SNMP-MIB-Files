# Burk ARC Plus, Davicom Cortex, ERI EC130, and optical identity follow-ups

SNMP identification notes for ServiceNow Discovery. Numeric OIDs are from published manuals, the ERI EC130 SNMP zip, stored modules, and LibreNMS recordings. Pull request #14 updates Infinera files, so this branch does not change those files.

## Burk Technology ARC Plus

- PEN: 26079. IANA lists Burk Technology.
- Notes: The ARC Plus Touch version 5 manual says the SNMP Agent feature requires an authorization code. Typical ports are 161 for the agent and 162 for traps. The unit web interface downloads `Burk_MIB.mib` and `ArcPlus_MIB.mib`. Those files were not retrieved from a public URL. The manual prints trap OIDs `1.3.6.1.4.1.26079.2000.1.0.1` alarm start, `.0.2` alarm normal, `.0.3` alarm cleared, and `.0.4` event logged. Meter value base OID is `1.3.6.1.4.1.26079.2000.2.1.1.3`. The manual says to append a channel key from 1 to 256. The same paragraph prints the channel 10 example as `1.3.6.1.4.1.26079.2000.2.1.1.10`, which omits the `.3` node from the stated base OID. Use the base OID plus the channel key, and confirm with a walk.
- Source: https://www.burk.com/assets/burk/products/ARC_Plus_Touch_Version_5_User_Guide_rev26.pdf

## Davicom Cortex

- PEN: 14665. IANA lists Comlab Telecommunications inc. Davicom is a division of Comlab.
- Notes: The Cortex reference guide says the unit has an SNMP agent, default port 161, and downloads the Cortex MIB from the SNMP Agent tab. The FAQ prints `alarmCallSequence` as `.1.3.6.1.4.1.14665.1.1.2.19.0`. No public Cortex MIB file was retrieved. Default communities are configurable and were not printed as factory values in the pages checked.
- Source: https://dex.davicom.com/wp-content/uploads/2020/01/Cortex-Series-Reference-Guide-v1.pdf
- Source: https://dex.davicom.com/cortex-faq/
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## Electronics Research EC130

- Notes: The EC130 product page offers `EC130.zip`. The zip contains `EC130.mib`. The module name inside the file is `GATEWAY`, and the enterprise node is `adfweb` `1.3.6.1.4.1.49314`. IANA lists 49314 as ADFweb.com. The file failed `smilint -l 3` and mibdump because `NOTIFICATION-TYPE` is not imported, so the MIB was not committed. Objects named in the file include `swApos1` `1.3.6.1.4.1.49314.1.1.1.4.9.1`, `interlockStatus` `.4.9.10`, and write object `togSwitch` `1.3.6.1.4.1.49314.1.1.1.5.9.1`. Do not classify the EC130 from an ERI enterprise number. No ERI broadcast enterprise number was found in the local IANA list. Eastern Research PEN 644 is a different registrant.
- Source: https://eriinc.com/product/ec130-single-or-dual-motorized-switch-controller/
- Source: https://eriinc.com/wp-content/uploads/2023/03/EC130.zip

## Infinera Groove serial follow-up

- PEN: 42229
- sysObjectID: existing row records `1.3.6.1.4.1.42229.1.2`
- Model OID: `neType` `1.3.6.1.4.1.42229.1.2.2.1.3`, resolved with `snmptranslate` from the stored module
- Serial OID: `inventorySerialNumber` column `1.3.6.1.4.1.42229.1.2.3.12.1.1.9`. The inventory table index is equipment type, shelf, slot, subslot, and port. Shelf equipment type is 1. A chassis instance was not recorded in this pass.
- Firmware: LibreNMS reads the active `softwareloadSwloadVersion`
- Notes: An older LibreNMS poller read `inventoryManufacturerNumber` at index `shelf.1.0.0.0`. The stored MIB names that column `inventoryManufacturerNumber` `1.3.6.1.4.1.42229.1.2.3.12.1.1.16`, and names the serial column `inventorySerialNumber`.
- Source: I/Infinera/CORIANT-GROOVE-MIB.mib
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/infinera-groove.yaml

## Cyan Z33

- PEN: 28533
- sysObjectID: LibreNMS recording for Z33 is `1.3.6.1.4.1.28533.1.3`. Stored `CYAN-MIB` resolves `cyanZ33` to that value. `cyanZ77` is `1.3.6.1.4.1.28533.1.1`.
- Serial OID: existing Cyan row already records `cyanNodeMfgSerialNumber` `1.3.6.1.4.1.28533.5.30.10.1.19`
- Source: https://github.com/librenms/librenms/blob/master/tests/snmpsim/cyan-z33.snmprec
- Source: C/Cyan/CYAN-MIB.mib

## Shively Labs, Ferrofish, RME, and AMS Neve

- Shively Labs: antenna manuals checked do not publish an SNMP MIB. Shively, now part of American Amplifier Technologies, describes the EmPower Controller as a monitor for SNMP devices. No Shively enterprise number was found in the local IANA list.
- Ferrofish: PULSE16 MX guide describes RemoteFish, MIDI, and MADI control. The checked guide text does not mention SNMP.
- RME: searches for an RME MADI SNMP MIB did not find a public MIB. RME Sensors PEN 66310 is a different registrant.
- AMS Neve Genesys: user manuals describe Ethernet DAW control with ipMIDI and HUI. The checked manuals do not mention SNMP.
- Source: https://www.radioworld.com/news-and-business/show-news/nab-show/exhibitor-viewpoint-aat-at-the-nab-show
- Source: https://www.ferrofish.com/public/downloads/products/pulse16/PULSE16_MX_UsersGuide_ENG_V2.0e_PDF.pdf
- Source: https://www.ams-neve.com/wp-content/uploads/2021/08/genesysusermanualiss1131-1-min.pdf

## ServiceNow use

Classify Burk ARC Plus from PEN 26079 only after the SNMP Agent feature is enabled and a walk confirms the live sysObjectID. Classify Davicom Cortex from PEN 14665, which IANA assigns to Comlab Telecommunications. Classify ERI EC130 from the ADFweb enterprise 49314 printed in the vendor zip, and confirm the live sysObjectID before creating a pattern. Use Groove `inventorySerialNumber` after walking the inventory index.
