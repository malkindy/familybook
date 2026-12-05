# FB-1550 – Persistence Model

## 1. Purpose

The Persistence Model defines the architectural contract between application subsystems and the Database Subsystem.

It provides a technology-independent representation of application data that is ready to become persistent.

The Persistence Model is independent of application domains and database implementation details.

All application subsystems shall communicate persistent data to the Database Subsystem through the Persistence Model.

