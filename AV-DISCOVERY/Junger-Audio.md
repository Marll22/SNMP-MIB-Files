# Junger Audio

SNMP identification notes for ServiceNow Discovery. Every OID below is taken from the committed MIB or the cited source.

## D*AP processors

- PEN: 25999, Junger Audio-Studiotechnik GmbH
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not defined in the committed DAP MIBs
- Serial OID: not defined in the committed DAP MIBs. The DAP8 and MAP manuals say the electronic serial number is printed on the rear label and shown in the admin GUI.
- Firmware OID: not defined in the committed DAP MIBs
- MAC OID: not defined in the committed DAP MIBs
- Other useful OIDs:
  - D*AP8 TAP/MEI `JUNGER-TAP-DAP8MEI-MIB-01`: temperature `1.3.6.1.4.1.25999.3.2.2`, fanSpeed `1.3.6.1.4.1.25999.3.2.6`, powerStatus `1.3.6.1.4.1.25999.3.2.3`
  - D*AP4 `JUNGER-LM4-DAP4MEI-MIB-01`: temperature `1.3.6.1.4.1.25999.3.3.2`, fanSpeed `1.3.6.1.4.1.25999.3.3.6`
  - D*AP8 MAP `JUNGER-MAP-MIB-04`: temperature `1.3.6.1.4.1.25999.3.4.2`, fanSpeed `1.3.6.1.4.1.25999.3.4.6`
  - D*AP4 VAP `JUNGER-VAP-MIB-01`: temperature `1.3.6.1.4.1.25999.3.5.2`, fanSpeed `1.3.6.1.4.1.25999.3.5.6`
- SNMP versions: DAP8 and MAP manuals document an SNMPv1 agent. The MAP manual says GET is supported and SET is not.
- Notes: The public zip `Junger_Audio_SNMP_MIBs.zip` is linked from https://junger.audio/en/downloads. It contains the four DAP modules above. Each module passed `smilint -l 3`, compiled with mibdump, and `snmptranslate` resolved the temperature object. The C8000 folder in the same zip contains only a Windows shortcut and a thumbnail database. The DAP8 manual says the SNMP agent must be enabled under SYSTEM > SNMP and that the community string is configured there. The MAP manual says an `ntpStatusTrap` is sent when NTP sync fails and SNMP is enabled. Device name and location entered in the admin GUI are used by SNMP.
- Source: https://junger.audio/en/downloads
- Source: https://junger.audio/uploads/firmware/67dc0c6bd1befa02a8000012/Junger_Audio_SNMP_MIBs.zip
- Source: https://www.junger-audio.com/uploads/manual/550afbc36a612d01b51c0300/DAP8-MEI_manual_EN_161214.pdf
- Source: https://junger-audio.com/uploads/manual/5325c4f65562751fcc7d0000/DAP8-MAP_manual_EN_180724.pdf
- Source: https://docs.junger.audio/books/dap4-vap/page/snmp
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## C8000 frame controller

- PEN: 25999
- Notes: The C8702 manual says SNMP is a licensed feature, supports SNMPv1 GET only, and does not support SET. The agent polls with `Junger-C8K-MIB-4`, and the manual says that MIB is available on request from Junger Audio. The public MIB zip did not include the C8K module. Trap sink address, port, and community are set on the frame controller when the SNMP option is active.
- Source: https://junger.audio/uploads/manual/533569ab5562752df6220000/C8702_manual_EN_170622.pdf

## ServiceNow use

Classify from PEN 25999 after a walk confirms the product branch: `.3.2` for D*AP8, `.3.3` for D*AP4, `.3.4` for MAP, and `.3.5` for VAP. Do not treat the C8000 frame as one of those branches until the C8K MIB is obtained.

## flexAI and AIXpressor

- PEN: 25999
- Notes: The flexAI network documentation says the SNMP agent default is On, the community default is `public`, and the trap sink port default is 162. The checked page does not print a flexAI MIB filename or a serial OID. Do not apply the DAP temperature OIDs to flexAI until a walk shows that tree.
- Source: https://docs.junger.audio/books/flexai-software/page/network
