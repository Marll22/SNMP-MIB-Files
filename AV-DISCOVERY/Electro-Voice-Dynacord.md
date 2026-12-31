# Electro-Voice and Dynacord

SNMP identification notes for ServiceNow Discovery. Values below are taken from the cited sources.

## IRIS-Net and SONICUE systems

- PEN: 66644 (`Electro-Voice Dynacord, LLC`)
- Notes: The IRIS-Net product page lists Ethernet, CobraNet, CAN bus, USB, OMNEO, Dante, and AES70. SNMP is not in that protocol list. IRIS-Net is no longer under active development; Dynacord points current firmware to SONICUE. The IX amplifier security note lists OCA ports 55555-55557, HTTP 8090, websockets, and a third-party OpenInterface. SNMP and UDP 161 are not in that port table. No public Electro-Voice or Dynacord MIB was found.
- Source: https://products.electrovoice.com/na/en/iris-net
- Source: https://www.dynacord.com/product/iris-net
- Source: https://www.sonicue.com/permalink/sonicue-firmware-update/firmwares/readmes/IX_Series_Security_Precautions.pdf

## ServiceNow use

Do not add an SNMP classifier for these products from the sources checked. CobraNet cards, if present, may answer the Peak Audio MIB already in this repository.
