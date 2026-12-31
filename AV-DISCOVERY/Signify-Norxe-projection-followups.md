# Signify Trulifi, Norxe, and remaining projection follow-ups

SNMP identification notes for ServiceNow Discovery. Numeric OIDs are recorded only when a checked source published them. Pull request #14 head `aa279abc` was current during this pass.

## Signify Trulifi 6800 controller

- PEN: 56314. IANA lists Signify Holding BV.
- Model OID: the Trulifi MIB guide prints modem model `lifiModemDeviceInfoModelName` as `.1.1.2.1.1.1.1.6`.
- Serial OID: the same guide prints modem serial `lifiModemDeviceInfoSerialNumber` as `.1.1.2.1.1.1.1.8`.
- Firmware OID: the guide prints modem software `lifiModemDeviceInfoSoftwareVersion` as `.1.1.2.1.1.1.1.10`.
- Other useful OIDs: the guide prints the LiFi MIB root as `1.3.6.1.4.1.56314.1.1.1`, with `lifiController` `.1.1.1` and `lifiModem` `.1.1.2`. The printed table prefixes do not append cleanly to that root, so a full numeric serial OID is not recorded. The controller device-info table prints name, modem count, and alert counts, and does not print a controller serial object.
- SNMP versions: the controller manual says SNMPv1, SNMPv2c, and SNMPv3 can be enabled after an SNMP license is uploaded.
- Notes: SNMP is a licensed controller feature. The MIB file downloads from the controller under SNMP documents. No public LiFi MIB file was retrieved. The guide says the controller application does not provide SNMP trap capability. Do not classify Color Kinetics luminaires from PEN 56314.
- Source: https://www.assets.signify.com/is/content/Signify/Assets/signify/global/20210209-4422-952-15621-584-trulifi-6800-controller-mib-guide.pdf
- Source: https://www.assets.signify.com/is/content/Signify/Assets/signify/global/20220715-4422-954-85011-582-d-trulifi-controller-user-manual-2022-07-07.pdf

## Norxe projectors

- PEN: no Norxe enterprise number was found in the IANA list used by this repository.
- Notes: Unify pages describe JSON-RPC command control, Unify Desktop, and Unify Web. The checked pages do not mention SNMP or publish a MIB.
- Source: https://norxe.com/unify/

## Scalable Display Technologies and Immersive Display Solutions

- Scalable Display Manager: the user manual describes Display Client discovery on the local subnet. The extracted manual text does not mention SNMP. Scalable Commander documents a command-line interface for warp, blend, and projector power.
- Immersive Display Solutions: the company supplies projection systems built from Canon, Barco, Digital Projection, and Sony projectors. The checked pages do not publish an IDSI MIB. Classify the installed projector vendor, not the integrator.

## AV Stumpfl Wings, Digital Projection E-Vision, and Legrand PDUs

- AV Stumpfl Wings: the Wings server comparison and Avio Service settings pages list LAN, RS-232, Avio, and TCP or UDP ASCII interfaces. The extracted text does not mention SNMP. PIXERA identification remains a separate AV Stumpfl row.
- Digital Projection E-Vision 6000: the user guide lists serial ASCII control and PJLink over LAN. The extracted guide text does not mention SNMP.
- Legrand PDU: IANA lists 50138 as Legrand North and Central America and 7239 as LEGRAND. The published Legrand PDU2-MIB hosted under `cdn1.raritan.com/download/lg/` uses Raritan MODULE-IDENTITY `{ enterprises 13742 }` and `pdu2` `{ raritan 6 }`. The MIB description says it covers intelligent power distribution units by Legrand. The stored Raritan index lists `pduModel` `1.3.6.1.4.1.13742.6.3.2.1.1.3`, `pduSerialNumber` `1.3.6.1.4.1.13742.6.3.2.1.1.4`, and `boardFirmwareVersion` `1.3.6.1.4.1.13742.6.3.2.3.1.6`. The Xerus MIB usage guide says SNMP v1/v2c and v3 are supported and that the MIB downloads from the PDU web interface. Example commands in that guide use community `public` for reads and `private` for writes. Middle Atlantic Premium+ RackLink PDUs remain under PEN 28679 with the same object names on tree `1.3.6.1.4.1.28679.18`. Confirm the live enterprise number before applying either classifier. No published MIB tree under 50138 or 7239 was found. Chief mounts remain passive hardware.
- Source: https://cdn1.raritan.com/download/lg/4.3.15/PDU2_MIB_4.3.15_53139.txt
- Source: https://cdn1.raritan.com/download/lg/4.3.15/MIB_Usage_4.3.15_53139.pdf
- Source: OID/R/Raritan/OIDS.csv

## ServiceNow use

Classify a Trulifi controller only after SNMP is licensed and a walk returns Signify objects. Do not add SNMP System OID rows for Norxe, Scalable Display, Immersive Display Solutions, Wings, Digital Projection E-Vision, or Chief mounts from this catalog. For a Legrand PDU, use the Raritan PEN 13742 pattern or the Middle Atlantic PEN 28679 pattern only after the walk shows that enterprise. Do not classify a Legrand PDU from PEN 50138 or 7239 unless a walk returns that tree.
