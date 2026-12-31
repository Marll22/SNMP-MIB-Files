# Omneon

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## Spectrum SystemManager proxy agent

- PEN: 11141, IANA name Omneon Video Networks
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: the SystemManager guide places Omneon objects at 1.3.6.1.4.1.11141 and names `OmDeviceTable`, `OmPlayerTable`, `OmEnclosureTable`, and scalar `OmManagerAvailable`. Numeric child OIDs were not printed in the guide text checked. MediaGrid ContentDirector and ContentServer extensions are named `omneon-mds.mib` and `omneon-ss.mib`.
- SNMP versions: the guide discusses SNMP managers and traps. It does not name SNMPv3 for the Spectrum proxy.
- Notes: MediaDirectors and MediaPorts do not run their own SNMP agents. The SystemManager Windows SNMP service is the proxy. Default Spectrum read community is `public`. ProBrowse, ProXchange, and MediaGrid agents use community `omneon`. MIB files `omneon.mib` and `omneon-trap.mib` are installed on the SystemManager at `D:\Omneon\manager\mibs`. Harmonic SystemManager 6.2 says Omneon objects are at 1.3.6.1.4.1.11141 and also says 11141 is the enterprise number for Harmonic products. IANA assigns 11141 to Omneon Video Networks and 1563 to Harmonic Lightwaves. Public copies of `omneon.mib` were not found. GitHub code search and the hsnodgrass MIB archive listing did not contain the file. support.omneon.com accepted a TCP connection and then returned an empty reply.
- Source: https://www.yumpu.com/en/document/view/10426566/omneon-systemmanager-wuft
- Source: https://manualzz.com/doc/28146523/harmonic-systemmanager-6.2-user-guide
- Source: https://docs.dataminer.services/connector/doc/Omneon_Spectrum_System_-_Device.html

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. Query the SystemManager address, because Spectrum players and directors are proxied. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.
