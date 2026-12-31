# K-Frame, Ikegami OnePack II, Phabrix Qx, Wohler eAMP, and Canon MS-500 notes

SNMP identification notes for ServiceNow Discovery. Pull request #14 head `ed53b7e9` was current before this commit. This commit does not change PR #14 files, Grass Valley MIB files, or `OID/README.md`.

## Grass Valley K-Frame

- PEN: 4947.
- SNMP versions: the K-Frame Installation and Service Manual page 282 lists SNMP v1 and SNMP v2c, and MIB II.
- Notes: The same page says SNMP is an optional feature for Grass Valley switchers and requires a license key. The proprietary MIB table names `gvg-reg` last updated `200402190000Z`, `gvg-element` last updated `200503230000Z`, `gvg-gcp` last updated `200503240000Z`, and `gvg-vsm` last updated `201304260000Z`. The page says those MIBs are available from Grass Valley Customer Support. The fetched page does not print a factory community, a sysObjectID, or numeric OIDs. The earlier Karrera note records `gvg-vsm` last updated `200503240000Z`. Use the date printed by the manual for the frame being classified.
- Source: https://www.manualslib.com/manual/1991449/Belden-Grass-Valley-K-Frame.html?page=282

## Grass Valley K2 appliance MIBs

- PEN: 4947.
- Notes: A search index of the K2 Summit 10.1.3 appliance MIB page names `gvg-reg.mi2`, `gvg-element.mi2`, `gvg-prod.mi2`, `gvg-ssr.mi2` (`GVG-SSR-MIB`), `gvg-tcm.mi2`, and `gvg-manclient.mi2`. Direct fetch of that page and of the client MIB page returned HTTP 403. Public copies of those MIB files were not retrieved. The existing client note already names `gvg-drs` for the client.
- Source: https://wwwapps.grassvalley.com/manuals/k2_summit_v10.1.3/core/x-cc/content/topic/k2/spec/r_MIBK2ApplianceGrassValleySpec.html

## Ikegami OnePack II

- PEN: 15055.
- Notes: The OnePack II catalog lists SNMP monitoring for silence, input-signal presence, video format, sampling frequency, sync, and parity error on the named modules. The Ikegami broadcast download page lists `OnePackⅡ_MIBオブジェクトID一覧表` and `SNMP_TRAP設定アプリケーション` manuals. Both entries are marked as requiring personal-information registration. A direct request for download id `21-505` returned HTTP 404. The MIB object ID PDF was not retrieved, so no numeric OID was recorded.
- Source: https://www.ikegami.co.jp/dl/_jp/fff88a0a730017e30917ede26a84c720/
- Source: https://www.ikegami.co.jp/broadcast/download/

## Phabrix Qx

- PEN: 37018.
- Notes: The Qx user manual for software release 4.8, manual revision 22a, lists REST API and VNC in the network and automation section. A search of the fetched manual text did not find SNMP. Do not apply Leader LV7300 communities `LDRUser` and `LDRAdm` to a Qx without a Qx source.
- Source: https://www.leader.co.jp/uploads/2023/02/qx_e_4_8.pdf

## Wohler eAMP1-8M and eAMP1-16M

- PEN: 61398.
- Notes: The eAMP1-8M and eAMP1-16M user guide revision F documents a web GUI and, with the OPTe package, a JSON API. A search of the fetched guide text did not find SNMP. The existing eAMP1-S16 note already records the same API pattern.
- Source: https://cms.wohler.com/wp-content/uploads/eAMP1-8-M_Manual.pdf

## Canon MS-500

- PEN: 1602.
- SNMP versions: the MS-500 product page and spec sheet list SNMPv1, SNMPv2c, and SNMPv3 over MIB2.
- Notes: The checked product page and spec sheet do not print a community string, a sysObjectID, or a private OID. Canon support article ART139892 describes SNMP enable, community name, and MIB2, and says versions v1 and v2c are supported and v3 is unsupported. The fetched article text does not name MS-500, so that version statement is not applied to MS-500. The article does not print a factory community. Canon BCTV lens manuals checked in this pass do not mention SNMP.
- Source: https://www.usa.canon.com/shop/p/ms-500
- Source: https://s7d1.scene7.com/is/content/canon/MS-500-SpecSheetpdf
- Source: https://support.usa.canon.com/kb/s/article/ART139892
- Source: https://downloads.canon.com/bctv/BT1-B070-F_web.pdf

## ServiceNow use

Do not add a K-Frame, OnePack II, Qx, eAMP, or MS-500 System OID row until a walk records a sysObjectID. For MS-500, classify from MIB-II only after confirming the camera answers SNMP, and do not reuse Canon printer sysObjectID values.
