# SVP Broadcast Microwave

SNMP identification notes for ServiceNow Discovery. Every OID below is taken from the cited manual. The printed MIB was not committed as a `.mib` file.

## HDR-70 and MANO receivers

- PEN: IANA assigns 29744 to SVP Broadcast Microwave S.L. The printed `HDR70_RECEIVER-MIB` places `svpbm` at `{ enterprises 126 }`. IANA assigns 126 to DSET Corporation. Confirm the enterprise number on a walk before using the printed tree.
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not defined in the printed MIB
- Serial OID: not defined in the printed MIB
- Firmware OID: not defined in the printed MIB
- MAC OID: not defined in the printed MIB. The HDT-02 manual shows a Web&SNMP MAC field on the front panel.
- Other useful OIDs, as printed under enterprises 126: `hdrInputSel` `1.3.6.1.4.1.126.1.1`; `hdrDecoderModer` `1.3.6.1.4.1.126.1.2`; `hdrVoltage` `1.3.6.1.4.1.126.1.3`; `hdrTemperature` `1.3.6.1.4.1.126.1.4`; `hdrStatusONOFF` `1.3.6.1.4.1.126.1.5`; `hdrStatusInput` `1.3.6.1.4.1.126.1.6`; `hdrStatusDecoder` `1.3.6.1.4.1.126.1.7`; `hdrLocationPlace` `1.3.6.1.4.1.126.1.8`; `hdrTrapIpAddress` `1.3.6.1.4.1.126.1.9`; `rfIndex` `1.3.6.1.4.1.126.2.1`; `rfFreq` `1.3.6.1.4.1.126.2.2` in kHz; `rfLevel` `1.3.6.1.4.1.126.2.3` as a percentage from 0 to 99. The printed MIB also names a traps node at `{ svpbm 16 }`.
- SNMP versions: the manuals say the agent is MIB-II compliant. They do not name v1, v2c, or v3.
- Notes: The MANO mobile diversity receiver manual V9.8 and the HDR-70 manuals print `HDR70_RECEIVER-MIB`. The printed text uses SMIv1 `ACCESS` and imports `IpAddress` is used by `hdrTrapIpAddress` without an import in the extracted text. `www.svpbm.com` redirected to SVP Aerospace and did not publish a standalone MIB file. The printed module was indexed as web-documented OIDs only.
- Source: https://manuals.plus/m/1fd5501c65884cc3de4314e6460c69fea6233fbe6cb8d609f59a4837c65d7652.pdf
- Source: https://www.manualslib.com/manual/1105848/Svp-Hdr-70.html
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## ServiceNow use

Walk the device and record `sysObjectID.0` before adding a classifier. Do not assume PEN 29744 or PEN 126 until the walk shows which enterprise root the agent returns. Temperature, RF frequency, and RF level are the printed monitoring objects.
