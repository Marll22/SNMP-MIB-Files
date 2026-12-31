# YOTC, Opway, ASL, and remaining optical and broadcast registrants

SNMP identification notes for ServiceNow Discovery. Numeric product OIDs are recorded only when a checked source published them.

## YOTC GPON and EPON OLTs

- PEN: 27608. IANA lists Wuhan Yangtze Optical Technology Co., Ltd.
- Notes: YOTC product pages for C8520-X8, C8520-X5, and C8520-X2 list SNMP v1 and v2c with CLI, Telnet, and console management. The G1000 page says the OLT supports SNMP and CLI. The C6000/G6000 page also lists SNMP. No public YOTC MIB, sysObjectID, or serial OID was found. Do not classify these OLTs from PEN 27608 alone.
- Source: https://www.yotc.com.cn/ProductDetail/7358389.html
- Source: https://en.yotc.com.cn/G1000-PG7384469
- Source: https://yotc.com.cn/ProductDetail/7358062.html

## Opway Optical Technology

- PEN: 25662. IANA lists Opway Optical Technology (Wuxi) Co. Ltd.
- Notes: The Opway Communication download center lists a product catalogue and does not list a MIB. No public Opway MIB or numeric OID was found. Opway Communication and the IANA Wuxi registrant may be related companies. Confirm the live enterprise on a walk before using either name.
- Source: https://www.opwaytech.com/downloads/
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## ASL NETWORK-SWITCH-LP01

- Notes: The LP01 configuration guide covers web login, IP settings, RSTP, QoS, IGMP snooping, and Dante latency. The checked guide does not mention SNMP and does not print a MIB or numeric OID. Default login in that guide is username `admin`.
- Source: https://www.manualslib.com/manual/3343894/Asl-Intercom-Lp01.html

## Inspired Broadcast, Phantasia Broadcast, and Evolution Broadcast

- PEN: 21768 Inspired Broadcast Networks Ltd. 15185 Phantasia Broadcast Ltd. 27677 Evolution Broadcast Pty. Ltd.
- Notes: No public MIB or numeric product OID was found for these registrants. Do not classify from the enterprise number alone.
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## IPOptical, All Optical Networks, and Meret Optical

- PEN: 6867 IPOptical, Inc. 14280 All Optical Networks, Inc. 11372 Meret Optical Communications.
- Notes: No public MIB or numeric product OID was found for these registrants. A reseller profile says Meret Optical no longer maintains an active website.
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers
- Source: https://www.procureinc.com/manufacturer/Osicom_Technologies_-_Meret_Optical_Communications/

## ServiceNow use

Classify a YOTC OLT only after a walk shows SNMP under PEN 27608 and a model string from the chassis. For Opway, ASL LP01, Inspired Broadcast, Phantasia, Evolution Broadcast, IPOptical, All Optical Networks, and Meret, do not create a sysObjectID classifier until a walk returns a product object.
