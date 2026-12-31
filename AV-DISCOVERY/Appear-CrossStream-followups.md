# Appear TV sysObjectID and Artel CrossStream identity

SNMP identification notes for ServiceNow Discovery. Numeric OIDs are recorded only where a checked source published them. Pull request #14 head `37732e4f` was current before this commit. That branch does not change Appear or CrossStream files. The Leader and RF Industries notes were already on the remote branch in `d831d844`.

## Appear TV DC1000, DC1100, and XC platform

- PEN: 23916, Appear AS.
- sysObjectID: the Appear TV product user manual for DC1000/1100, SC2000/2100, and MC3000/3100, SW version 2.04 dated 30 January 2009, prints `sysObjectID .1.3.6.1.4.1.23916` in the MMI file `/etc/snmp/snmp.conf` and marks that line do not change. A SolarWinds user post dated 8 July 2008 records DC1100 sysObjectID `1.3.6.1.4.1.23916`.
- sysDescr pattern: the same `snmp.conf` listing sets `sysDescr Appear TV`.
- SNMP versions: the SW 2.04 worked example uses SNMPv2c with community `public` for walks and community `private` for the trap-destination set.
- Notes: The SW 2.04 listing prints `rocommunity public` and `rwcommunity private`. The XC platform user manual revision 3.40 says the GUI configures the public read-only community and the private read-write community. Trap destination IP `0.0.0.0` is the default and disables trap forwarding. The manuals name `APPEARTV-TRAPDESTINATIONMIB` and say MIB files are copied onto the manager. No public Appear MIB file was retrieved. The SW 2.04 text was read from a third-party copy of the Appear TV manual. The XC manual PDF was read from a distributor copy.
- Source: https://studylib.net/doc/27470339/dc1000
- Source: https://www.tellink.de/fileadmin/user_upload/documents/ATV_DataSheets/AppearTV-XC_Platform_User_Manual.pdf
- Source: https://thwack.solarwinds.com/discussion/69883/tell-us-your-unknown-devices

## Artel CrossStream

- PEN: 4962.
- Model OID: `deviceModelNum` `1.3.6.1.4.1.4962.1.1.3`.
- Serial OID: `deviceSerialNum` `1.3.6.1.4.1.4962.1.1.2`.
- Firmware OID: `deviceFwVer` `1.3.6.1.4.1.4962.1.1.4`.
- Notes: These assignments are printed in the stored `C/Crossstream/CROSSSTREAM-MIB.mib` and indexed in `OID/C/Crossstream/OIDS.csv`. The repository already stored that module before this pass. `snmptranslate` failed to adopt some later table OIDs in the same module, so the identity values were taken from the printed assignments. DigiLink and InfinityLink use different objects under the same PEN.
- Source: C/Crossstream/CROSSSTREAM-MIB.mib
