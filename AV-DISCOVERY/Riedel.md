# Riedel

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## MediorNet

- PEN: 23056
- sysObjectID: 1.3.6.1.4.1.23056.2
- sysDescr pattern: not published in the sources checked
- Model OID: not published as a separate model scalar in the stored MIB. LibreNMS extracts hardware from sysDescr with regex MediorNet.
- Serial OID: `serialNumber` `1.3.6.1.4.1.23056.2.9`
- Firmware OID: `packageVersion` `1.3.6.1.4.1.23056.2.5`
- MAC OID: not defined as a chassis MAC scalar in the stored MIB
- Other useful OIDs: `guid` `.2.2`; `name` `.2.3`; `location` `.2.7`; `fanSpeed` `.2.10`; `temperature` `.2.11`; PSU status `.2.13` and `.2.14`. The stored module does not define an object named `nodeType`.
- SNMP versions: the MediorNet User Manual 2.00.0 says the interface is SNMPv2c, read-only, on UDP port 161, and that the implementation can only be used for polling. The manual says no traps will be sent.
- Notes: The manual says Activate Selected enables SNMP on the selected frame, and that the MIB file can be downloaded from the HTML site of the frame. The fetched manual text does not print a factory community. LibreNMS detects MediorNet by sysObjectID prefix `.1.3.6.1.4.1.23056.2`. ARTIST-MIB is listed by Domotz but was not found as a public file. Riedel SNMP Agent downloads require a MyRiedel login. An earlier note in this file listed `.2.9` as the model OID and `.2.5` as the serial OID. The stored MIB names `.2.9` `serialNumber` and `.2.5` `packageVersion`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/mediornet.yaml
- Source: https://impact-even.com/userfiles/files/telechargement/video/riedel_grillemicron_manuel.pdf
- Source: R/Riedel Communications GmbH & Co. KG/RIEDEL-MEDIORNET-MIB.mib

## Artist SNMP agent

- Notes: The existing catalog row records that the Artist agent is a separate Windows service, that the DataMiner connector reads version, main IP address, node count, client card count, and an alarm table, and that numeric OIDs were not published. Connector communities `public` and `private` are connector defaults. No public Artist MIB file was retrieved.
- Source: https://github.com/SkylineCommunications/dataminer-docs-connectors/blob/main/connector/doc/Riedel_Communications_Artist_SNMP.md

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.

## MediorNet TDM 7.2

- PEN: 23056
- Notes: The MediorNet TDM 7.2 manual page 128 says SNMP is read-only SNMPv2 on UDP port 161, and that Activate Selected enables the protocol on the selected frame. The fetched page does not print a factory community. MN-MicroN and MN-MicroN-UHD are listed as MediorNet hardware.
- Source: https://www.manualslib.com/manual/3010726/Riedel-Mediornet-Tdm-7-2.html?page=128
