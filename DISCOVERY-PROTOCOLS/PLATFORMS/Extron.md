# Extron

Extron SIS commands that return identity. Official Extron downloads previously closed the TLS connection, so the command details come from a third-party copy of the Ultra Series manual and from the Bitfocus Companion Extron modules.

| Query | Meaning | Example |
| --- | --- | --- |
| `I` | Information request | `V32X16*A32X16` for an MAV Plus 3216 HDA |
| `N` | Part number | `60-nnn-nn` |
| `Q` | Controller firmware version | `1.23` |
| `0Q` | Verbose firmware versions | Ethernet protocol, controller and updated firmware, separated by hyphens |

When a TCP control connection opens, Extron devices can send a banner containing `Extron Electronics`. The Companion matrix module then sends verbose mode and `I`.

TLS certificate subjects recorded by Recog include Extron MediaLink controllers and ShareLink Pro. The existing CSV already has the Extron OUI 00:05:A6.

Sources: [Ultra Series manual copy](https://www.manualsdir.com/manuals/85799/extron-electronic-ultra-series.html?page=130), [Companion Extron matrix](https://github.com/bitfocus/companion-module-extron-matrix).
