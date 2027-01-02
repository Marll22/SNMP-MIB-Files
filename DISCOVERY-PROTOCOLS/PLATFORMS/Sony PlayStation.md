# Sony PlayStation

PlayStation Device Discovery Protocol is reverse-engineered. Sony does not publish it as an inventory API.

| Console | UDP port | Protocol version |
| --- | --- | --- |
| PlayStation 4 | 987 | `00020020` |
| PlayStation 5 | 9302 | `00030010` |

Search request, LF line endings:

```
SRCH * HTTP/1.1
device-discovery-protocol-version:<version>
```

The response status is 200 when the console is ready and 620 when it is in standby. Headers include `host-id` (MAC address), `host-name`, `host-type`, `system-version`, `host-request-port`, `running-app-titleid` and `running-app-name`.

`WAKEUP` is a separate message with a user credential. Do not send it during inventory.

Remote Play uses TCP 9295 and requires pairing.

DHCP vendor class is `PS4` or `PS5`. Home Assistant matches DHCP hostnames `ps5-*`, `ps4-*` and `ps3`, plus PlayStation MAC prefixes. Sony Interactive Entertainment OUIs are listed in the CSV.

Sources: [chiaki-ng discovery](https://github.com/streetpea/chiaki-ng), [pyremoteplay](https://github.com/ktnrg45/pyremoteplay).
