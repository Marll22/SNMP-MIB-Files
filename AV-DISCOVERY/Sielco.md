# Sielco

SNMP identification notes for ServiceNow Discovery.

## SEXC30REMC remote-control board

- PEN used by the published agent: 17096. IANA registers 17096 as Invesco Institutional, Fixed Income Group. Do not treat 17096 as an IANA assignment to Sielco.
- sysObjectID: not published in the sources checked
- Model OID: `model` `1.3.6.1.4.1.17096.1.2`
- Serial OID: `serial` `1.3.6.1.4.1.17096.1.7`
- Firmware OID: `fwver` `1.3.6.1.4.1.17096.1.9`
- MAC OID: `macaddress` `1.3.6.1.4.1.17096.5.4`
- Other useful OIDs: manufacturer string `manifacturer` `1.3.6.1.4.1.17096.1.6`; agent version `verAgent` `.1.11`. The manual spells the manufacturer object `manifacturer`.
- SNMP versions: the manual says the agent supports GET and SET on UDP 161 and traps on UDP 162.
- Notes: The SEXC30REMC manual names the agent `sielcoagent` and the MIB `Sielco_MibV212.mib`. Read and write community are both `sielco`. The same OID tree is used by the Broadcast Electronics Marti `BEagent` MIB, whose community example is `BE`. No IANA enterprise number for Sielco was found. The Sielco MIB file was not retrieved as a downloadable public file in this pass. OIDs were indexed from the manual appendix.
- Source: https://www.sielco.org/en/manuals
- Source: https://manuals.plus/m/72e46a3841eb2adff4d2b9ff1862f04fdc290589214d4a893f9ec931a5b7f6b8.pdf
- Source: https://www.sielco.org/en/product/sexc30remc-e-remd-48

## ServiceNow use

Classify with the model and manufacturer strings after a walk of `1.3.6.1.4.1.17096`. Use serial `1.3.6.1.4.1.17096.1.7` and MAC `1.3.6.1.4.1.17096.5.4` only after the walk confirms those objects. Do not create a sysObjectID row until a source publishes one.
