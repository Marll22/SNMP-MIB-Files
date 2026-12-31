# Bosch Praesideo and PRS-1AIP1

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source.

## PRS-1AIP1 IP Audio Interface

- PEN: the operating manual places Bosch-specific objects under Barix enterprise 17491, not under Bosch security PEN 3967
- sysObjectID: not published in the sources checked
- Other useful OIDs: MIB-II; audio left and right channel states at `1.3.6.1.4.1.17491.2.1.1`; Bosch branch `1.3.6.1.4.1.17491.10.2`; PRS-1AIP1 faults `1.3.6.1.4.1.17491.10.2.1.1`. One trap delivers a 16-bit fault register and a fault reason.
- SNMP versions: the manual documents an SNMP agent and a trap target. A datasheet listing says SNMP v1 and MIB-II.
- Notes: The manual says the formal MIB is `BARIXOEMBOSCH.MIB` on the product CD or Bosch restricted download page. A public copy of that MIB file was not retrieved. Firmware zip download was not retrieved in this pass. Numeric branch OIDs from the manual are indexed in `OID/B/Barix/OIDS.csv`.
- Source: https://resources.keenfinity.tech/public/documents/PRS_1AIP1_SWM_Operation_Manual_enUS_9007201127716619.pdf

## Praesideo CobraNet devices

- Notes: Praesideo installation instructions say CobraNet Discovery can monitor CobraNet SNMP variables, including sysDescription, errorCount, ifInErrors, and bundle receive/transmit status. Those variables are CobraNet Programmer's Reference objects, already related to the Peak Audio CobraNet MIB in this repository. No separate public Praesideo MIB was found. BIS integration uses the Praesideo OPC server.
- Source: https://www.surveillance-video.com/media/lanot/attachments/customimport/PRS-NCO3-US-User-Manual.pdf

## ServiceNow use

For PRS-1AIP1, probe the Barix OEM branch only after a walk confirms enterprise 17491. Do not classify the interface from Bosch camera PEN 3967.
