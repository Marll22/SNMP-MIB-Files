# Tuya

| Port | Use |
| --- | --- |
| UDP 6666 | Plaintext broadcasts from protocol 3.1 devices |
| UDP 6667 | Encrypted broadcasts from protocol 3.3 and later devices |
| UDP 7000 | Scanner broadcast that solicits announcements from protocol 3.5 devices |
| TCP 6668 | Local control |

Broadcast device information includes `ip`, `gwId`, `productKey`, `version` and `mac`.

Home Assistant Tuya discovery matches Tuya MAC prefixes, listed in the CSV. Tuya Smart OUIs are also listed.

Source: [tinytuya scanner](https://github.com/jasonacox/tinytuya/blob/2421ff1e1273b8ade957cf7081a1c32f01d7ba09/tinytuya/scanner.py).
