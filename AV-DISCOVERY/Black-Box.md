# Black Box

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## ServSwitch DKM and related switches

- PEN: 6878
- sysObjectID: BMC Helix lists LES1508A as 1.3.6.1.4.1.6878.15.1.6. That is a console-server style device, not a KVM matrix.
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: the SM500A manual prints RSS500.mib under enterprise 18755, with rack objects at 18755.1.1 and channel objects ch1 through ch32 under 18755.1.2. Read community public and write community private are stated for that agent. The SM500A is an automatic switching system, not the DKM KVM matrix. DKM Compact II manuals list traps for status, temperature, board insert and remove, invalid board, extender insert and remove, switch command, fan trays, and power supplies. Numeric DKM OIDs were not published. No DKM MIB file was retrieved.
- SNMP versions: SM500A manual says the agent implements SNMP v1. The DKM Compact II manual says enabling SNMP activates unencrypted SNMPv2, and an SNMPv3 user can be configured.
- Notes: The DKM Compact II manual says the read-only community for the MIB file is `DKM`, SNMP uses UDP 161 and traps use UDP 162, and the agent or trap function needs a matrix or CPU restart. Older Black Box switching documentation also cites enterprise 9477 for an A/B switch system. That number was not confirmed against IANA in this pass. No Black Box MIB file was added.
- Source: https://www.manualslib.com/manual/1509181/Black-Box-Sm500a.html
- Source: https://docs.helixops.ai/bin/IT-Operations-Management/Discovery/BMC-Discovery/Configipedia/What-you-can-discover/Supported-SNMP-Devices/Black-Box-Corporation/
- Source: https://www.farnell.com/datasheets/3542669.pdf
- Source: https://manualsdump.com/en/manuals/black_box-acxc48-acxc16-acxc32-servswitch_dkm_fx_and_dkm_fx_compact/117038/51

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.
