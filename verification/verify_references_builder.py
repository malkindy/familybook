#!/usr/bin/env python3

from familybook.publisher.references_builder import (
    ReferencesBuilder,
)


def main():

    print("=" * 70)
    print("FB-12000 — References Builder Verification")
    print("=" * 70)

    content = (
        "المرجع الأول: كتاب تجريبي.\n\n"
        "المرجع الثاني: وثيقة تاريخية.\n\n"
        "المرجع الثالث: مصدر تجريبي."
    )

    entries = ReferencesBuilder().build(
        content
    )

    assert len(entries) == 3

    assert entries[0].text == (
        "المرجع الأول: كتاب تجريبي."
    )

    assert entries[1].text == (
        "المرجع الثاني: وثيقة تاريخية."
    )

    assert entries[2].text == (
        "المرجع الثالث: مصدر تجريبي."
    )

    print(
        "[PASS] Blank-line-separated References "
        "content becomes semantic entries"
    )

    assert tuple(
        entry.text
        for entry in entries
    ) == (
        "المرجع الأول: كتاب تجريبي.",
        "المرجع الثاني: وثيقة تاريخية.",
        "المرجع الثالث: مصدر تجريبي.",
    )

    print(
        "[PASS] Publication-authored References "
        "order is preserved"
    )

    crlf_content = (
        "المرجع الأول: كتاب تجريبي.\r\n\r\n"
        "المرجع الثاني: وثيقة تاريخية.\r\n\r\n"
        "المرجع الثالث: مصدر تجريبي."
    )

    crlf_entries = ReferencesBuilder().build(
        crlf_content
    )

    assert len(crlf_entries) == 3

    assert tuple(
        entry.text
        for entry in crlf_entries
    ) == (
        "المرجع الأول: كتاب تجريبي.",
        "المرجع الثاني: وثيقة تاريخية.",
        "المرجع الثالث: مصدر تجريبي.",
    )

    print(
        "[PASS] CRLF blank-line-separated References "
        "content becomes semantic entries"
    )

    print("=" * 70)
    print(
        "[PASS] FB-12000 References builder verified"
    )
    print("=" * 70)


if __name__ == "__main__":
    main()