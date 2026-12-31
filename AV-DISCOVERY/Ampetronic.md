# Ampetronic

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## C-Series and T-Series hearing loop drivers

- PEN: 48943
- sysObjectID: protocol guide says sysObjectID `1.3.6.1.2.1.1.2` is not supported in the firmware described
- sysDescr pattern: protocol guide says sysDescr defaults to `Ampetronic Hearing Loop Driver`
- Model OID: protocol guide says sysName defaults to the driver model
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: protocol guide lists ifPhysAddress `1.3.6.1.2.1.2.2.1.6` as a useful status OID
- Other useful OIDs: traps are under `1.3.6.1.4.1.48943.0`. Power On is `.21`. Channel A Open Loop is `.5`. Heat Sink Too Hot is `.14`. The public MIB names those traps. Protocol guide says GET uses selected MIB-II objects and that private status objects beyond traps are not described as available.
- SNMP versions: firmware v1.6.0 and later support v1 and v2c together, v2c only, or v3. v3 is the default on a fresh unit. Earlier firmware used v1 traps.
- Notes: SNMP is disabled by default and must be enabled in the web interface. Default v1/v2c communities are `public` for read and traps and `private` for write. Default v3 user, auth password, and privacy password are `ampetronic`, with authPriv, SHA1-96, and AES-128. Engine ID is `80 00 BF 2F 80` followed by the MAC address. Official zip `EAB00179-1-AmpetronicCTSeries.zip` contains `Ampetronic-C-T-Series-MIB`. pysmi compiled the module and snmptranslate resolved `powerOn` to `1.3.6.1.4.1.48943.0.21`. `smilint -l 3` reported `{last-subid-zero}` because `fatalFirmwareError` is assigned `{ errorTraps 0 }`, which matches trap number 0 in the protocol guide. The MIB file was not committed. Trap OIDs are indexed as web-documented rows.
- Source: https://www.ampetronic.com/wp-content/uploads/EAB00179-1-AmpetronicCTSeries.zip
- Source: https://www.ampetronic.com/wp-content/uploads/UP39808-4-C-Series-Protocol-Guide.pdf
- Source: https://www.ampetronic.com/products/c10-2-multiloop-hearing-loop-driver/

## ServiceNow use

Classify with sysDescr `Ampetronic Hearing Loop Driver` and sysName equal to the driver model. Do not rely on sysObjectID. Use ifPhysAddress for MAC when a walk shows it is populated. Map traps with the indexed `1.3.6.1.4.1.48943.0` numbers.
