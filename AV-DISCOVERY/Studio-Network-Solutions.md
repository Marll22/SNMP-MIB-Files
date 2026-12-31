# Studio Network Solutions

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## EVO shared storage

- PEN: 23599, Studio Network Solutions
- sysObjectID: the published EVO 5.8.1 walk returns `1.3.6.1.4.1.23599.2`
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: the published walk returns EVO version string `5.8.1.84` at `1.3.6.1.4.1.23599.2.1`
- MAC OID: not published in the sources checked
- Other useful OIDs: the same walk returns local time at `.2.2`, uptime at `.2.3.1` and `.2.3.2`, CPU usage at `.2.4`, UPS fields under `.2.5`, block counters at `.2.6.1` and `.2.6.2`, per-disk I/O under `.2.7`, cached logical-disk rows under `.2.9`, detailed logical-disk rows under `.2.10`, and NAS session fields under `.2.11`. The knowledge-base article says these identifiers may vary from system to system and recommends an `snmpwalk`.
- SNMP versions: the 2020 knowledge-base article documents SNMPv2c. EVO 7 documentation says the minimum SNMP version defaults to v3, with v1 or v2c optionally available. EVO 7.1.1 release notes add configurable SNMPv3 trap alerts.
- Notes: The 2020 article gives community `public` and says the default trap port is 162. Current EVO documentation says the agent port defaults to 161 and that the SNMP agent values are disabled by default. The MIB downloads from the unit at `http://<evo-ip>/download/EVO-MIB.txt` and from the System > Remote Monitoring page. A public standalone copy of `EVO-MIB.txt` was not found. GitHub code search and the MizaruIT and hsnodgrass MIB archives did not contain it.
- Source: https://support.studionetworksolutions.com/hc/en-us/articles/360039980371-Using-SNMP-with-EVO
- Source: https://studio-network-solutions-evo-docs.readthedocs-hosted.com/en/latest/alerts.html
- Source: https://support.studionetworksolutions.com/hc/en-us/articles/52770271129620-EVO-v-7-1-1-Release-Notes

## ServiceNow use

Classify an EVO unit from sysObjectID `1.3.6.1.4.1.23599.2` only after a walk confirms that value on the target firmware. Use the version string at `.2.1` as the firmware candidate, and confirm serial from ENTITY-MIB or the EVO web UI because the published walk did not name a serial object. Enable the SNMP agent values before polling, because current documentation says those values are disabled by default.
