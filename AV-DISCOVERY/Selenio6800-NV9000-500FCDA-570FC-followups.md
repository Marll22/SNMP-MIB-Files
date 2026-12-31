# Selenio 6800+ ETH SNMP, NV9000-SE SNMP dialog, Evertz 500FC-DA-HD, and 570FC WebEASY notes

SNMP identification notes for ServiceNow Discovery. Pull request #14 head `ed53b7e9` was current before this commit. This commit does not change PR #14 files, Harris MIB files, or `OID/README.md`.

## Imagine Communications Selenio 6800+ ETH

- PEN: 29286 is Imagine Communications. Older Leitch notes in this catalog use PEN 3142. A walk is required before choosing the enterprise.
- The FR6802+QXF manual says SNMP on the 6800+ ETH module is optional. Default SNMP port is 161. Port range is 0 to 65535.
- Read Community and Write Community must match the MIB browser. The fetched manual text does not print factory community defaults.
- Enable Authentication Traps sends a trap when the community does not match. Enable SNMP Agent turns SNMP support on or off.
- Trap destinations use the form IP Address:Port Address:SNMP version.
- The manual names `leitch.mib` and `ccsAlarm.mib`, plus product-specific 6800+ MIBs. `leitch.mib` sets up `leitchProducts` and `leitchCommon`. Public copies were not retrieved.
- A 6800+ ETHSNMP module can monitor the host frame and up to three other frames.
- Source: https://manualzz.com/doc/6797821/imagine-communications-fr6802-qxf-selenio-6800-frame--680...

## Grass Valley NV9000-SE SNMP dialog

- PEN: 14906 is NVISION, INC. Grass Valley USA holds PEN 4947. A walk is required before choosing the enterprise.
- The NV9000-SE v5.0 manual Edit/View SNMP dialog has trap address, trap port, listening port, v2c Community, and SNMP version. Saving restarts the SNMP service. A redundant system needs the same change on both controllers.
- The fetched page does not print the factory community string.
- Source: https://www.manualsdir.com/manuals/796583/grass-valley-nv9000-se-v50.html?page=110

## Evertz 500FC-DA-HD

- PEN: 6827.
- The 500FC-DA-HD manual says factory default read-only community is `public` and factory default read-write community is `private`.
- Trap setup stores a maximum of five destination IP addresses.
- Numeric OIDs were not printed.
- Source: https://evertz.com/resources/manuals/?id=25

## Evertz 570FC WebEASY

- PEN: 6827.
- The 570EMR-AG-HUB manual says the 570FC web interface asks for username `root` and password `evertz`. The home page lists SNMP v1 community strings, SNMP v1 trap destinations, and local trap management faults.
- The manual does not print the factory community values on the fetched pages.
- Source: https://evertz.com/resources/manuals/?id=651
