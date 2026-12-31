# Platinum default IP addresses, Encore SNMP license, and Evertz frame-controller network defaults

SNMP identification notes for ServiceNow Discovery. Pull request #14 head `ed53b7e9` was current before this commit. This commit does not change PR #14 files, Harris MIB files, or `OID/README.md`.

## Imagine Communications Platinum IP3 frame

- PEN: 29286.
- The Platinum IP3 frame manual lists rear Ethernet default IP Address 1 as `192.168.100.250` and IP Address 2 as `192.168.101.250`.
- Only the active PX-RES module Ethernet ports are active.
- Source: https://manualzz.com/doc/6633533/imagine-communications-platinum-ip3-platinum-ip3-frame-an...

## Imagine Communications Platinum IP3 Controller

- PEN: 29286.
- The IP3 Controller manual lists factory hardware IP `192.168.100.247` for ENET1 and `192.168.100.249` for ENET5.
- Clients should use the External IP. The manual says the External IP moves to the secondary controller on failover.
- Source: https://manualzz.com/doc/6976632/imagine-communications-platinum-ip3-ip3-controller-instal...

## Imagine Communications Platinum PM-FR-5

- PEN: 29286.
- The PM-FR-5 manual card-edge table prints default IP address `192.168.100.250` for Network 1.
- The manual says the Platinum router supports SNMP directly to the frame. Factory SNMP community was not printed in the fetched default-settings excerpt.
- Source: https://guidessimo.com/document/1442255/imagine-communications-platinum-pm-fr-5-installation-and-operation-manual-516.html

## Grass Valley Encore

- PEN: 4947.
- The Encore installation and service manual says Encore supports SNMP monitoring of the System Controller. Messages conform to SNMPv1 and SNMPv2c.
- The SNMP agent is optional and licensed separately. The default is Disabled. The license key comes from Customer Support after the Device ID is sent. Redundant controllers each need a unique license key.
- Third-party managers need `GVG-ELEMENT-MIB`, `GVG-REG-MIB`, `THOMSON-MATRIX-MIB`, and `GVG-ENCORE-SCB-MIB.mi2`. The manual says to contact Customer Service for those MIBs. Public copies were not retrieved in this pass.
- Factory community default was not printed on the fetched licensing pages.
- Source: https://manualzz.com/doc/1349290/grass-valley-encore-control-system-service-manual

## Evertz 7800FC and 7700FC network defaults

- PEN: 6827.
- The 7800FC manual network setup screen prints DHCP `N`, hostname `fc-default`, IP address `192.168.1.187`, netmask `255.255.255.0`, gateway `192.168.1.1`, and broadcast `192.168.1.255`.
- The 7700FC manual prints the same hostname and IP address defaults.
- Source: https://evertz.com/resources/manuals/?id=109
- Source: https://manualzz.com/doc/81139500/evertz-7700-series--7700fc-manual
