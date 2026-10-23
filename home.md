# OpenCPLC Core

A page per module of Core: what it does, how it works inside and how to use it.
Folders follow the framework, so a page sits where its code does, and every page also comes in Polish.
If you come from PLCs, [Start-Stop](plc/start-stop.md) is a good first page.

## Portable libraries `lib/`

- [Pico Database](lib/pdb.md): small records in flash, kept through power cuts _([PL](lib/pdb.pl.md))_
- [Flash EEPROM Emulation](lib/eeprom.md): settings under keys, without an EEPROM chip _([PL](lib/eeprom.pl.md))_

## Hardware abstraction `hal/`

- [Flash Memory Driver](hal/flash.md): the layer PDB and EEPROM stand on _([PL](hal/flash.pl.md))_
- [General-Purpose Input/Output](hal/gpio.md): how a pin is configured, driven and read _([PL](hal/gpio.pl.md))_

## PLC inputs, outputs and comms `plc/`

- [Start-Stop in ST, LAD and C](plc/start-stop.md): the classic first program, side by side _([PL](plc/start-stop.pl.md))_
