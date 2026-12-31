# EasyTools / OpenHeadend

SNMP identification notes for ServiceNow Discovery.

## Broadcast headend and workflow servers

- PEN: 35902, EasyTools (formerly OpenHeadend)
- sysObjectID: no recorded sysObjectID was found in the sources checked
- Model OID: no model object was published in the sources checked
- Serial OID: no serial object was published in the sources checked
- Firmware OID: no firmware object was published in the sources checked
- Other useful OIDs: Centreon polls node type `1.3.6.1.4.1.35902.1.4.1.1.3`, node dependency status `.1.4.1.1.5`, node name `.1.4.1.1.7`, and node bitrate `.1.4.2.1.9`. Operation type is `.1.6.1.1.3`, operation dependency status `.1.6.1.1.5`, and operation status `.1.6.1.1.7`. EasyTools support documents `EASYTOOLS-MIB::serverSystemRWPassword.0` for a password reset. The numeric OID for that object was not published in the sources checked.
- SNMP versions: Centreon documents SNMP v1, v2c, and v3
- Notes: EasyTools says `EASYTOOLS-MIB.txt` is available from the vendor extranet. No public copy of that MIB was found, so the MIB file was not committed. The password-reset page says the default SNMP community after a credential reset is `OpenHeadend`. Centreon documents community `public` as the plugin default.
- Source: https://raw.githubusercontent.com/centreon/centreon-plugins/master/src/apps/video/openheadend/snmp/mode/nodeusage.pm
- Source: https://raw.githubusercontent.com/centreon/centreon-plugins/master/src/apps/video/openheadend/snmp/mode/operationstatus.pm
- Source: https://support.easytools.tv/en/troubleshoot/lost-password
- Source: https://docs.centreon.com/pp/integrations/plugin-packs/procedures/applications-video-openheadend-snmp/

## ServiceNow use

Classify on enterprise prefix `1.3.6.1.4.1.35902` only after a live walk confirms that tree. Use the node and operation tables for workflow health. Do not treat the password object as an identification field.
