# Net Insight

SNMP identification notes for ServiceNow Discovery. Product OIDs below are taken from the stored `NETI-COMMON-MIB`.

## Nimbra platforms

- PEN: 2928, Net Insight AB
- sysObjectID: `NETI-COMMON-MIB` says the product OIDs under `netiReg` are used in `sysObjectID` in the MIB-II Systems Group.
- Product sysObjectIDs: `nimbra340` `1.3.6.1.4.1.2928.1.9`; `nimbra680` `1.3.6.1.4.1.2928.1.10`; `nimbra360` `1.3.6.1.4.1.2928.1.12`; `nimbra130` `1.3.6.1.4.1.2928.1.14`
- Notes: The repository already stores ten Net Insight modules under `N/Net Insight/`, including `NETI-COMMON-MIB`. `NETI-COMMON-MIB` LAST-UPDATED is `201410231300Z` in the public Observium copy checked against the stored module comment.
- Source: `N/Net Insight/NETI-COMMON-MIB.mib`
- Source: https://mibs.observium.org/mib/NETI-COMMON-MIB/

## Community examples

- Notes: The Nimbra One Element Manager manual shows read-only community `public` and read-write community `private` in the default LCD configuration discussion. See `RX1290-Axon-SeaChange-Davicom-followups.md`.
