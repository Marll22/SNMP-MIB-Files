# TERRA Electronics and Yamaha WLX

SNMP identification notes for ServiceNow Discovery. TERRA and Yamaha modules named here are already stored.

## TERRA Electronics

- PEN: 30631, TERRA Electronics.
- Product roots: `terra_sdi410C` `1.3.6.1.4.1.30631.1.8`, `terra_sdi480` `1.3.6.1.4.1.30631.1.17`, `terra_sti440` `1.3.6.1.4.1.30631.1.18`.
- Serial OID: sdi410C `infSerNum` `1.3.6.1.4.1.30631.1.8.4.2`. sdi480 `infSerNum` `1.3.6.1.4.1.30631.1.17.4.2`. sti440 `infSerNum` `1.3.6.1.4.1.30631.1.18.4.2`.
- Firmware OID: sdi410C `infVersion` `1.3.6.1.4.1.30631.1.8.4.1`. sdi480 `infVersion` `1.3.6.1.4.1.30631.1.17.4.1`. sti440 `infVersion` `1.3.6.1.4.1.30631.1.18.4.1`.
- Other useful OIDs: sdi410C temperature `temp` `1.3.6.1.4.1.30631.1.8.1.1.4`. Input lock `lock` `1.3.6.1.4.1.30631.1.8.1.27.1`.
- sysObjectID: the products MIB assigns product arcs. A published device sysObjectID walk was not found in this pass. Classify on PEN 30631 and confirm the product serial object.
- Source: OID/T/Terra Electronics/OIDS.csv
- Source: https://mibbrowser.online/mibdb_search.php?mib=TERRA-sdi410C-MIB

## Yamaha WLX access points

- PEN: 1182.
- sysObjectID: Yamaha documents WLX212 `1.3.6.1.4.1.1182.1.66`, WLX413 `1.3.6.1.4.1.1182.1.67`, WLX222 `1.3.6.1.4.1.1182.1.77`, WLX322 `1.3.6.1.4.1.1182.1.79`, WLX323 `1.3.6.1.4.1.1182.1.80`, WLX232 `1.3.6.1.4.1.1182.1.82`, and WLX333 `1.3.6.1.4.1.1182.1.83`.
- SNMP versions: Yamaha documents SNMPv1, SNMPv2c, and SNMPv3 on the cited firmware revisions.
- Notes: These access points are used in AV venues. Yamaha audio processors remain documented separately.
- Source: https://www.rtpro.yamaha.co.jp/AP/docs/wlx212/snmp.html

## ServiceNow use

Classify TERRA streamers on PEN 30631 and read the product `infSerNum` and `infVersion` objects. Classify Yamaha WLX access points on the documented product sysObjectIDs under `1.3.6.1.4.1.1182.1`.
