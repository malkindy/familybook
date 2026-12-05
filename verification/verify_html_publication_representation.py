#!/usr/bin/env python3

"""
HTML Publication Representation verification.
"""

from familybook.publisher.html_publication_representation import (
    HtmlPublicationRepresentation,
)


def main():

    representation = HtmlPublicationRepresentation(
        publication_id=7,
        html="<html><body>Publication</body></html>",
    )

    assert representation.publication_id == 7

    assert (
        representation.html
        == "<html><body>Publication</body></html>"
    )

    print(
        "[PASS] HTML Publication Representation"
    )


if __name__ == "__main__":

    main()