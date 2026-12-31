# SMART Technologies

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

IANA lists two SMART PENs: 2374 (`SMART Technologies, Inc.`) and 29485 (`SMART Technologies ULC`). The projector MIBs below all place `smartTechULC` at `{ enterprises 29485 }`.

## Interactive projectors with public MIBs

- PEN: 29485
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: the product node itself identifies the family. Examples: UX60 `1.3.6.1.4.1.29485.3.2.4`, UF55 `.3.2.3`, UF65 `.3.2.5`, UF75 `.3.2.6`, V25 `.3.2.7`, LightRaise 60wi `.3.2.8`, LightRaise 40wi `.3.2.9`, UX80 `.3.2.10`, UF70/UF70w `.3.2.11`, U100/U100w `.3.2.13`
- Serial OID: `sysInfoSerialNumber` is `.6.19` under each product node. Examples: UX60 `1.3.6.1.4.1.29485.3.2.4.6.19`, LightRaise 40wi `1.3.6.1.4.1.29485.3.2.9.6.19`, U100 `1.3.6.1.4.1.29485.3.2.13.6.19`
- Firmware OID: `sysInfoFWVerMpu` is `.6.17` on most of these modules. LightRaise 40wi uses `.6.16` for `sysInfoFWVerMpu`. `sysInfoFWVerDDP` is also present.
- MAC OID: `netMacAddress` is `.4.7` under each product node. Example: UX60 `1.3.6.1.4.1.29485.3.2.4.4.7`
- Other useful OIDs: `powerState` is `.1` under each product node. `inputSource` is under the video branch.
- SNMP versions: LightRaise 40wi and 60wi manuals and download pages say the agent supports SNMP v1. UX60 and UF65 manuals say SNMP version 1 or 2.
- Notes: LightRaise 40wi user's guide says the SNMP agent is turned on or off in the Network menu, the default read-only community is `public`, and the default read/write community is `private`. Trap destination is configurable. SMART Board 6000S and 7000R displays are managed with SMART Remote Management; those display pages checked do not publish an SNMP MIB. SMART V30 support pages list no MIB download. Unifi 35 room control is documented as RS-232.
- Source: https://downloads.smarttech.com/media/products/sb/txt/40wi-mib.txt
- Source: https://downloads.smarttech.com/software/lightraise/60wi/lightraise60wimib.txt
- Source: https://downloads.smarttech.com/media/products/sb/txt/ux60-mib.txt
- Source: https://downloads.smarttech.com/media/products/sb/txt/ux80-mib.txt
- Source: https://downloads.smarttech.com/media/products/sb/txt/uf55-mib.txt
- Source: https://downloads.smarttech.com/media/products/sb/txt/uf65_mib.txt
- Source: https://downloads.smarttech.com/media/products/sb/txt/uf75-mib.txt
- Source: https://downloads.smarttech.com/media/products/sb/txt/v25-mib.txt
- Source: https://downloads.smarttech.com/software/smartprojectors/uf70/smartuf70mib.txt
- Source: https://downloads.smarttech.com/software/smartprojectors/u100/smartu100mib.txt
- Source: https://www.projectorcentral.com/pdf/projector_manual_7209.pdf
- Source: https://support.smarttech.com/docs/hardware/displays/smart-board-6000s/en/enrolling-srm/default.cshtml

The vendor files for UX60, UF55, UF65, UF75, V25, LightRaise 40wi, and LightRaise 60wi import `OBJECT-TYPE` from `RFC1155-SMI`. The committed copies move that import to `RFC-1212`. After that change, each module passed `smilint -l 3`, pysmi, and `snmptranslate`. UX80, UF70, and U100 already imported `OBJECT-TYPE` from `RFC-1212` and were committed unchanged.

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. These projector MIBs do not publish sysObjectID. Classify with the product-node serial or MAC OID after a walk confirms the instance exists. Put serial, firmware, and MAC OIDs into a custom SNMP pattern only after that walk.

## SMART Board 480i6 and 800i5 community defaults

- PEN: 29485
- Notes: The official 480i6 guide for the UF70 projector and the official 800i5 guide for the UF75 or UF75w projector say the default read-only community is `public` and the default read/write community is `private`. The 480i6 guide says the SNMP agent supports version 1 or 2 and can be turned on or off. Network features stay off until they are enabled.
- Source: https://downloads.smarttech.com/media/sitecore/en/support/product/smartboards-fpd/480i6series/guides/usersguidesb480i6v19sept13.pdf
- Source: https://downloads.smarttech.com/media/sitecore/en/support/product/smartboards-fpd/800i5series/guides/guidesb800i5and800i5smpconfiganduserv18jan12.pdf
