# Apple AirPlay

[Back to overview](../README.md)

## Discovery

AirPlay receivers publish `_airplay._tcp` and/or `_raop._tcp` over mDNS. The typical AirPlay service port is 7000; RAOP ports vary, so read the SRV record. Apple TV devices also publish `_mediaremotetv._tcp`, `_companion-link._tcp` and `_appletv-v2._tcp`.

```bash
avahi-browse -rt _airplay._tcp
avahi-browse -rt _raop._tcp
dns-sd -B _airplay._tcp local.
```

Example `_raop._tcp` advertisement:

```text
name: 5855CA1AE288@Apple TV
type: _raop._tcp
port: 49152
txt:
  txtvers=1
  ch=2
  cn=0,1,2,3
  sr=44100
  ss=16
  tp=UDP
  vs=130.14
  am=AppleTV2,1
  sf=0x4
```

## Distinguishing Apple and third-party receivers

| Evidence | Classification |
| --- | --- |
| `_airplay._tcp` `model` starts with `AppleTV` | Apple TV |
| `_airplay._tcp` `model` starts with `AudioAccessory` | Apple HomePod |
| `_raop._tcp` `am` starts with `AirPort` | Apple AirPort |
| `manufacturer` present and not Apple | Use the advertised manufacturer, for example Samsung TVs that advertise `manufacturer=Samsung...` |
| Another vendor-specific service on the same host | Prefer the vendor-specific service, such as `_sonos._tcp` or Denon SSDP |

RAOP values: `cn` lists codecs (0 PCM, 1 Apple Lossless, 2 AAC, 3 AAC-ELD). `et` lists encryption types (0 none, 1 RSA/AirPort Express, 3 FairPlay, 4 MFiSAP for third-party devices, 5 FairPlay SAP v2). These describe capabilities and are secondary to model and manufacturer.

## Fingerprints

| Protocol | Product family | Type | Identifier | Notes | Source |
| --- | --- | --- | --- | --- | --- |
| mDNS | Apple TV | service_type | `_mediaremotetv._tcp` | Home Assistant integration "apple_tv" matches this service type. | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/apple_tv/manifest.json>) |
| mDNS | Apple TV | service_type | `_companion-link._tcp` | Home Assistant integration "apple_tv" matches this service type. | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/apple_tv/manifest.json>) |
| mDNS | Apple TV | service_type | `_airport._tcp` | Home Assistant integration "apple_tv" matches this service type. | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/apple_tv/manifest.json>) |
| mDNS | Apple TV | service_type | `_sleep-proxy._udp` | Home Assistant integration "apple_tv" matches this service type. | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/apple_tv/manifest.json>) |
| mDNS | Apple TV | service_type | `_touch-able._tcp` | Home Assistant integration "apple_tv" matches this service type. | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/apple_tv/manifest.json>) |
| mDNS | Apple TV | service_type | `_appletv-v2._tcp` | Home Assistant integration "apple_tv" matches this service type. | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/apple_tv/manifest.json>) |
| mDNS | Apple TV | service_type | `_hscp._tcp` | Home Assistant integration "apple_tv" matches this service type. | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/apple_tv/manifest.json>) |
| mDNS | Apple TV | service_match | `_airplay._tcp ; TXT model=appletv*` | Home Assistant integration "apple_tv"; all listed conditions must match. Patterns use Home Assistant glob matching. | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/apple_tv/manifest.json>) |
| mDNS | Apple TV | service_match | `_airplay._tcp ; TXT model=audioaccessory*` | Home Assistant integration "apple_tv"; all listed conditions must match. Patterns use Home Assistant glob matching. | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/apple_tv/manifest.json>) |
| mDNS | Apple TV | service_match | `_airplay._tcp ; TXT am=airport*` | Home Assistant integration "apple_tv"; all listed conditions must match. Patterns use Home Assistant glob matching. | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/apple_tv/manifest.json>) |
| mDNS | Apple TV | service_match | `_raop._tcp ; TXT am=appletv*` | Home Assistant integration "apple_tv"; all listed conditions must match. Patterns use Home Assistant glob matching. | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/apple_tv/manifest.json>) |
| mDNS | Apple TV | service_match | `_raop._tcp ; TXT am=audioaccessory*` | Home Assistant integration "apple_tv"; all listed conditions must match. Patterns use Home Assistant glob matching. | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/apple_tv/manifest.json>) |
| mDNS | Apple TV | service_match | `_raop._tcp ; TXT am=airport*` | Home Assistant integration "apple_tv"; all listed conditions must match. Patterns use Home Assistant glob matching. | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/apple_tv/manifest.json>) |
| mDNS | Samsung Smart TV | service_match | `_airplay._tcp ; TXT manufacturer=samsung*` | Home Assistant integration "samsungtv"; all listed conditions must match. Patterns use Home Assistant glob matching. | [source](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/samsungtv/manifest.json>) |
| mDNS | AirPlay receivers | service_type | `_airplay._tcp` | AirPlay receiver; commonly TCP 7000. Implemented by Apple and third-party devices. | [source](<https://github.com/openairplay/airplay-spec/blob/00063da0e7f16c20fbfb5d29331334da1a89590a/src/service_discovery.md>) |
| mDNS | AirPlay audio receivers | service_type | `_raop._tcp` | RAOP audio service. Instance name is <MAC without separators>@<device name>. | [source](<https://github.com/openairplay/airplay-spec/blob/00063da0e7f16c20fbfb5d29331334da1a89590a/src/service_discovery.md>) |
| mDNS | AirPlay receivers | txt_key | `_airplay._tcp ; TXT model` | device model | [source](<https://github.com/openairplay/airplay-spec/blob/00063da0e7f16c20fbfb5d29331334da1a89590a/src/service_discovery.md>) |
| mDNS | AirPlay receivers | txt_key | `_airplay._tcp ; TXT manufacturer` | device manufacturer | [source](<https://github.com/openairplay/airplay-spec/blob/00063da0e7f16c20fbfb5d29331334da1a89590a/src/service_discovery.md>) |
| mDNS | AirPlay receivers | txt_key | `_airplay._tcp ; TXT serialNumber` | device serial number | [source](<https://github.com/openairplay/airplay-spec/blob/00063da0e7f16c20fbfb5d29331334da1a89590a/src/service_discovery.md>) |
| mDNS | AirPlay receivers | txt_key | `_airplay._tcp ; TXT fv` | device firmware version | [source](<https://github.com/openairplay/airplay-spec/blob/00063da0e7f16c20fbfb5d29331334da1a89590a/src/service_discovery.md>) |
| mDNS | AirPlay receivers | txt_key | `_airplay._tcp ; TXT osvers` | device OS version | [source](<https://github.com/openairplay/airplay-spec/blob/00063da0e7f16c20fbfb5d29331334da1a89590a/src/service_discovery.md>) |
| mDNS | AirPlay receivers | txt_key | `_airplay._tcp ; TXT deviceid` | Device ID. Usually MAC address of the device | [source](<https://github.com/openairplay/airplay-spec/blob/00063da0e7f16c20fbfb5d29331334da1a89590a/src/service_discovery.md>) |
| mDNS | AirPlay receivers | txt_key | `_airplay._tcp ; TXT features` | bitfield of supported [features](https://github.com/openairplay/airplay-spec/blob/00063da0e7f16c20fbfb5d29331334da1a89590a/src/features.md). This was originally a 32 bit value but it has since been expanded to a 64 bit value. To support both these types the mDNS value is encoded as two 32 bit values separated by comma with the comma and second 32 bit value being optional. | [source](<https://github.com/openairplay/airplay-spec/blob/00063da0e7f16c20fbfb5d29331334da1a89590a/src/service_discovery.md>) |
| mDNS | AirPlay receivers | txt_key | `_airplay._tcp ; TXT pw` | server is password protected | [source](<https://github.com/openairplay/airplay-spec/blob/00063da0e7f16c20fbfb5d29331334da1a89590a/src/service_discovery.md>) |
| mDNS | AirPlay receivers | txt_key | `_airplay._tcp ; TXT acl` | Access control level | [source](<https://github.com/openairplay/airplay-spec/blob/00063da0e7f16c20fbfb5d29331334da1a89590a/src/service_discovery.md>) |
| mDNS | AirPlay receivers | txt_key | `_airplay._tcp ; TXT srcvers` | airplay version | [source](<https://github.com/openairplay/airplay-spec/blob/00063da0e7f16c20fbfb5d29331334da1a89590a/src/service_discovery.md>) |
| mDNS | AirPlay receivers | txt_key | `_airplay._tcp ; TXT flags` | bitfield of [status flags](https://github.com/openairplay/airplay-spec/blob/00063da0e7f16c20fbfb5d29331334da1a89590a/src/status_flags.md) | [source](<https://github.com/openairplay/airplay-spec/blob/00063da0e7f16c20fbfb5d29331334da1a89590a/src/service_discovery.md>) |
| mDNS | AirPlay receivers | txt_key | `_airplay._tcp ; TXT pk` | public key | [source](<https://github.com/openairplay/airplay-spec/blob/00063da0e7f16c20fbfb5d29331334da1a89590a/src/service_discovery.md>) |
| mDNS | AirPlay receivers | txt_key | `_airplay._tcp ; TXT pi` | group_id / PublicCUAirPlayPairingIdentifier | [source](<https://github.com/openairplay/airplay-spec/blob/00063da0e7f16c20fbfb5d29331334da1a89590a/src/service_discovery.md>) |
| mDNS | AirPlay receivers | txt_key | `_airplay._tcp ; TXT psi` | PublicCUSystemPairingIdentifier | [source](<https://github.com/openairplay/airplay-spec/blob/00063da0e7f16c20fbfb5d29331334da1a89590a/src/service_discovery.md>) |
| mDNS | AirPlay receivers | txt_key | `_airplay._tcp ; TXT gid` | group UUID | [source](<https://github.com/openairplay/airplay-spec/blob/00063da0e7f16c20fbfb5d29331334da1a89590a/src/service_discovery.md>) |
| mDNS | AirPlay receivers | txt_key | `_airplay._tcp ; TXT gcgl` | group contains group leader / Group contains discoverable leader | [source](<https://github.com/openairplay/airplay-spec/blob/00063da0e7f16c20fbfb5d29331334da1a89590a/src/service_discovery.md>) |
| mDNS | AirPlay receivers | txt_key | `_airplay._tcp ; TXT igl` | is group leader | [source](<https://github.com/openairplay/airplay-spec/blob/00063da0e7f16c20fbfb5d29331334da1a89590a/src/service_discovery.md>) |
| mDNS | AirPlay receivers | txt_key | `_airplay._tcp ; TXT gpn` | group public name | [source](<https://github.com/openairplay/airplay-spec/blob/00063da0e7f16c20fbfb5d29331334da1a89590a/src/service_discovery.md>) |
| mDNS | AirPlay receivers | txt_key | `_airplay._tcp ; TXT hgid` | home group UUID | [source](<https://github.com/openairplay/airplay-spec/blob/00063da0e7f16c20fbfb5d29331334da1a89590a/src/service_discovery.md>) |
| mDNS | AirPlay receivers | txt_key | `_airplay._tcp ; TXT hmid` | household ID | [source](<https://github.com/openairplay/airplay-spec/blob/00063da0e7f16c20fbfb5d29331334da1a89590a/src/service_discovery.md>) |
| mDNS | AirPlay receivers | txt_key | `_airplay._tcp ; TXT pgcgl` | parent group contains discoverable leader | [source](<https://github.com/openairplay/airplay-spec/blob/00063da0e7f16c20fbfb5d29331334da1a89590a/src/service_discovery.md>) |
| mDNS | AirPlay receivers | txt_key | `_airplay._tcp ; TXT pgid` | parent group UUID | [source](<https://github.com/openairplay/airplay-spec/blob/00063da0e7f16c20fbfb5d29331334da1a89590a/src/service_discovery.md>) |
| mDNS | AirPlay receivers | txt_key | `_airplay._tcp ; TXT tsid` | 3008B5C8-9BD3-4479-A564-90BFB3D780C0 | [source](<https://github.com/openairplay/airplay-spec/blob/00063da0e7f16c20fbfb5d29331334da1a89590a/src/service_discovery.md>) |
| mDNS | AirPlay receivers | txt_key | `_airplay._tcp ; TXT rsf` | required sender features | [source](<https://github.com/openairplay/airplay-spec/blob/00063da0e7f16c20fbfb5d29331334da1a89590a/src/service_discovery.md>) |
| mDNS | AirPlay receivers | txt_key | `_airplay._tcp ; TXT protovers` | protocol version | [source](<https://github.com/openairplay/airplay-spec/blob/00063da0e7f16c20fbfb5d29331334da1a89590a/src/service_discovery.md>) |
| mDNS | AirPlay receivers | txt_key | `_airplay._tcp ; TXT vv` | vodka version</td> | [source](<https://github.com/openairplay/airplay-spec/blob/00063da0e7f16c20fbfb5d29331334da1a89590a/src/service_discovery.md>) |
| mDNS | AirPlay receivers | txt_key | `_raop._tcp ; TXT txtvers` | 1 — TXT record version 1 | [source](<https://github.com/openairplay/airplay-spec/blob/00063da0e7f16c20fbfb5d29331334da1a89590a/src/service_discovery.md>) |
| mDNS | AirPlay receivers | txt_key | `_raop._tcp ; TXT ch` | 2 — audio channels: stereo | [source](<https://github.com/openairplay/airplay-spec/blob/00063da0e7f16c20fbfb5d29331334da1a89590a/src/service_discovery.md>) |
| mDNS | AirPlay receivers | txt_key | `_raop._tcp ; TXT cn` | 0,1,2,3 — audio codecs | [source](<https://github.com/openairplay/airplay-spec/blob/00063da0e7f16c20fbfb5d29331334da1a89590a/src/service_discovery.md>) |
| mDNS | AirPlay receivers | txt_key | `_raop._tcp ; TXT et` | 0,3,5 — supported encryption types | [source](<https://github.com/openairplay/airplay-spec/blob/00063da0e7f16c20fbfb5d29331334da1a89590a/src/service_discovery.md>) |
| mDNS | AirPlay receivers | txt_key | `_raop._tcp ; TXT md` | 0,1,2 — supported metadata types | [source](<https://github.com/openairplay/airplay-spec/blob/00063da0e7f16c20fbfb5d29331334da1a89590a/src/service_discovery.md>) |
| mDNS | AirPlay receivers | txt_key | `_raop._tcp ; TXT pw` | false — does the speaker require a password? | [source](<https://github.com/openairplay/airplay-spec/blob/00063da0e7f16c20fbfb5d29331334da1a89590a/src/service_discovery.md>) |
| mDNS | AirPlay receivers | txt_key | `_raop._tcp ; TXT sr` | 44100 — audio sample rate: 44100 Hz | [source](<https://github.com/openairplay/airplay-spec/blob/00063da0e7f16c20fbfb5d29331334da1a89590a/src/service_discovery.md>) |
| mDNS | AirPlay receivers | txt_key | `_raop._tcp ; TXT ss` | 16 — audio sample size: 16-bit | [source](<https://github.com/openairplay/airplay-spec/blob/00063da0e7f16c20fbfb5d29331334da1a89590a/src/service_discovery.md>) |
| mDNS | AirPlay receivers | txt_key | `_raop._tcp ; TXT tp` | UDP — supported transport: TCP or UDP | [source](<https://github.com/openairplay/airplay-spec/blob/00063da0e7f16c20fbfb5d29331334da1a89590a/src/service_discovery.md>) |
| mDNS | AirPlay receivers | txt_key | `_raop._tcp ; TXT vs` | 130.14 — server version 130.14 | [source](<https://github.com/openairplay/airplay-spec/blob/00063da0e7f16c20fbfb5d29331334da1a89590a/src/service_discovery.md>) |
| mDNS | AirPlay receivers | txt_key | `_raop._tcp ; TXT am` | AppleTV2,1 — device model | [source](<https://github.com/openairplay/airplay-spec/blob/00063da0e7f16c20fbfb5d29331334da1a89590a/src/service_discovery.md>) |
| mDNS | AirPlay receivers | txt_key | `_raop._tcp ; TXT --` | --- — ----------- | [source](<https://github.com/openairplay/airplay-spec/blob/00063da0e7f16c20fbfb5d29331334da1a89590a/src/service_discovery.md>) |
| mDNS | AirPlay receivers | txt_key | `_raop._tcp ; TXT 0` | 17 — text | [source](<https://github.com/openairplay/airplay-spec/blob/00063da0e7f16c20fbfb5d29331334da1a89590a/src/service_discovery.md>) |
| mDNS | AirPlay receivers | txt_key | `_raop._tcp ; TXT 1` | 15 — artwork | [source](<https://github.com/openairplay/airplay-spec/blob/00063da0e7f16c20fbfb5d29331334da1a89590a/src/service_discovery.md>) |
| mDNS | AirPlay receivers | txt_key | `_raop._tcp ; TXT 2` | 16 — progress | [source](<https://github.com/openairplay/airplay-spec/blob/00063da0e7f16c20fbfb5d29331334da1a89590a/src/service_discovery.md>) |
| mDNS | AirPlay receivers | txt_key | `_raop._tcp ; TXT ` | 50 — bplist | [source](<https://github.com/openairplay/airplay-spec/blob/00063da0e7f16c20fbfb5d29331334da1a89590a/src/service_discovery.md>) |
| mDNS | KeynoteAccess is used for sending remote requests/responses when controlling a slideshow with Keynot | service_type | `_keynoteaccess._tcp` | IANA registration: KeynoteAccess is used for sending remote requests/responses when controlling a slideshow with Keynote Remote | [source](<https://www.iana.org/assignments/service-names-port-numbers/service-names-port-numbers.csv>) |
| mDNS | DNS-SD service | dns_sd_service_name | `_dacp` | Legacy DNS-SD registry. The registry lists the service name only; DNS-SD would use _<name>._tcp or _<name>._udp. Entry: dacp Digital Audio Control Protocol (iTunes) | [source](<https://www.dns-sd.org/ServiceTypes.html>) |
| mDNS | DNS-SD service | dns_sd_service_name | `_appletv` | Legacy DNS-SD registry. The registry lists the service name only; DNS-SD would use _<name>._tcp or _<name>._udp. Entry: appletv Apple TV | [source](<https://www.dns-sd.org/ServiceTypes.html>) |
| SNMP | Apple | sysobjectid_prefix | `1.3.6.1.4.1.63` | Existing AV-DISCOVERY data; enterprise prefix only. 1 row(s) for this manufacturer in the existing SNMP table. | [source](<https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/airport.yaml>) |

## CMDB mapping

Use `deviceid` from AirPlay or the MAC portion of the RAOP instance name to correlate the two services. Map `model` or `am` to model, `serialNumber` to serial number, and `fv` or `osvers` to firmware/OS when present. An AirPlay-only observation should create or update a generic media device with the AirPlay capability unless other fields identify the vendor.

Existing SNMP data is indexed in [AV-DISCOVERY/README.md](../../AV-DISCOVERY/README.md).

## Sources

- [Open AirPlay: service discovery](<https://github.com/openairplay/airplay-spec/blob/00063da0e7f16c20fbfb5d29331334da1a89590a/src/service_discovery.md>) — Community documentation; no license file found, so linked only.
- [Open AirPlay: GET /info](<https://openairplay.github.io/airplay-spec/audio/rtsp_requests/get_info.html>)
- [Home Assistant Apple TV manifest](<https://github.com/home-assistant/core/blob/fa6bf8a76258bf51b9fecfc80e38f748ad04685e/homeassistant/components/apple_tv/manifest.json>)
- [postlund/pyatv](<https://github.com/postlund/pyatv/tree/b277a4c8222ecdcbaab8a24e3e713ca44765adb4>) — Python library for Apple TV and AirPlay discovery and control.
- [FDH2/UxPlay](<https://github.com/FDH2/UxPlay/tree/026f9ba0a59d41002958e32f594c50d4be12c687>) — Open-source AirPlay receiver.

## GET /info added January 1, 2027

AirPlay receivers answer RTSP `GET /info` with a binary plist. Fields include `deviceID` (MAC address), `model` (example `AppleTV2,1`), `manufacturer`, `name`, `sourceVersion` and `features`. Apple TV model identifiers in mDNS `_device-info._tcp` and in DHCP are listed in the CSV. See [AV-CONTROL-QUERY-PROTOCOLS.md](../AV-CONTROL-QUERY-PROTOCOLS.md).
