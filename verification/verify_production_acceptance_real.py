#!/usr/bin/env python3

"""
Verify real Family Book Production acceptance.

This exercises the complete technical path:

Publication
    -> rendering
    -> final-PDF inspection
    -> Production compliance
    -> Production acceptance
"""

from pathlib import Path

from familybook.application.publisher.publisher_service import (
    PublisherService,
)
from familybook.renderer.prince_renderer_adapter import (
    PrinceRendererAdapter,
)
from familybook.production.icc_resource_resolver import (
    ProductionIccResourceResolver,
)


def main():

    service = PublisherService(
        icc_resource_resolver=(
            ProductionIccResourceResolver(
                resource_directory=Path(
                    "resources/production/icc"
                ),
            )
        ),
    )

    service._project.open_project(
        "demo"
    )

    try:

        result = service.evaluate_production_acceptance(
            project_name="demo",
            publication_id=1,
            renderer=PrinceRendererAdapter(),
        )

        print("=" * 70)
        print("FAMILY BOOK PRODUCTION ACCEPTANCE")
        print("=" * 70)

        print(
            "Rendering:",
            "PASS"
            if result.rendering_result.success
            else "FAIL",
        )

        if result.compliance_result is not None:

            print()
            print("Production Findings")
            print("-" * 70)

            for finding in (
                result.compliance_result.findings
            ):

                print(
                    f"{finding.requirement_code:<35} "
                    f"{finding.status}"
                )

                if finding.status != "PASS":
                    print(
                        "    ",
                        finding.message,
                    )

        print()
        print("=" * 70)

        print(
            "PRODUCTION RESULT:",
            (
                "ACCEPTABLE FOR PRINT"
                if result.passed
                else "FAIL"
            ),
        )

        print("=" * 70)

    finally:

        service._project.close_project()


if __name__ == "__main__":

    main()