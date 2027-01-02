# Panasonic

Panasonic professional displays use a LAN command port whose initial setting is TCP 1024. On connection the display sends an `NTCONTROL` greeting.

| Query | Meaning |
| --- | --- |
| `QID` | Inquiry about model |
| `QMN` | Inquiry about model name |
| `QRV` | Software version of the main MCU |

`QRV:HBT` reports the HDBaseT receiver firmware version.

Sources: [LAN protocol](https://docs.connect.panasonic.com/prodisplays/support/download/pdf/LAN_Protocol_exp.pdf), [SQ1 serial command list](https://docs.connect.panasonic.com/prodisplays/support/download/pdf/SQ1_SerialCommandList.pdf).
