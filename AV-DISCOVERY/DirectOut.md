# DirectOut

SNMP identification notes for ServiceNow Discovery. Values below are taken from the cited sources.

## PRODIGY.MC

- PEN: 40740
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: `model` `1.3.6.1.4.1.40740.1.1.1.1`
- Serial OID: `serial` `1.3.6.1.4.1.40740.1.1.1.2`
- Firmware OID: version table described in the MIB as firmware and hardware versions. A single firmware scalar was not selected.
- MAC OID: `macAddress` is listed in the prodigyMC object group.
- Other useful OIDs: module identity `directOutGlobal` is `1.3.6.1.4.1.40740.2`.
- SNMP versions: DirectOut SNMP help says the implementation supports SNMP v1/v2.
- Notes: The PRODIGY.MC v26.10.1 software page publishes `prodigyMC_SNMP_MIB.zip`, which contains `prodigyMC_v1.mib` and `prodigyMC_v2c.mib`. Both use module name `DirectOutGlobal`. The SMIv2 file passed `smilint -l 3` with a missing-revision warning, compiled with pysmi, and snmptranslate resolved `serial`. It was stored as `D/DirectOut/DIRECTOUTGLOBAL.mib`. The SMIv1 file was not stored beside it because the module name is the same. `ProdigyMP.mib` failed syntax checks and was not committed.
- Source: https://www.directout.eu/download/software-prodigy-mc-v26-10-1-stable/
- Source: https://www.directout.eu/wp-content/uploads/m1k2/www_ship/en/help/snmp.html

## ServiceNow use

Classify PRODIGY.MC units with the model and serial OIDs after a walk confirms PEN 40740.
