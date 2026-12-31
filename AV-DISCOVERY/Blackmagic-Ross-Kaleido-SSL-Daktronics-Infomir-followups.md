# Blackmagic openGear licenses, Ross MFC-OG3-N, Kaleido community, SSL C10 communities, Daktronics VFC, and Infomir notes

SNMP identification notes for ServiceNow Discovery. Pull request #14 head `ed53b7e9` was current before this commit. That branch updates Ross Video MIB and OID files. This commit does not change those files, AJA MIB files, or `OID/README.md`.

## Blackmagic Design openGear SNMP licenses

- PEN: 66706 is registered to Blackmagic Design. A licensed openGear frame may still answer under the frame maker enterprise. Ross Video holds PEN 27399. Do not assume a Blackmagic-branded frame returns `1.3.6.1.4.1.66706` without a walk.
- Dealer listings name `BMD-SNMP-OG3` as the SNMP Support License for the openGear High Density Modular Frame. The Muzeek World listing says the license loads directly to the frame, needs no external gateway, runs on a separate software port from DashBoard, and is a field-upgradeable software option for `MFC-8320-N`.
- Dealer listings name `BMD-SNMP-OGX` and `SNMP-OGX` as the SNMP option for OGx frames. The Ross oGx product page lists option `SNMP-OGX` as adding SNMP to the `MFC-OGX-N` advanced network frame controller, and lists `OGX-FR-CNS` as an OGX frame with the advanced controller and SNMP pre-installed. The same page says SNMP needs no external gateway and runs on a separate software port so DashBoard and SNMP clients can work at the same time.
- The AVGear listing for `BMD-SNMP-OGX` says the option supports SNMP v1 and v2 in the feature list. A later specs block on the same page also prints SNMP v1, v2c, and v3. Those two statements were both left as printed.
- The December 2014 Blackmagic OpenGear Converters manual describes DashBoard, USB, and card switches. The fetched manual text does not mention SNMP.
- No Blackmagic MIB file or sysObjectID was found. Videohub and MultiView remain TCP 9990 text protocols.

## Ross Video MFC-OG3-N

- PEN: 27399.
- The MFC-OG3-N and MFC-8322-S User Guide revision 3, dated June 25, 2026, says SNMP on the MFC-OG3-N is a licensed software option. The guide says the MFC-8322-S does not support SNMP.
- The guide says the agent accepts GET and SET on default port 161 using SNMP version 1 or SNMP version 2c, and sends traps to one or more notification targets.
- Read Community String and Write Community String are configurable. The guide prints `public` and `private` as examples, not as confirmed factory defaults.
- Trap targets use the form `##.#.#.##/aaa;bb;cc`, where the fields are target IP, UDP port, SNMP version, and target community. The guide says a maximum of six strings are displayed in the Trap/Notification Target field at one time.
- License activation uses the SNMP Request Code on the DashBoard Setup tab and an SNMP Feature Key from Ross Video Technical Support.
- Pull request #14 already changes Ross MIB and OID files, so this branch did not add or edit those files.

## Kaleido-X16 community default

- PEN: 3872.
- The Kaleido-X16 user manual page on defining target SNMP managers says the Community box contains `public` by default.
- The same page says MIB files are available from the multiviewer at `/pub/KALEIDO-KX-MIB.mib` and `/pub/MIRANDA-MIB.mib`.
- Public copies of those MIB files were still not retrieved. GitHub code search for `KALEIDO-KX-MIB` returned no file.

## Solid State Logic C10 HD communities

- PEN: 28174.
- The C10 HD installation guide says the default public community string is `public`, the default private community string is `private`, and the default trap community string is `public`. The guide says C10 HD has no writable SNMP objects.
- The trap receiver is configured as a computer hostname, not as a printed IP address.
- Numeric OIDs were still not printed. No public C10 MIB file was retrieved.

## Daktronics VFC controller

- PEN: 5083.
- The Vanguard VFC controller spec sheet lists NTCIP 1101, 1102, 1103, 1201, 1203, 2001 Class B, 2101, 2104, 2201, 2202, 2301, and 8004. The sheet lists two Ethernet ports and three serial ports.
- Daktronics knowledge base article DD3521681 says the VFC community name is changed in Vanguard Get/Set Utility under global, then security, then `communityNameAdmin`. The article does not print the factory community string.
- Knowledge base article 000004821 still prints `dmsMsgSourceMode` as `1.3.6.1.1206.4.2.3.6.7`, missing the `4` after `1.3.6.1`. The live page now prints `PowerSupplyFailures` as `1.3.6.1.4.1.1206.3.6.11.1`. Those printed forms were not corrected here.

## Infomir MAG set-top boxes

- PEN: the IANA enterprise-numbers file checked in this pass has no Infomir registration.
- The Infomir MAG322/324/349/351 documentation page describes the embedded portal, recovery, and network settings. The fetched page text does not mention SNMP.
- Do not invent a sysObjectID under a guessed enterprise number.

## Amino AmiNET recheck

- PEN: 6922.
- Amino STB Configuration Guide Issue 113 describes STBremoteconf. The fetched guide text does not mention SNMP, a MIB filename, or a sysObjectID.

## Utah Scientific community caution

- PEN: 11434.
- The U-CON V4 operations guide shows an SNMP button on the SC-4 configuration screen. The fetched guide text does not print a factory community string or a numeric OID.
- A search result for an SC4 site controller returned a Phoenix Broadband Technologies battery-management manual. That manual is a different product. Its `public` community default was not applied to Utah Scientific.

## Sources

- https://muzeekworld.com/products/blackmagic-design-bmd-snmp-og3-snmp-support-license-for-opengear-high-density-modular-frame
- https://www.northstatesound.com/products/blackmagic-design-bmd-snmp-og3
- https://www.rossvideo.com/products/signal-processing/opengear/frames-accessories/ogx-frame/
- https://www.avgear.com/products/blackmagic-design-bmd-snmp-ogx-snmp-option-for-ogx-frames
- https://documents.blackmagicdesign.com/UserManuals/BlackmagicOpenGearManual.pdf
- https://documentation.rossvideo.com/files/Manuals/Signal%20Processing/openGear/MFC_OG3.pdf
- https://miranda.manymanuals.com/processors/kaleido-x16/user-manual-1903086/162
- https://www.solid-state-logic.co.jp/docs/C10_HD_Installation_Guide.pdf
- https://www.daktronics.com/web-documents/transportation-documents/vanguard-products/hardware-software/specsheet_vanguard_vfc_controller.pdf
- https://www.daktronics.com/en-us/support/kb/DD3521681
- https://www.daktronics.com/en-us/support/kb/000004821
- https://wiki.infomir.eu/eng/set-top-box/stb-linux-webkit/mag322-324-349-351
- http://www.snazzi.multinet.ro/Amino_STB_Support/Documentation/Amino_Configuration_Guide_113.pdf
- https://utahscientific.com/wp-content/uploads/2022/10/UCONV4_OpsGuide.pdf
