# FB-1500 — Application Configuration Specification

**Document Status:** Draft

**Classification:** Technical Specification

**Owner:** Family Book Project

---

# 1. Purpose

## 1.1 Objective

This document defines the application configuration required to operate the Family Book software.

It provides a single authoritative specification for all configuration information used by the application and its subsystems.

Each subsystem shall define only the configuration items it requires.

---

# 2. Scope

This document specifies:

- application configuration items;
- ownership of configuration values;
- configuration responsibilities;
- configuration principles.

This document does not specify:

- configuration file formats;
- configuration storage mechanisms;
- configuration user interfaces;
- deployment procedures.

These implementation details are outside the scope of this specification.

---

# 3. Configuration Principles

The Family Book application shall maintain a single application configuration.

Subsystems shall obtain all required configuration from the application.

Subsystems shall remain independent of:

- JSON configuration files;
- YAML configuration files;
- TOML configuration files;
- XML configuration files;
- environment variables;
- command-line arguments;
- operating-system specific configuration mechanisms.

Configuration storage is an application responsibility.

Configuration consumption is a subsystem responsibility.

---

# 4. Database Subsystem Configuration

## 4.1 Purpose

This section defines the configuration required by the Database Subsystem.

The Database Subsystem shall receive all required configuration from the application.

The Database Subsystem shall never determine configuration values independently.

---

## 4.2 Configuration Items

| Configuration Item | Required | Description |
|--------------------|:-------:|-------------|
| Projects Directory | Yes | Directory containing Family Book project databases. |
| Database Extension | Yes | File extension assigned to Family Book databases. |
| Schema Location | Yes | Location of the approved database schema file. |

---

## 4.3 Projects Directory

Defines the directory in which all Family Book projects are stored.

Example

```
/var/lib/familybook/projects/
```

The application owns this directory.

The Database Subsystem shall not determine or modify its location.

---

## 4.4 Database Extension

Defines the filename extension assigned to Family Book project databases.

Default value

```
.fbk
```

The database filename shall be derived from the project name.

Example

```
Project Name

The Al-Kidy Family

↓

Database Filename

The Al-Kidy Family.fbk
```

---

## 4.5 Schema Location

Defines the location of the approved database schema used during project creation.

The referenced schema shall correspond to the currently approved database design.

---

## 4.6 Configuration Ownership

The application owns all configuration.

The Database Subsystem consumes configuration.

The Database Subsystem shall never modify application configuration.

---

# 5. Import Subsystem Configuration

Reserved for future implementation.

---

# 6. Publication Subsystem Configuration

Reserved for future implementation.

---

# 7. Logging Configuration

Reserved for future implementation.

---

# 8. Security Configuration

Reserved for future implementation.

---

# 9. Revision History

| Version | Date | Description |
|----------|------|-------------|
| 0.1 | TBD | Initial specification. |
