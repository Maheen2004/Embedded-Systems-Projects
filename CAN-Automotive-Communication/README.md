
# CAN-Based Automotive Communication System Using STM32

## Project Overview
This project demonstrates automotive communication between two electronic control units using the Controller Area Network (CAN) protocol.

## Objective
- Understand CAN communication.
- Implement message transmission and reception.
- Understand CAN message identifiers.
- Implement basic error handling.

## System Architecture

Two virtual nodes communicate through a virtual CAN bus.

- Node 1: Vehicle speed monitoring.
- Node 2: Engine temperature monitoring.

## CAN Message Details

| CAN ID | Parameter | Example |
|---|---|---|
| 0x101 | Vehicle Speed | 85 km/h |
| 0x102 | Engine Temperature | 72.5 °C |

## Technologies Used
- Python
- VS Code
- Python-CAN library
- Virtual CAN Bus

## Project Implementation
Currently implemented as a software simulation using Python.

## Future Scope
- Implement using STM32 microcontrollers.
- Integrate physical CAN transceivers.
- Develop real-time automotive monitoring.
