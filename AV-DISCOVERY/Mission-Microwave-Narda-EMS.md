# Mission Microwave, Narda Satellite Networks, EMS Satcom, and Tampa Microwave

SNMP identification notes for ServiceNow Discovery.

## Mission Microwave

- PEN: 48246
- sysObjectID: not published in the sources checked
- Serial OID: not published as a numeric OID. The SatService driver reads model, serial, firmware, hardware version, and bootloader over SNMP and exposes them as `info.model`, `info.serial`, and `info.firmware`.
- SNMP versions: Javelin product page lists SNMPv3. The SatService driver was tested with SNMPv3 user `userrw` and MD5. The same driver page also documents community strings and default `public`.
- Notes: No public Mission Microwave MIB file or numeric product OID was retrieved. The SatService authentication example is recorded only as a published driver note.
- Source: https://www.missionmicrowave.com/product/javelin-ku-100/
- Source: https://satservicegmbh.de/files/satnms/doc/MNC/drv-manual/device-driver-descriptions-missionmicrowave-sspa.html
- Source: https://oid-base.com/get/1.3.6.1.4.1.48246

## L-3 Communications/Narda Satellite Networks

- PEN: 25237
- Notes: IANA registers L-3 Communications/Narda Satellite Networks as 25237. This is separate from Miteq PEN 14994. No public MIB or product OID was found.
- Source: https://www.iana.org/assignments/enterprise-numbers/?page=253

## EMS Satcom

- PEN: 32729
- Notes: IANA registers EMS Satcom as 32729. No public MIB or product OID was found.
- Source: https://www.iana.org/assignments/enterprise-numbers/?page=328

## Tampa Microwave

- PEN: 55744
- Notes: IANA registers Tampa Microwave as 55744. Public brochure pages list satellite terminals. No public MIB or product OID was found.
- Source: https://oidref.com/org/iana-pen-55744
- Source: https://www.tampamicrowave.com/brochures/

## ServiceNow use

Walk the enterprise root after a device answers. Do not invent serial OIDs for these vendors. For Mission Microwave, confirm the numeric serial OID on a live walk before adding a Discovery pattern.
