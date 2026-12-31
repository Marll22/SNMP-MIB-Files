# Wheatstone

SNMP identification notes for ServiceNow Discovery. Values below are taken from the cited sources.

## WheatNet-IP BLADE

- PEN: 41260
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: bladeId 1.3.6.1.4.1.41260.100.1.1.1, masterBladeId .1.1.2, clock master .1.1.3, bladeName .1.1.4. Traps SilenceDetectAudioAlarm .100.1.3.0.1, SilenceDetectSwitched .0.2, bladeSoftwareFault .0.3, and bladeCriticalError .0.4. The BLADE-4 manual says SNMP can report uptime, transmit and receive packets, CPU utilization, and internal temperature. Those object names were not in the public MIB paste.
- SNMP versions: not published in the sources checked
- Notes: A public Paessler knowledge-base post includes the text of WNIP-BLADE-MIB dated 2013-02-05. That text failed smilint and pysmi on this branch, so this branch did not commit the MIB. Pull request #14 later stored `W/Wheatstone/WNIP-BLADE-MIB.mib` and the Wheatstone OID index. This branch does not change those files. Wheatstone product pages say each BLADE has a MIB and an SNMP agent.
- Source: https://kb.paessler.com/en/topic/59423-i-am-having-an-issue-importing-a-mib-file
- Source: https://wheatstone.com/product/i-o-blades/
- Source: https://bgs.cc/content/WHE-BLADE4%20Manual.pdf

## ServiceNow use

Do not load the failed MIB paste as a repository MIB. Confirm blade OIDs on a walk before using them in a pattern.
