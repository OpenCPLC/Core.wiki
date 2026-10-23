# OpenCPLC Core

A page per module of Core: what it does, how it works inside and how to use it.
Folders follow the framework, so a page sits where its code does, and every page also comes in Polish.
If you come from PLCs, [Start-Stop](start-stop) is a good first page.

## Portable libraries `lib/`

- [Pico Database](pdb): small records in flash, kept through power cuts _([PL](pdb.pl))_
- [Flash EEPROM Emulation](eeprom): settings under keys, without an EEPROM chip _([PL](eeprom.pl))_

## Hardware abstraction `hal/`

- [Flash Memory Driver](flash): the layer PDB and EEPROM stand on _([PL](flash.pl))_
- [General-Purpose Input/Output](gpio): how a pin is configured, driven and read _([PL](gpio.pl))_

## PLC inputs, outputs and comms `plc/`

- [Start-Stop in ST, LAD and C](start-stop): the classic first program, side by side _([PL](start-stop.pl))_
