from familybook.application.publisher.publisher_service import (
    PublisherService,
)


class FakeProject:

    def __init__(
        self,
    ) -> None:

        self.production_profile_id = None

    def create_publication(
        self,
        production_profile_id: int,
    ):

        self.production_profile_id = (
            production_profile_id
        )

        return "created"


project = FakeProject()

service = PublisherService(
    project=project
)

result = service.create_publication(
    7
)

assert result == "created"

assert (
    project.production_profile_id
    == 7
)

print(
    "[PASS] PublisherService create Publication"
)