from familybook.application.publisher.publisher_service import (
    PublisherService,
)


class FakeProject:

    def __init__(
        self,
    ) -> None:

        self.arguments = None

    def set_publication_content(
        self,
        publication_id: int,
        content_type: str,
        content_text: str,
    ):

        self.arguments = (
            publication_id,
            content_type,
            content_text,
        )

        return "saved"


project = FakeProject()

service = PublisherService(
    project=project
)

result = service.set_publication_content(
    12,
    "TITLE",
    "Family Book",
)

assert result == "saved"

assert project.arguments == (
    12,
    "TITLE",
    "Family Book",
)

print(
    "[PASS] PublisherService Publication Content"
)