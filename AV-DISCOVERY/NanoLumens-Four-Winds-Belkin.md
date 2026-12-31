# NanoLumens, Four Winds / Poppulo, Belkin, Clockaudio, and Hitachi Kokusai

SNMP identification notes for ServiceNow Discovery. Values below are taken from the cited sources.

## NanoLumens

- PEN: no NanoLumens IANA enterprise number was found in the enterprise-numbers file checked
- Notes: NanoLumens documents NanoSuite on the ISAAC platform for display monitoring, with API, email, text, and webhook alerts. The fetched NanoSuite pages do not mention SNMP or a private MIB. The same pages say some NanoLumens systems use NovaStar H Series or MCTRL 4K processors. NovaStar SNMP facts are in NovaStar.md.
- Source: https://www.nanolumens.com/nanosuite/
- Source: https://wp.nanolumens.com/wp-content/uploads/2023/07/NanoSuite-One-Sheet_Final_5.24.23.pdf

## Four Winds Interactive / Poppulo

- PEN: no Four Winds or Poppulo IANA enterprise number was found in the enterprise-numbers file checked
- Notes: Four Winds Content Manager documents Network Monitor heartbeat status and FWI Services status connections. The fetched feature notes do not mention SNMP or a private MIB. Poppulo describes device logs and remote monitoring for digital signage players.
- Source: https://silo.tips/download/51-features-denver-co-80202
- Source: https://www.poppulo.com/digital-signage/blog/enhancing-digital-signage-poppulo-approach

## Belkin OmniView KVM

- PEN: IANA lists Belkin Logistics, Inc. at 28034. A Belkin KVM sysObjectID was not published in the sources checked.
- Notes: OmniView SMB KVM-over-IP manuals document SNMP trap enablement with a community string and manager IP. A public Belkin KVM MIB file was not found.
- Source: https://www.manualshelf.com/manual/belkin/omniview/kvm-switch-user-manual/page-71.html

## Clockaudio

- PEN: no Clockaudio IANA enterprise number was found in the enterprise-numbers file checked
- Notes: No public Clockaudio MIB or SNMP guide was found in this pass.

## Hitachi Kokusai / Kokusai Denki

- PEN: 3347, KOKUSAI DENKI Electric Inc., formerly Hitachi Kokusai Electric Inc.
- Notes: No public Hitachi Kokusai camera or transmitter MIB was retrieved in this pass. The ISEC LAN-HD265 SNMP page uses enterprise 40686 and the Antrica/Truen KEX MIBs, not PEN 3347.
- Source: https://oid-base.com/get/1.3.6.1.4.1.3347
- Source: https://isecj.jp/manual/transfer/common-snmp/

## ServiceNow use

Do not add SNMP classifiers for NanoLumens, Four Winds, Clockaudio, or Hitachi Kokusai until a sourced sysObjectID or private MIB is found. Belkin KVM traps can be noted, but classification needs a walked sysObjectID.
