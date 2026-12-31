# Ateme DR5000 and MediaKind AVP 4000 SNMP notes

SNMP identification notes for ServiceNow Discovery. Numeric OIDs are recorded only where a checked source published them. Pull request #14 head `37732e4f` was current before this commit. That branch does not change Ateme or MediaKind files. The Appear and CrossStream notes were already on the remote branch in `c27298fb`.

## Ateme Kyrion DR5000

- PEN: 27338.
- sysObjectID: the DR5000 user manual UM-DR5000-FW1.2.1.0-REV1.0 identification example returns `1.3.6.1.4.1.27338.5.2.2`. The manual says sysObjectID points to `dr5000UnitModel`, and the example GET of `1.3.6.1.4.1.27338.5.2.2.0` returns `DR5000`.
- Model OID: `dr5000UnitModel` `1.3.6.1.4.1.27338.5.2.2`.
- Serial OID: named `dr5000UnitSerialNumber`. The checked manual pages do not print the numeric leaf.
- Firmware OID: `dr5000Software` `1.3.6.1.4.1.27338.5.6` holds current, backup, and factory firmware information. A single firmware leaf OID was not printed.
- Other useful OIDs: `dr5000Unit` `1.3.6.1.4.1.27338.5.2`; `dr5000Hardware` `.5.7` covers temperature, fan, and power-supply status; `dr5000Snmp` `.5.11`.
- SNMP versions: SNMPv2c on port 161.
- Notes: The manual says the default SNMP passwords are `public` for read and `private` for write. New communities take effect after reboot. Up to four trap targets are supported. The product datasheet says the MIB downloads from the web GUI. No public DR5000 MIB file was retrieved. The printed network-connection OID `1.3.6.1.4.1.27338.5.3.2` conflicts with `dr5000ChannelConfiguration` on the same page, so that network OID was not indexed.
- Source: https://cdn4.guidessimo.com/view/1897/1897381-kyrion_dr5000.pdf
- Source: https://www.manualslib.com/manual/1424855/Ateme-Kyrion-Dr5000.html?page=102
- Source: https://www.tonercable.com/pdf/Ateme_kyrion_DR5000_Reciever_Decoder.pdf

## MediaKind AVP 4000

- PEN: no MediaKind enterprise number was found in the repository IANA file. AVP guides name the General Ericsson Television MIB, and the stored Ericsson Television modules use PEN 1773. Do not assign PEN 1773 to an AVP until a walk shows that enterprise.
- SNMP versions: the AVP 4000 reference guide software 9.36.x section 3.18 says SNMPv1 and SNMPv2c. Section 6.11 of the same guide says SNMPv1, SNMPv2c, and SNMPv3. Both sections say SNMP is primarily for alarm traps and that remote control is HTTP.
- Notes: Table 3.29 and table 6.7 print SNMP Read Community default `public` and SNMP Trap Community default `private`. The trap-community description text says "read access", which does not match the parameter name. Default trap destination `000.000.000.000` sends traps to the last SNMP master. Up to five trap destinations can be defined. No public AVP MIB file was retrieved. The AVP 2000/3000 guide prints the same community defaults and names the General MediaKind Television MIB.
- Source: https://ai-sat.com/wp-content/uploads/2024/11/Mediakind.AVP_.4000.Reference.Guide_.pdf
- Source: https://www.tellink.de/fileadmin/user_upload/documents/MK_DataSheets/AVP2000_AVP3000-Manual.pdf
