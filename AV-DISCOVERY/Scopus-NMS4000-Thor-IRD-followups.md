# Scopus NMS-4000 communities and Thor HD-IRD-V3 follow-ups

SNMP identification notes for ServiceNow Discovery. Community names below are recorded only where the checked manual printed them. Pull request #14 head `37732e4f` was current before this commit. That branch does not change Harmonic, Scopus, or Thor files. The SMR and iPlex notes were already on the remote branch in `03843fe8`. The IP-4c SCTE-35 OID `1.3.6.1.4.1.21529.1001.2.3.18.466` is already indexed from the 2.17.6 release notes and was not added again.

## Scopus NMS-4000 community names

- PEN: 4466. IANA lists Harmonic Video Network, formerly Tadiran Scopus. OID repository 11874 is Scopus Tecnologia S. A. and is a different registrant.
- Notes: The Scopus NMS-4000 user manual, revision G, February 2003, says NMS-4000 manages IRD-2600 and IRD-2800 over SNMP. The manual says the encoder community syntax is `E1000-X.X.X.X`, where `X.X.X.X` is the encoder IP address, and that the name is case sensitive. The same manual says all multiplexer types should use community `rtm3800`, all decoder types should use community `ird2600`, and all matrix types should use community `pesa16`. Those names are case sensitive. The manual prints port 161 in the encoder example and says a trap-port parameter default is 162. No numeric product OID was printed. The existing E1000 row already records the encoder community syntax from the SatService driver.
- Source: https://manualzz.com/doc/1778182/scopus-nms-4000-network-management-system-user-manual
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## Thor Broadcast HD-IRD-V3

- PEN: not printed in the checked manual.
- Notes: The HD-IRD-V3 user manual says the receiver can be configured from the front panel, a web browser, or SNMP software. The front-panel menu includes `Version (SNMP)`. The manual says the default IP address is `192.168.2.136` and the web login defaults are username `admin` and password `admin`. The checked manual does not print an SNMP community, MIB filename, or numeric OID.
- Source: https://thorbroadcast.com/manuals?file=199%2Fh-ird-v3-s2-user-s-manual.pdf

## ServiceNow use

For a Scopus IRD-2600 managed through the NMS-4000 procedure, use community `ird2600` only after confirming the live community. For an RTM multiplexer in that same procedure, use community `rtm3800` only after confirming the live community. Do not classify Thor HD-IRD-V3 from a sysObjectID that the checked manual did not print.
