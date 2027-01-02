# LG

LG commercial displays use SICP on TCP 9761. Commands have the form `<command> <setId hex> <data>` followed by CR. Queries send `FF` as the data.

No serial-number or model query was confirmed from the collected sources.

Recog matches LG smart TV DHCP vendor class strings starting with `LG_` followed by a screen size and series letter.

Source: [Companion LG pro display](https://github.com/bitfocus/companion-module-lgtv-prodisplay).
