
#!/usr/bin/env python3

"""
FB-M04-03B2B3A — Publisher Assembly Stroke Capture Verification.
"""

from familybook.application.publisher.publisher_service import PublisherService
from familybook.publisher.publication_assembly import PublicationAssembly


def main():
    service = PublisherService()
    service._project.open_project("demo")

    legacy = service.build_publication_assembly(
        project_name="demo",
        publication_id=1,
    )

    assert isinstance(legacy, PublicationAssembly)

    print("[PASS] Legacy Publisher assembly contract")

    result = service.build_publication_assembly(
        project_name="demo",
        publication_id=1,
        capture_strokes=True,
    )

    assert isinstance(result, tuple)
    assert len(result) == 2

    assembly, capture = result

    assert isinstance(assembly, PublicationAssembly)
    assert len(capture.measurements) == 4

    print("[PASS] Capture-enabled Publisher assembly contract")
    print("[PASS] Four stroke measurements transported")
    print("M04-03B2B Step 3A Publisher assembly: PASS")


if __name__ == "__main__":
    main()
