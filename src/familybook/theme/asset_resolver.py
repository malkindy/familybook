from pathlib import Path


class ThemeAssetResolutionError(Exception):
    """
    Raised when a configured Theme asset cannot be resolved.
    """


class ThemeAssetResolver:
    """
    Resolve controlled physical resources used by Theme assets.
    """

    SUPPORTED_IMAGE_EXTENSIONS = {
        ".jpg",
        ".jpeg",
        ".png",
    }

    def __init__(
        self,
        image_directory: Path,
    ):
        self.image_directory = image_directory.resolve()

    def resolve_image(
        self,
        resource: str,
    ) -> Path:

        if not isinstance(resource, str) or not resource.strip():
            raise ThemeAssetResolutionError(
                "Image resource must be a non-empty string."
            )

        resource_path = Path(resource)

        if resource_path.is_absolute():
            raise ThemeAssetResolutionError(
                f"Absolute image resource paths are not permitted: {resource}"
            )

        candidate = (
            self.image_directory /
            resource_path
        ).resolve()

        try:
            candidate.relative_to(
                self.image_directory
            )
        except ValueError as exc:
            raise ThemeAssetResolutionError(
                f"Image resource escapes Theme asset scope: {resource}"
            ) from exc

        if not candidate.exists():
            raise ThemeAssetResolutionError(
                f"Image resource does not exist: {resource}"
            )

        if not candidate.is_file():
            raise ThemeAssetResolutionError(
                f"Image resource is not a regular file: {resource}"
            )

        if candidate.suffix.lower() not in self.SUPPORTED_IMAGE_EXTENSIONS:
            raise ThemeAssetResolutionError(
                f"Unsupported image resource type: {resource}"
            )

        return candidate