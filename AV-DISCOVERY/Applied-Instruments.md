# Applied Instruments

SNMP identification notes for ServiceNow Discovery.

## RFSD-2XA signal monitor

- PEN: 16294
- sysObjectID: not published in the sources checked
- Serial OID: not published in the sources checked. The public RFSD-2XA MIBs do not define a serial object.
- Model OID: not published as a dedicated object. The SMI names the product root `aiRfsd2XA`.
- Other useful OIDs: `APPLIEDIN-SMI` places `aiRfsd2XA` at `1.3.6.1.4.1.16294.1.3`. Version roots are `.1.3.1` through `.1.3.4`. The V03 module identity clause assigns `aiRfsd2XAV03` to `{ aiRfsd2XA 1 }`, which the SMI assigns to version 1. Run state is `runState` under that module identity. Channel level is `actMeasLevdBm`.
- SNMP versions: the operation manual describes community names and trap destinations. It does not name the SNMP version.
- Notes: Applied Instruments publishes `AppliedInstrumentsSmi.mib` and `AppliedInsRfsd2XA01.mib` through `AppliedInsRfsd2XA03.mib`. The files failed `smilint -l 3` because of syntax errors, including `N/A(3)` in an enumeration, lowercase `status`, and SMIv1 `ACCESS`. The files were not committed. OIDs were indexed from the published file text. The V03 objects were numbered under the module identity assignment `{ aiRfsd2XA 1 }`. A walk should confirm whether the agent uses `.1.3.1` or the SMI version-3 root `.1.3.3`.
- Source: http://www.appliedin.com/www/products/RFSD-2XA_Software_Updates.html
- Source: http://www.appliedin.com/downloads/RFSD-2XA/AppliedInstrumentsSmi.mib
- Source: http://www.appliedin.com/downloads/RFSD-2XA/AppliedInsRfsd2XA03.mib

## ServiceNow use

Walk `1.3.6.1.4.1.16294` and record the product root the agent actually answers. Do not invent a serial OID.
