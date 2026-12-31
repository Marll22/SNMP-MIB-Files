# Elo Touch Solutions

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## IDS signage and Windows computers

- PEN: not confirmed. IANA PEN 12736 is registered to Elo & Mahout & Co and was not treated as Elo Touch Solutions.
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: the IDS remote-management note documents serial number, power-on hours, backlight hours, and temperature over MDC or DDC/CI, not SNMP.
- SNMP versions: Elo support says Windows I-Series and EloPOS support SNMP after the Windows SNMP optional feature is installed.
- Notes: No Elo private MIB was found. IDS displays use MDC over USB or serial and DDC/CI over the video cable.
- Source: https://elosupport.elotouch.com/hc/en-us/articles/31651184632983-How-do-I-add-SNMP-to-Elo-Windows-I-Series-and-EloPOS-with-Windows-10-LTSC
- Source: https://elosupport.elotouch.com/hc/en-us/article_attachments/31648947332887

## ServiceNow use

Windows Elo computers can be discovered with the standard Windows SNMP credential after SNMP is installed. IDS signage panels need the MDC or DDC/CI path unless a later walk shows an SNMP agent.
