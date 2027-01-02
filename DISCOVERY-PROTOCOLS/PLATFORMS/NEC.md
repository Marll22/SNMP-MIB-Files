# NEC

## Projectors

NEC projectors expose an HTTP control interface at `/IsapiExtPj.dll`. Commands are binary.

| Request (hex) | Meaning |
| --- | --- |
| `00 85 00 00 01 04` | Model name |
| `00 BF 00 00 02 01 06` | Serial number |
| `03 B0 00 00 02 9A 00` | MAC address |

Source: [Bitfocus Companion NEC projectors](https://github.com/bitfocus/companion-module-nec-projectors).

## Displays

The Companion NEC display module uses TCP 7142 by default. An identity query was not confirmed.

Source: [Bitfocus Companion NEC display](https://github.com/bitfocus/companion-module-nec-display).
