# Evertz MViP, MVP traps, and Selenio Network Processor notes

SNMP identification notes for ServiceNow Discovery. Numeric OIDs are recorded only when a checked source published them. Pull request #14 head `678774df` was current at the start of this pass. Pull request #14 did not change Evertz files. This branch already stores the Evertz root and mini-experimental modules. PESA, NVISION, RFOptic, and the earlier intercom and optical notes were already on the remote branch in `66772dc9`.

## Evertz MViP

- PEN: 6827.
- The stored `EVERTZ-ROOT` module assigns `evtzMiniExperimental` to `{ evertz 50 }`. The stored mini-experimental module assigns `miniexprMVIP2` to `{ evtzMiniExperimental 297 }`, which is `1.3.6.1.4.1.6827.50.297`.
- The DataMiner MViP connector says all data is retrieved over one SNMP connection and that traps can be received when enabled on the device. Connector defaults are get community `public` and set community `private`. Those are connector defaults.
- The connector prints Video Black traps `faultVideoBlackFalse` `1.3.6.1.4.1.6827.50.297.5.0.1000` and `faultVideoBlackTrue` `1.3.6.1.4.1.6827.50.297.5.0.1001`. The connector also reads MIB-II system description, up time, contact, name, and location.
- No public MViP MIB file was retrieved. The two trap OIDs are indexed as web-documented rows.
- Source: https://docs.dataminer.services/connector/doc/Evertz_MViP.html
- Source: `E/Evertz/EVERTZ-ROOT.mib`
- Source: `E/Evertz/EVERTZ-MINI-EXPERIMENTAL-NODE.mib`

## Evertz MVP

- PEN: 6827.
- The MVP user's guide documents an SNMP Configuration menu used to set or remove a trap destination IP address. The serial menu example shows Trap Destination 1. The guide says more than one trap destination can be set, and that the card must be rebooted for new trap settings to take effect.
- The checked guide pages do not print a community default, a sysObjectID, or numeric OIDs. Do not reuse the MViP trap OIDs for an MVP card without a walk.
- The DataMiner MVP-DEC-4-IP and MVP-DEC32-4-IP connectors use SNMP. Connector defaults are get `public` and set `private`. Those connector pages do not print numeric OIDs.
- Source: https://evertz.com/resources/manuals/?id=604
- Source: https://docs.dataminer.services/connector/doc/Evertz_MVP-DEC32-4-IP.html

## Imagine Selenio Network Processor

- PEN: 29286.
- The SNP 3.0 user guide port table lists CCSP on TCP 4517 and UDP 4050, and SNP Manager on TCP 9089. The fetched guide text does not mention SNMP.
- The DataMiner SNP connector uses HTTPS and WebSocket on port 9089, or serial port 4517 on older connector versions. The connector page does not describe an SNMP connection.
- Riedel hi documentation says SNP control uses CCSP over TCP or UDP. The checked page does not mention SNMP.
- Do not classify an SNP from the Selenio MCP SNMP notes.
- Source: https://www.leader.co.jp/uploads/2025/01/SNP_3.0_GA_UserManual.pdf
- Source: https://docs.dataminer.services/connector/doc/Imagine_Communications_Selenio_Network_Processor.html
- Source: https://manuals.riedel.net/en/hi/v3.1/imagine-communications-selenio-network-processor-snp-integration-configuration

## ServiceNow use

Use the printed MViP trap OIDs only after a walk or trap shows the `1.3.6.1.4.1.6827.50.297` tree. Treat DataMiner community defaults as connector defaults. Configure MVP trap destinations from the card menu, and do not invent MVP OIDs. Classify SNP from the HTTPS or CCSP interfaces named by the checked sources, not from an SNMP System OID row in this catalog.
