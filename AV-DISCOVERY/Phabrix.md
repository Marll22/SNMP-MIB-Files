# Phabrix

SNMP identification notes for ServiceNow Discovery. Every fact below is taken from the cited source.

## Qx rasterizer

- PEN: 37018, Phabrix
- Notes: The PHABRIX Qx download page requires a My Leader login for some technical files. The Qx FAQ documents SFTP upgrade with user `qxuser` and password `phabrixqx`. Qx manuals document a REST API on port 8080 and VNC. SNMP is not listed in those manuals. No public Qx SNMP MIB file was found. Leader-branded LV7300 documentation uses Leader PEN 20111 and the same instrument MIB pattern as the LV5600 family.
- Source: https://www.leader.co.jp/en/support/download/qx/
- Source: https://leaderphabrix.com/contact-support/phabrix-product-faqs/
- Notes: The Qx user manual for software release 4.8, manual revision 22a, lists REST API and VNC. A search of that fetched manual text did not find SNMP. Do not apply Leader LV7300 communities to a Qx without a Qx source.
- Source: https://res.cloudinary.com/iwh/image/upload/q_auto,g_center/assets/1/26/Phabrix_QX_IP_-_QX_12G_-_Manual_V2.2.pdf
- Source: https://www.leader.co.jp/uploads/2023/02/qx_e_4_8.pdf
