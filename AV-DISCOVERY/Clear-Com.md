# Clear-Com

SNMP identification notes for ServiceNow Discovery. Values below are taken from the cited sources.

## Eclipse and Gemini

- PEN: 42656
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: Clear-Com says Eclipse at ECS 5.2.3 does not directly support SNMP monitoring. The Gemini guide lists SNMPv2 status parameters and says the MIB is available from Trilogy Technical Support.
- SNMP versions: SNMPv2 stated for Gemini
- Notes: Gemini can connect to up to three SNMP managers. Traps are optional.
- Sources: https://clear-com.atlassian.net/wiki/spaces/SF/pages/158690429/Matrix+Does+Eclipse+support+SNMP+messaging+at+ECS+5.2.3 ; https://clearcom.com/DownloadCenter/manuals/Trilogy/Trilogy_Gemini_UserGuide-70090620v3.4a.pdf

## ServiceNow use

Do not expect Eclipse to answer SNMP from the cited ECS statement. For Gemini, obtain the MIB from support before mapping private OIDs.

## Eclipse HX

- PEN: 42656
- Notes: The Solution Finder page updated 16 January 2024 says that, as of August 2013, the Eclipse matrix does not provide native SNMP. Health is available as clear-text status messages on the EHX PC and through the HCI API. A July 2019 page says Eclipse HX does not support native SNMP or syslog.
- Source: https://clear-com.atlassian.net/wiki/spaces/SF/pages/158811779/Matrix+Does+the+Eclipse+HX+matrix+support+SNMP
