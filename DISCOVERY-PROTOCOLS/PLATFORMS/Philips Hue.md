# Philips Hue

- mDNS service `_hue._tcp`. The instance name is `Philips Hue - xxxxxx`, where xxxxxx is the last 6 digits of the bridge ID.
- TXT keys `bridgeid` and `modelid`. Example bridgeid `001788FFFE25B8F8`, modelid `BSB002`.
- Cloud discovery at `https://discovery.meethue.com` returns bridge id, internal IP address, MAC address and name.
- SSDP discovery was deprecated in favor of mDNS and disabled in Q2 2022.
- Recog TLS subject: `CN=<16 hex>,O=Philips Hue,C=NL`.
- OUIs registered to Philips Lighting BV and Signify are listed in the CSV.

`_hue._tcp` was already in the December 31 CSV.

Source: [Hue bridge discovery notes](https://gist.github.com/dennishn/b3ca8a794552c2622dcad543e2ccaa06/raw/d965fbeb124d38144f94d9f70d3b6b3bb460f115/hue-bridge-discovery.md).
