# Pexip, StarLeaf, and ChyronHego

SNMP identification notes for ServiceNow Discovery. Every fact below is taken from the cited source.

## Pexip Infinity

- PEN: no Pexip IANA enterprise number was found in the enterprise-numbers file checked
- sysObjectID: the Pexip SNMP topic says nodes expose the RFC 1213 MIB-II tree, including sysObjectID. A Pexip-specific sysObjectID value was not printed.
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: CPU load average example uses UCD OID `1.3.6.1.4.1.2021.10.1.3.1`. Traps include cold start `1.3.6.1.6.3.1.1.5.1`, warm start `.5.2`, authentication failure `.5.5`, and net-snmp shutdown `1.3.6.1.4.1.8072.4.0.2`.
- SNMP versions: SNMPv2c and SNMPv3 read-only. Traps are SNMPv2c only.
- Notes: SNMP is off by default. Default community printed in the docs is `public`. Default trap community is `public`. Classify Pexip nodes from sysDescr or the management API because a private sysObjectID was not published.
- Source: https://docs.pexip.com/admin/enabling_snmp.htm
- Source: https://docs.pexip.com/v40/api_manage/api_with_snmp.htm

## StarLeaf

- PEN: 52187, StarLeaf Inc
- Notes: No public StarLeaf MIB, sysObjectID, or SNMP configuration guide was found in this pass.
- Source: IANA enterprise-numbers file, PEN 52187

## ChyronHego

- PEN: 20486, ChyronHego Corporation (formerly Chyron Corporation)
- Notes: No public Chyron MIB or published Lyric/HyperX sysObjectID was found. Some OID databases label PEN 6419 as Chyron Corporation; the current IANA file assigns 6419 to Pro-bel Ltd and 20486 to ChyronHego.
- Source: https://www.iana.org/assignments/enterprise-numbers.txt
- Source: https://oid-base.com/get/1.3.6.1.4.1.20486

## ServiceNow use

Enable SNMP on Pexip nodes before Discovery. Classify Pexip from MIB-II sysDescr because a private enterprise sysObjectID was not published. Record StarLeaf and ChyronHego only as enterprise roots until a product OID is sourced.

## Chyron PRIME

- PEN: 20486
- Notes: The PRIME 5.0 user guide lists gRPC, Intelligent Interface, VDCP, and PBus automation. The fetched guide text does not mention SNMP. No PRIME sysObjectID or MIB was found.
- Source: https://help.chyron.com/hc/en-us/article_attachments/31869337981716
