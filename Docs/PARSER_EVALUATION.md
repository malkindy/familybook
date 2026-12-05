# GEDCOM Parser Evaluation

**Project:** Family Book
**Candidate:** ged4py
**Evaluation Date:** 2026-08-06
**Status:** Conditionally Accepted

---

# 1. Purpose

This document records the technical evaluation of the `ged4py` GEDCOM parser as a potential dependency for the Family Book project.

The objective was to determine whether the library satisfies the architectural and functional requirements of Family Book, with particular emphasis on Arabic data, Unicode support, and Hijri calendar handling.

---

# 2. Evaluation Criteria

The following capabilities were evaluated:

* GEDCOM 5.5.1 parsing
* Unicode and Arabic support
* Object model quality
* Cross-reference resolution
* Extensibility
* Calendar implementation
* Compatibility with the Family Book database architecture

---

# 3. Findings

## 3.1 GEDCOM Parsing

The library successfully parses standard GEDCOM records and exposes them through a clean object-oriented API.

Result: **Pass**

---

## 3.2 Unicode and Arabic Support

Arabic names were parsed correctly without encoding issues.

Result: **Pass**

---

## 3.3 Object Model

The library provides specialized model classes, including:

* Individual
* Family
* NameRec

rather than exposing only generic records.

Result: **Pass**

---

## 3.4 Cross-Reference Resolution

GEDCOM references are automatically resolved.

For example, requesting the `FAMS` relationship from an individual returns the corresponding `Family` object rather than the raw GEDCOM reference.

Result: **Pass**

---

## 3.5 Architecture

The implementation demonstrates a clean separation of responsibilities:

* parser
* model
* date parsing
* calendar subsystem

Calendar implementations are isolated behind a common `CalendarDate` abstraction.

Result: **Excellent**

---

## 3.6 Calendar Support

The library currently implements:

* Gregorian
* Julian
* Hebrew
* French Republican

Hijri (`@#DHIJRI@`) is not currently implemented.

Attempting to parse a valid GEDCOM Hijri date raises:

```
ValueError:
Unknown calendar: @#DHIJRI@
```

Result: **Incomplete**

---

# 4. Investigation

Source code inspection determined that calendar implementations are localized to the calendar subsystem.

The parser creates calendar objects through a factory mechanism:

```
CalendarType
        ↓
CalendarDate.parse()
        ↓
GregorianDate
JulianDate
HebrewDate
FrenchDate
```

Adding support for another calendar does not require modifications to the parser or GEDCOM model.

---

# 5. External Dependency

The library delegates calendar mathematics to the Python `convertdate` package.

The dependency already includes an Islamic calendar implementation:

```
convertdate.islamic
```

Verification confirmed that the required Julian Day conversion API already exists.

Therefore, the missing functionality is the integration layer inside `ged4py`, not the underlying calendar mathematics.

---

# 6. Assessment

The evaluation concludes that `ged4py` has a well-designed, extensible architecture.

The only significant incompatibility with Family Book is the absence of a Hijri calendar implementation.

Because this limitation is isolated to the calendar subsystem and the underlying `convertdate` dependency already provides Islamic calendar calculations, extending the library appears technically feasible.

---

# 7. Decision

**Decision:** Conditionally Accept

`ged4py` will remain the preferred GEDCOM parser for Family Book, subject to successful implementation of Hijri calendar support.

The next phase of work is to prototype a `HijriDate` implementation and evaluate the possibility of contributing the enhancement back to the upstream project.

---

# 8. Conclusion

At the conclusion of this evaluation:

* GEDCOM parsing is satisfactory.
* Arabic and Unicode support are satisfactory.
* Object model quality is excellent.
* Architecture is highly extensible.
* Hijri calendar support is the only identified functional gap.

No further parser evaluation is planned unless the Hijri prototype proves impractical.
