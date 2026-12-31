# Evertz 7801FC, Predator II SNMP activation, Densite CPU-ETH2 traps, Kaleido-X community, and RollSNMP notes

SNMP identification notes for ServiceNow Discovery. Pull request #14 head `ed53b7e9` was current before this commit. This commit does not change PR #14 files, Harris MIB files, or `OID/README.md`.

## Evertz 7801FC

- PEN: 6827.
- The 7801FC manual says the card handles SNMP between the frame and the network manager.
- SNMP setup identifies up to ten trap destination IP addresses.
- SNMP v1 factory default read community is `public`. Factory default read/write community is `private`.
- SNMP v3 user setup accepts a maximum of ten users. SNMP v3 trap setup also stores a maximum of ten destination IP addresses, and each v3 trap destination needs a matching user.
- Numeric OIDs were not printed.
- Source: https://evertz.com/resources/manuals/?id=112

## Imagine Communications Predator II

- PEN: 29286.
- The Predator II-GRF manual says SNMP is enabled in ZConfigurator by checking Activate SNMP Agent and entering an IP address and subnet mask.
- The Predator II-GX Edition E manual says the same activation steps and says Community name is a read-only information field. The fetched page does not print the community value.
- The GRF manual says the System tab shows unit type, serial number, software version, and connection type. Those fields are ZConfigurator values. Numeric SNMP OIDs were not printed.
- The GRF manual says the default IP address is usually `192.168.1.250`.
- No public Predator MIB file was found.
- Source: https://www.manualslib.com/manual/3546910/Imagine-Platinum-Predator-Ii-Grf-1ru.html?page=47
- Source: https://www.manualslib.com/manual/2075533/Imagine-Platinum-Predator-Ii-Gx-2ru.html?page=78
- Source: https://www.manualslib.com/manual/3546910/Imagine-Platinum-Predator-Ii-Grf-1ru.html?page=48

## Grass Valley Densite 3+ CPU-ETH2

- PEN: 3872.
- The Densite 3+ FR1 manual says the CPU-ETH2 card can function as an SNMP agent and send traps to designated targets.
- Activation is the Activate SNMP Agent box. Up to three SNMP trap target IP addresses can be entered in iControl or in the controller menu.
- The manual says the host name and MAC address are reported in the menu and cannot be changed from there. Those menu values were not published as SNMP OIDs.
- A Checkmk plugin commit page that names Densite OIDs returned HTTP 403, and a guessed raw path returned HTTP 404. No Densite frame OID from that plugin was recorded.
- Source: https://www.manualslib.com/manual/1996424/Belden-Miranda-Densite-3Plus-Fr1.html?page=34

## Kaleido-X community default

- PEN: 3872.
- The Kaleido-X v7.80 manual page on publishing alarms to SNMP managers says the Community box contains `public` by default. Trap targets are identified by host address and port number.
- Source: https://www.manualsdir.com/manuals/796233/grass-valley-kaleido-x-v780.html?page=194

## Snell RollSNMP

- PEN: 7995.
- The AV-iQ listing describes RollSNMP as an application license for one installed version of RollSNMP, and says RollSNMP can monitor up to 100 individual SNMP agents.
- The listing does not print a Kahuna sysObjectID or a MIB filename. Do not treat RollSNMP as a Kahuna device agent.
- Source: https://www.av-iq.com/avcat/ctl1642/index.cfm?manufacturer=sam-snell-advanced-media&product=rollsnmp

## K2 RAID community page

- PEN: 4947.
- The K2 Summit 9.8.4 RAID SNMP settings page returned HTTP 403. The community default from that page was not recorded.
