# IANA broadcast follow-ups

SNMP identification notes for ServiceNow Discovery. Every statement below is taken from the cited source. Empty OID fields mean the checked source did not publish that value.

## DELEC Oratis

- PEN: 38000, DELEC Audio- und Videotechnik GmbH
- Notes: The DataMiner Oratis Matrix connector polls SNMP on port 161. Connector defaults are public for reads and private for writes. The connector can disable SNMP polling. It monitors slot temperature, voltage, PSU status, card availability, and crosspoints. oidref lists no child objects under 38000. No public DELEC MIB was found.
- Source: https://docs.dataminer.services/connector/doc/Delec_Oratis_Matrix.html
- Source: https://oidref.com/1.3.6.1.4.1.38000

## Waves Audio

- PEN: 29983
- Notes: oid-base records the enterprise root. No public Waves MIB was found in this pass.
- Source: https://oid-base.com/get/1.3.6.1.4.1.29983

## Elan Audio

- PEN: 48346
- Notes: oidref lists only the enterprise root. No public MIB was found.
- Source: https://oidref.com/org/iana-pen-48346

## Dantek Computer Systems

- PEN: 17181
- Notes: IANA assigns 17181 to Dantek Computer Systems, Inc. oidref lists only the enterprise root. No public MIB was found. This registration was checked because the name resembles Dante; it is not an Audinate registration.
- Source: https://oidref.com/org/haanpaa-dan

## Audiofon

- PEN: 12449, Audiofon Chat & Play GmbH
- Notes: IANA records the enterprise. No public Audiofon MIB was found in this pass.
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## Thomson Broadcast

- PEN: 2258, THOMSON BROADCAST SYSTEMS
- Notes: A Thomson Broadcast product note says the DREAMLINE II transmitter range has a web server and an SNMP agent for transmitter status and faults. No public Thomson Broadcast MIB was found. Grass Valley USA holds a separate PEN, 4947.
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## EMCEE Broadcast Products

- PEN: 2041
- Notes: FCC records list EMCEE transmitters through 2009. No public EMCEE MIB was found.
- Source: https://www.fccinsights.com/emcee-broadcast-products

## Thales Broadcast and Multimedia

- PEN: 8711
- Notes: DataMiner connectors for the Thales S7HP transmitter and Thales Amber remultiplexer poll SNMP. Connector defaults are public and private. The Amber connector documents product model, serial number, part number, and software versions, but the public connector page does not print the numeric OIDs. The repository `T/Thales/` folder contains a payShield MIB, which is a different Thales product line. No public Amber or S7HP MIB was retrieved.
- Source: https://docs.dataminer.services/connector/doc/Thales_Amber_Technical.html
- Source: https://docs.dataminer.services/connector/doc/Thales_S7HP_Technical.html

## Advanced Digital Broadcast

- PEN: 14810
- Notes: No public ADB MIB was found in LibreNMS or the other catalogs checked. Operator firmware packages were not available in this pass.
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## ServiceNow use

Record the PEN and the documented SNMP behavior. Do not invent OIDs that the sources did not print.
