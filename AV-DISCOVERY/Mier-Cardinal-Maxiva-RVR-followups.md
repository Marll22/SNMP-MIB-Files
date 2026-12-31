# Mier, Cardinal, Maxiva, RVR TEX-TFT, and transmitter follow-ups

SNMP identification notes for ServiceNow Discovery. Numeric OIDs are from stored modules, LibreNMS discovery files, published manuals, and `snmptranslate` where noted. Pull request #14 updates Nokia, Sensatronics, Aruba, Hirschmann, Huawei, and related files, so this branch does not change those files.

## Mier Comunicaciones and Commtia Systems

- PEN: 13531. The current IANA name is Commtia Systems S.A. The OID repository lists the first registration address as Mier Comunicaciones, S.A. Spain.
- Notes: The earlier Mier row left the PEN blank because IANA 1224 is Mier Communications Inc., a different registration. DataMiner documents SNMP on the 50N0176 MTDT transmitter with port 161 and connector defaults public and private. No public Mier MIB or sysObjectID was found.
- Source: https://oid-base.com/get/1.3.6.1.4.1.13531
- Source: https://docs.dataminer.services/connector/doc/Mier_Comunicaciones_50N0176_MTDT.html

## dB Broadcast Cardinal iMDU

- Notes: The Cardinal iMDU12B handbook documents SNMP monitoring and control, SNMPv3 on firmware 1.1.0.x and later, and traps for mains loss, fuse failure, and output status. Default v2c communities in the handbook are read `public`, write `private`, and trap `trap`. The handbook says to request the MIB from support and recommends the `model` object in `infoGroup` for MIB browsers. No numeric OID or enterprise number was printed. Serial number is available from the serial command `SERNO?`, not from a published SNMP OID.
- Source: https://dbbroadcast.co.uk/wp-content/uploads/2025/11/cardinal_user_manual_v2.05.pdf

## GatesAir Maxiva ULX

- PEN: Harris enterprise 290. IANA lists 290 as L3Harris Corporation. GatesAir also holds PEN 43768.
- Notes: The Maxiva ULX manual says the transmitter supports SNMPv1, SNMPv2c, and SNMPv3. It serves the Harris transmitter base MIB and IRT DVB and DAB single-transmitter MIBs. The transmitters branch is `1.3.6.1.4.1.290.9.2.1`. The public HARRIS-TRANSMISSION-SMI comment assigns ULX to transmitters 24. The manual says the serial number is entered at the factory and shown on the GUI. It does not print a serial OID. Pull request #14 stores HARRIS-TX-BASE-MIB, so this branch does not add that file.
- Source: https://manualzz.com/doc/847754/harris-broadcast-ulx-3200an--ulx-1600at--ulx-1100dv--ulx-...

## RVR TEX-TFT telemetry

- PEN: 13963, R.V.R. Elettronica SpA, is the enterprise already recorded for TELINK interfaces.
- Notes: The TEX-TFT telemetry manual says the MIB is the manufacturer's property and may not be freely distributed. A browser example loads `rv-electronica.mib` and prints IP-address object `1.3.6.1.4.1.21895.2.1.1`. Another example prints `1.3.6.1.4.1.19614.100.35.1.1.1` for total transmitter light power. IANA currently lists 21895 as Delta-Soft Ltd and 19614 as Business Port Systems Inc. Do not classify RVR from those two enterprise numbers without a live walk.
- Source: https://manuals.plus/m/962c78a81e366dbd4ffdaeb9e431e51df28871795f3c7c761d76368b285efcbf_optim.pdf

## TEM Opera Plus and Electrolink

- TEM: The Opera Plus telemetry page says the optional 13KTCPIP5 board supports SNMP. No public TEM MIB or enterprise OID was found.
- Electrolink: The DataMiner connector monitors FM transmitters over SNMPv2 and reads forward power, reflected power, temperature, and supply values. The connector page does not print numeric OIDs. No public Electrolink MIB was found.
- Source: https://www.tem-italy.it/en/fm-products/telemetry-option/
- Source: https://docs.dataminer.services/connector/doc/Electrolink_FM_Transmitter_Technical.html

## Sensatronics EM1 and Nokia 1830 serial follow-ups

- Sensatronics EM1 detection sysObjectID: LibreNMS matches `1.3.6.1.4.1.16174.1.1.3`. The existing Sensatronics row already records EM1 model, serial, and firmware objects.
- Nokia 1830: LibreNMS discovery tries `tnShelfSerialNum.1`, then `tnShelfSerialNumber.1`, then `tnShelfRiSerialNumber.1`. The stored Nokia index lists `tnShelfSerialNum` as Integer32 at `1.3.6.1.4.1.7483.2.2.1.1.2.1.1.1.4` and `tnShelfSerialNumber` as a string at `1.3.6.1.4.1.7483.2.2.1.1.2.1.1.1.12`. Use the string object for the chassis serial.

## DiGiCo and AEQ Capitol IP rechecks

- DiGiCo: The SD and Quantum software reference manual text checked in this pass does not mention SNMP. The existing DiGiCo row records OSC control.
- AEQ Capitol IP: The Capitol IP12 user manual text checked in this pass does not mention SNMP. Control is described as TCP/IP over Ethernet. The existing AEQ row covers Phoenix codecs, which do document SNMP.

## ServiceNow use

Record PEN 13531 for Mier Comunicaciones only with the Commtia rename noted. For Cardinal iMDU, request the vendor MIB before adding a sysObjectID classifier. For Nokia 1830, prefer `tnShelfSerialNumber` over the Integer32 `tnShelfSerialNum`.
