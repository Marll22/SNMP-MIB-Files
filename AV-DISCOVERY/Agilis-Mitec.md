# Agilis and Mitec

SNMP identification notes for ServiceNow Discovery.

## Agilis integrated BUC

- PEN: 18210, Agilis Communication Technologies Pte Ltd
- sysObjectID: not published in the sources checked
- sysDescr pattern: the compiled MIB default for the private sysDescr object is `AGILIS INTEGRATED BUC`. That string is a MIB default, not a recorded live sysDescr.
- Model OID: `modelNo` `1.3.6.1.4.1.18210.2.4.2.4`
- Serial OID: `serialNo` `1.3.6.1.4.1.18210.2.4.2.5`
- Firmware OID: oidview names `bucFwVer` `1.3.6.1.4.1.18210.2.4.2.9`. A compiled JSON copy of the same module uses `bucFirmwareVersion` at `.2.4.2.6` and `sspaFirmwareVersion` at `.2.4.2.7`. The raw ASN.1 file was not retrieved, so both published name sets are recorded and neither was committed as a MIB.
- MAC OID: not published in the sources checked
- Other useful OIDs: `temperature` `1.3.6.1.4.1.18210.2.4.3.3`; `rfOutputPower` `.2.4.3.2`; `rfReflectedPower` `.2.4.3.4`.
- SNMP versions: BUC manual says SNMP manager requests use port 161 and traps use port 162. Default agent IP in that manual is 192.168.1.1.
- Notes: oidview publishes the compiled tree for `AGILIS-PROD-INTEGRATED-BUC-MIB`. Direct oidview download returned HTTP 403. The vendor site `agilissatcom.com` failed the TLS handshake from this host. The manual says the MIB is on the product CD or at www.agilissatcom.com. No raw MIB file was committed.
- Source: https://www.oidview.com/mibs/18210/AGILIS-PROD-INTEGRATED-BUC-MIB.html
- Source: https://gist.github.com/pmoelgaard/dbf0899e65c33d4f44d7ed23264058e8

## Mitec BUC

- PEN: not confirmed in the sources checked
- Model, serial, firmware, and MAC OIDs: not published in the sources checked
- SNMP versions: MTX manual says SNMP version 1, port 161, traps disabled. Default IP 169.254.1.1. Host name is `MTC` plus the last 8 digits of the serial number.
- Notes: The manual names MIB file `Mitec-BUC-MIB.mib` and says to request it from Mitec. No public MIB file was found. sat-nms documents an SNMP driver for the Mitec TX uplink controller.
- Source: https://manualzz.com/doc/7209737/mitecvsat-mtx-5-40-watt-block-up-converter-operation-and-ma...
- Source: https://satservicegmbh.de/files/satnms/doc/MNC/manual/device-driver-descriptions-mitec-tx.html

## ServiceNow use

Classify an Agilis integrated BUC only after a walk confirms `1.3.6.1.4.1.18210.2.4`. Prefer `serialNo` and `modelNo`. Confirm the firmware descriptor on the device before choosing between the two published firmware name sets. Do not classify a Mitec BUC from SNMP alone until a MIB or numeric OID is obtained.
