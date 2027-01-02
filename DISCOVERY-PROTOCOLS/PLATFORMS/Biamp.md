# Biamp

Tesira Text Protocol (TTP) identity queries. The Companion Tesira module uses TCP 23.

| Query | Result |
| --- | --- |
| `DEVICE get serialNumber` | `+OK "value":"01842224"` |
| `DEVICE get deviceInfo` | deviceModel, deviceRevision, serialNumber, firmwareVersion, ipAddress |
| `DEVICE get networkStatus` | hostname and interface status. Example hostname `TesiraServer91` |

The existing CSV already records Tesira UDP broadcast discovery.

Sources: [Biamp Tesira device attributes](https://tesira-help.biamp.com/System_Control/Tesira_Text_Protocol/Attribute_tables/Service_Addresses/Device.html), [Companion Biamp Tesira](https://github.com/bitfocus/companion-module-biamp-tesira).
