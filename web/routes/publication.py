from flask import (
    Blueprint,
    flash,
    redirect,
    render_template,
    request,
    send_file,
    session,
)
import tempfile
import pikepdf
from familybook.production.internal_evaluation_service import ProductionInternalEvaluationService
from familybook.production.manager import ProductionManager
from familybook.production.print_readiness import assess_print_readiness
from familybook.production.profile_identity import profile_requirements_reference
from familybook.production.requirement_coverage import verify_requirement_coverage
from familybook.production.registered_artifact_integrity import (
    RegisteredArtifactIntegrityError,
    verify_registered_artifact,
)
from uuid import uuid4


from familybook.application.publisher.publisher_service import (
    PublisherService,
)

from familybook.application.project.project_service import (
    ProjectService,
)

from familybook.db.contracts import (
    GetArtifactEvaluationHistoryRequest,
    ListPreflightFindingsRequest,
    GetProductionArtifactRequest,
)
from familybook.db.project import PROJECT_DIRECTORY
from familybook.production.manual_preflight_submission import (
    claim_preflight_submission,
)
from familybook.production.acrobat_preflight_evidence_storage import (
    read_profile_comparison_attestation,
)
from familybook.production.acrobat_preflight_import_service import (
    AcrobatPreflightImportService,
    AcrobatPreflightImportError,
)

from familybook.production.loader import (
    ProductionProfileLoader,
)

from pathlib import Path

from familybook.renderer.prince_renderer_adapter import (
    PrinceRendererAdapter,
)

from pathlib import Path

from familybook.production.icc_resource_resolver import (
    ProductionIccResourceResolver,
)

publication = Blueprint(
    "publication",
    __name__,
    url_prefix="/publication",
)

PROJECT_ROOT = (
    Path(__file__).resolve().parent.parent.parent
)

PRODUCTION_RESOURCE_DIRECTORY = (
    PROJECT_ROOT
    / "resources"
    / "production"
)

PUBLICATION_CONTENT_TYPES = (
    "TITLE",
    "SUBTITLE",
    "INTRODUCTION",
    "ACKNOWLEDGEMENTS",
    "DEDICATION",
    "EXPLANATORY_TEXT",
    "BACK_COVER_TEXT",
    "REFERENCES",
)

@publication.get("/")
def index():
    """
    Publication Workspace.
    """

    current_project = session.get(
        "current_project"
    )

    publications = ()
    publication_contents = {}
    missing_publication_content_types = {}
    installed_profiles = ()
    installed_profile_names = ()
    installed_profile_lookup = {}
    registered_artifacts = ()
    artifact_evaluation_histories = {}
    artifact_preflight_histories = {}
    preflight_findings = {}
    preflight_profile_comparisons = {}
    selected_publication = None
    readiness_profile = None
    readiness_profile_reference = None
    verified_artifact_id = None

    production_resources = ()

    if PRODUCTION_RESOURCE_DIRECTORY.exists():

        production_resources = tuple(
            sorted(
                PRODUCTION_RESOURCE_DIRECTORY.glob(
                    "*.yaml"
                )
            )
        )

    production_resource_names = {}

    loader = ProductionProfileLoader()

    for resource in production_resources:

        definition = loader.load_definition(
            resource
        )

        production_resource_names[
            resource.stem
        ] = definition.name

    if current_project:

        service = PublisherService()

        service._project.open_project(
            current_project
        )

        try:

            result = service.list_publications()

            publications = result.publications

            requested_publication_id = request.args.get(
                "publication_id", type=int
            )
            selected_publication = next(
                (item for item in publications
                 if item.publication_id == requested_publication_id),
                None,
            )

            if selected_publication is not None:
                configuration = service._project.get_publication_configuration(
                    selected_publication.publication_id
                )
                if configuration.success and configuration.production_profile_id:
                    manager = ProductionManager(service._project._operations)
                    profile = manager.get_profile_by_id(configuration.production_profile_id)
                    if profile.success:
                        readiness_profile = manager.to_definition(profile)
                        try:
                            readiness_profile_reference = profile_requirements_reference(
                                profile.production_profile_id, readiness_profile
                            )
                        except (ValueError, TypeError):
                            pass

            for item in publications:

                content_result = (
                    service._project
                    .get_publication_content(
                        item.publication_id
                    )
                )

                publication_contents[
                    item.publication_id
                ] = content_result.contents

                existing_content_types = {
                    content.content_type
                    for content in content_result.contents
                }

                missing_publication_content_types[
                    item.publication_id
                ] = tuple(
                    content_type
                    for content_type
                    in PUBLICATION_CONTENT_TYPES
                    if content_type
                    not in existing_content_types
                )

            profile_result = (
                service.list_production_profiles()
            )

            installed_profiles = (
                profile_result.profiles
            )
            installed_profile_names = tuple(
                profile.name
                for profile in installed_profiles
            )
            installed_profile_lookup = {
                profile.production_profile_id: profile.name
                for profile in installed_profiles
            }

            artifact_result = service.list_production_artifacts()
            if not artifact_result.success:
                raise RuntimeError(
                    artifact_result.message
                    or "Unable to list Production Artifacts"
                )
            registered_artifacts = artifact_result.artifacts

            for artifact in registered_artifacts:
                history = service._project._operations.execute(
                    GetArtifactEvaluationHistoryRequest(
                        artifact.production_artifact_id
                    )
                )
                if not history.success:
                    raise RuntimeError(
                        history.message
                        or "Unable to retrieve Production evaluation history"
                    )
                artifact_evaluation_histories[
                    artifact.production_artifact_id
                ] = history.evaluations
                preflight = service.list_artifact_preflight_runs(
                    artifact.production_artifact_id
                )
                if not preflight.success:
                    raise RuntimeError(
                        preflight.message
                        or "Unable to retrieve external preflight history"
                    )
                artifact_preflight_histories[
                    artifact.production_artifact_id
                ] = preflight.runs
                for run in preflight.runs:
                    if run.report_reference:
                        comparison = read_profile_comparison_attestation(
                            PROJECT_DIRECTORY / "output" / current_project,
                            run.report_reference,
                            run.report_checksum,
                        )
                        if comparison is not None:
                            preflight_profile_comparisons[
                                run.production_preflight_run_id
                            ] = comparison
                    findings_result = service._project._operations.execute(
                        ListPreflightFindingsRequest(run.production_preflight_run_id)
                    )
                    if not findings_result.success:
                        raise RuntimeError(findings_result.message or "Unable to retrieve preflight findings")
                    preflight_findings[run.production_preflight_run_id] = findings_result.findings
            if selected_publication is not None:
                candidate = max(
                    (artifact for artifact in registered_artifacts
                     if artifact.publication_id == selected_publication.publication_id),
                    key=lambda artifact: artifact.production_artifact_id,
                    default=None,
                )
                if candidate is not None:
                    try:
                        verify_registered_artifact(
                            operations=service._project._operations,
                            project_directory=PROJECT_DIRECTORY / "output" / current_project,
                            production_artifact_id=candidate.production_artifact_id,
                        )
                    except (RegisteredArtifactIntegrityError, OSError):
                        pass
                    else:
                        verified_artifact_id = candidate.production_artifact_id
        finally:

            service._project.close_project()

    latest_artifact = None
    latest_evaluation = None
    print_readiness = None
    if selected_publication is not None:
        latest_artifact = max(
            (artifact for artifact in registered_artifacts
             if artifact.publication_id == selected_publication.publication_id),
            key=lambda artifact: artifact.production_artifact_id,
            default=None,
        )
        if latest_artifact is not None:
            latest_evaluation = max(
                artifact_evaluation_histories.get(latest_artifact.production_artifact_id, ()),
                key=lambda evaluation: (evaluation.evaluated_at, evaluation.production_evaluation_id),
                default=None,
            )

            latest_external_run = max(
                artifact_preflight_histories.get(latest_artifact.production_artifact_id, ()),
                key=lambda run: run.production_preflight_run_id,
                default=None,
            )
            artifact_verified = verified_artifact_id == latest_artifact.production_artifact_id
            profile_verified = (
                readiness_profile_reference is not None
                and latest_evaluation is not None
                and latest_evaluation.requirements_reference == readiness_profile_reference
            )
            # PD-06/07 must establish verification flags independently.
            # Retained PASS records and operator attestation are not proof.
            print_readiness = assess_print_readiness(
                artifact_id=latest_artifact.production_artifact_id,
                profile=readiness_profile,
                evaluation=latest_evaluation,
                external_run=latest_external_run,
                artifact_verified=artifact_verified,
                evaluation_profile_verified=profile_verified,
                coverage_verified=verify_requirement_coverage(
                    artifact=latest_artifact, profile=readiness_profile,
                    evaluation=latest_evaluation, artifact_verified=artifact_verified,
                    profile_verified=profile_verified,
                ),
            )

    return render_template(
        "publication/index.html",
        print_readiness=print_readiness,
        latest_artifact=latest_artifact,
        latest_evaluation=latest_evaluation,
        current_project=current_project,
        publications=publications,
        selected_publication=selected_publication,
        production_resources=production_resources,
        installed_profiles=installed_profiles,
        registered_artifacts=registered_artifacts,
        artifact_evaluation_histories=artifact_evaluation_histories,
        artifact_preflight_histories=artifact_preflight_histories,
        preflight_findings=preflight_findings,
        preflight_profile_comparisons=preflight_profile_comparisons,
        acrobat_submission_token=lambda: str(uuid4()),
        installed_profile_names=installed_profile_names,
        production_resource_names=production_resource_names,
        installed_profile_lookup=installed_profile_lookup,
        publication_contents=publication_contents,
        missing_publication_content_types=(
        missing_publication_content_types
        ),
    )

@publication.post("/production/install")
def install_production_profile():
    """
    Install a controlled Production Profile
    into the current Project.
    """

    current_project = session.get(
        "current_project"
    )

    if not current_project:

        flash(
            "Open a project before installing "
            "a Production Profile."
        )

        return redirect(
            "/publication/"
        )

    resource_name = request.form.get(
        "resource_name"
    )

    if not resource_name:

        flash(
            "No Production Profile was selected."
        )

        return redirect(
            "/publication/"
        )

    profile_file = (
        PRODUCTION_RESOURCE_DIRECTORY
        / f"{resource_name}.yaml"
    )

    if not profile_file.exists():

        flash(
            "Production Profile resource "
            "was not found."
        )

        return redirect(
            "/publication/"
        )

    service = ProjectService()

    service.load_production_profile(
        current_project,
        profile_file,
    )

    flash(
        "Production Profile installed."
    )

    return redirect(
        "/publication/?tab=production"
    )

@publication.post("/create")
def create_publication():
    """
    Create a Publication using an installed
    Production Profile.
    """

    current_project = session.get(
        "current_project"
    )

    if not current_project:

        flash(
            "Open a project before creating "
            "a Publication.",
            "error",
        )

        return redirect(
            "/publication/"
        )

    production_profile_id = request.form.get(
        "production_profile_id"
    )

    if not production_profile_id:

        flash(
            "Select a Production Profile.",
            "error",
        )

        return redirect(
            "/publication/"
        )

    service = PublisherService()

    service._project.open_project(
        current_project
    )

    try:

        result = service.create_publication(
            int(production_profile_id)
        )

    finally:

        service._project.close_project()

    flash(
        f"Publication {result.publication_id} created.",
        "success",
    )

    return redirect(
        f"/publication/?publication_id={result.publication_id}&tab=content"
    )

@publication.post("/content/save-all")
def save_publication_contents():
    """Save all authored content for the selected publication atomically."""
    current_project = session.get("current_project")
    if not current_project:
        flash("Open a project before editing Publication content.", "error")
        return redirect("/publication/")

    try:
        publication_id = int(request.form.get("publication_id", ""))
        if publication_id <= 0:
            raise ValueError("Invalid publication ID")
    except ValueError:
        flash("Invalid publication selection.", "error")
        return redirect("/publication/?tab=publications")

    contents = {
        content_type: request.form.get(f"content_{content_type}")
        for content_type in PUBLICATION_CONTENT_TYPES
    }
    destination = f"/publication/?publication_id={publication_id}&tab=content"
    if any(value is None for value in contents.values()):
        flash("Publication content form is incomplete.", "error")
        return redirect(destination)

    service = PublisherService()
    try:
        service._project.open_project(current_project)
        try:
            # Never save to a publication that is absent from this project.
            publications = service.list_publications().publications
            if not any(item.publication_id == publication_id for item in publications):
                raise ValueError("Publication not found in the current project")
            result = service.set_publication_contents(publication_id, contents)
            if not result.success:
                raise RuntimeError(result.message or "Unable to save content")
        finally:
            service._project.close_project()
    except (ValueError, RuntimeError) as exc:
        flash(f"Publication content not saved: {exc}", "error")
        return redirect(destination)

    flash("All Publication content saved.", "success")
    return redirect(destination)


@publication.post("/content/set")
def set_publication_content():
    """
    Create or replace one authored
    Publication content item.
    """

    current_project = session.get(
        "current_project"
    )

    if not current_project:

        flash(
            "Open a project before editing "
            "Publication content.",
            "error",
        )

        return redirect(
            "/publication/"
        )

    publication_id = request.form.get(
        "publication_id"
    )

    content_type = request.form.get(
        "content_type"
    )

    content_text = request.form.get(
        "content_text"
    )

    if (
        not publication_id
        or not content_type
        or content_text is None
    ):

        flash(
            "Publication content is incomplete.",
            "error",
        )

        return redirect(
            "/publication/"
        )

    service = PublisherService()

    service._project.open_project(
        current_project
    )

    try:

        service.set_publication_content(
            int(publication_id),
            content_type,
            content_text,
        )

    finally:

        service._project.close_project()

    flash(
        "Publication content saved.",
        "success",
    )

    return redirect(
        f"/publication/?publication_id={publication_id}&tab=content"
    )

@publication.post("/render")
def render_publication():
    """
    Render one Publication to its canonical
    project-scoped PDF output.
    """

    current_project = session.get(
        "current_project"
    )

    if not current_project:

        flash(
            "Open a project before rendering "
            "a Publication.",
            "error",
        )

        return redirect(
            "/publication/"
        )

    publication_id = request.form.get(
        "publication_id"
    )

    if not publication_id:

        flash(
            "No Publication was selected.",
            "error",
        )

        return redirect(
            "/publication/"
        )

    service = PublisherService(
        icc_resource_resolver=ProductionIccResourceResolver(
            resource_directory=Path(
                "resources/production/icc"
            ),
        ),
    )

    service._project.open_project(
        current_project
    )

    try:

        result = service.render_publication(
            project_name=current_project,
            publication_id=int(
                publication_id
            ),
            renderer=PrinceRendererAdapter(),
        )

    finally:

        service._project.close_project()

    if not result.success:

        flash(
            "Publication rendering failed.",
            "error",
        )

        return redirect(
            "/publication/"
        )

    flash(
        f"Publication {publication_id} rendered.",
        "success",
    )

    return redirect(
        f"/publication/?publication_id={publication_id}&tab=pdf"
    )

@publication.post("/production/evaluate-artifact")
def evaluate_production_artifact():
    """Evaluate retained PDF against its publication's current printer profile."""
    current_project = session.get("current_project")
    destination = "/publication/?tab=production"
    if not current_project:
        flash("Open a project before evaluating an artifact.", "error")
        return redirect(destination)
    try:
        artifact_id = int(request.form.get("production_artifact_id", ""))
        if artifact_id <= 0:
            raise ValueError("Select a valid registered artifact")
        service = PublisherService()
        service._project.open_project(current_project)
        try:
            project = service._project
            lookup = project._operations.execute(GetProductionArtifactRequest(artifact_id))
            if not lookup.success or lookup.artifact is None:
                raise ValueError("Registered artifact not found")
            artifact = lookup.artifact
            destination = f"/publication/?publication_id={artifact.publication_id}&tab=production"
            configuration = project.get_publication_configuration(artifact.publication_id)
            if not configuration.success or not configuration.production_profile_id:
                raise ValueError("No production profile configured for this publication")
            manager = ProductionManager(project._operations)
            profile = manager.get_profile_by_id(configuration.production_profile_id)
            if not profile.success:
                raise ValueError("Configured production profile not found")
            definition = manager.to_definition(profile)
            result = ProductionInternalEvaluationService(
                project._operations, PROJECT_DIRECTORY / "output" / current_project
            ).evaluate_artifact(
                production_artifact_id=artifact_id,
                production_profile=definition,
                requirements_reference=profile_requirements_reference(
                    profile.production_profile_id, definition
                ),
            )
            if not result.success:
                raise RuntimeError(result.message or "Evaluation could not be recorded")
        finally:
            project.close_project()
    except (ValueError, OSError, RuntimeError, pikepdf.PdfError) as exc:
        flash(f"Technical evaluation failed: {exc}", "error")
    else:
        flash(f"Technical evaluation #{result.production_evaluation_id} recorded. Review the findings.", "success")
    return redirect(destination)


@publication.post("/production/import-acrobat-report")
def import_acrobat_report():
    """Manually attach Acrobat evidence to a registered artifact."""
    current_project = session.get("current_project")
    if not current_project:
        flash("Open a project before importing evidence.", "error")
        return redirect("/publication/?tab=production")

    try:
        artifact_id = int(request.form.get("production_artifact_id", ""))
        if artifact_id <= 0:
            raise ValueError("Select a valid registered artifact")
        if request.form.get("operator_confirmed") != "yes":
            raise ValueError("Confirm that the Acrobat report belongs to the selected PDF")
        uploaded = request.files.get("report_pdf")
        if not uploaded or not uploaded.filename or not uploaded.filename.lower().endswith(".pdf"):
            raise ValueError("Select an Acrobat PDF report")

        known_wrong_document = request.form.get("known_wrong_document") == "yes"
        filename_difference_confirmed = (
            request.form.get("filename_difference_confirmed") == "yes"
        )
        filename_difference_explanation = request.form.get(
            "filename_difference_explanation", ""
        )
        submission_token = request.form.get("submission_token", "")
        service = PublisherService()
        service._project.open_project(current_project)
        try:
            artifact = service._project._operations.execute(GetProductionArtifactRequest(artifact_id))
            if not artifact.success:
                raise ValueError("The selected registered artifact does not exist")
            project_directory = PROJECT_DIRECTORY / "output" / current_project
            # A submission token is single-use even after failure or interruption.
            # A fresh page provides a fresh token for intentional re-import.
            with claim_preflight_submission(project_directory, submission_token, artifact_id):
                # Upload staging is temporary; the import service retains an immutable copy.
                with tempfile.TemporaryDirectory(prefix="fb-acrobat-upload-") as staging:
                    source = Path(staging) / "report.pdf"
                    uploaded.save(source)
                    result = AcrobatPreflightImportService(
                        project_directory, service._project._operations
                    ).import_report(
                        artifact_id,
                        source,
                        operator_confirmed=True,
                        known_wrong_document=known_wrong_document,
                        filename_difference_confirmed=filename_difference_confirmed,
                        filename_difference_explanation=filename_difference_explanation,
                    )
        finally:
            service._project.close_project()
    except (ValueError, OSError, RuntimeError, AcrobatPreflightImportError) as exc:
        flash(f"Acrobat report import failed: {exc}", "error")
    else:
        flash(
            f"Acrobat report imported as run #{result.preflight_run_id} "
            f"({result.outcome}; {result.finding_count} findings). "
            "Artifact association is operator-confirmed, not cryptographically proven.",
            "success",
        )
    return redirect("/publication/?tab=production")


@publication.post("/register-artifact")
def register_production_artifact():
    """Explicitly retain and register an already generated PDF."""
    current_project = session.get("current_project")
    if not current_project:
        flash("Open a project before registering an artifact.", "error")
        return redirect("/publication/?tab=pdf")

    try:
        publication_id = int(request.form.get("publication_id", ""))
        if publication_id <= 0:
            raise ValueError("Invalid Publication ID")
        artifact_purpose = request.form.get("artifact_purpose", "")
        if artifact_purpose not in ("PREVIEW", "DEVELOPMENT", "FINAL"):
            raise ValueError("Invalid artifact purpose")
    except ValueError as exc:
        flash(str(exc), "error")
        return redirect("/publication/?tab=pdf")

    service = PublisherService()
    service._project.open_project(current_project)
    try:
        result = service.register_production_pdf(
            project_name=current_project,
            publication_id=publication_id,
            artifact_purpose=artifact_purpose,
        )
        if not result.success:
            raise RuntimeError(
                result.message or "Production Artifact registration failed"
            )
    except (ValueError, FileNotFoundError, RuntimeError, OSError) as exc:
        flash(f"Artifact registration failed: {exc}", "error")
        return redirect("/publication/?tab=pdf")
    finally:
        service._project.close_project()

    flash(f"Production Artifact registered for Publication {publication_id}.", "success")
    return redirect("/publication/?tab=production")


@publication.get("/pdf/<int:publication_id>")
def view_publication_pdf(
    publication_id: int,
):
    """
    Serve one generated Publication PDF.
    """

    current_project = session.get(
        "current_project"
    )

    if not current_project:

        flash(
            "Open a project before viewing "


            "a Publication.",
            "error",
        )

        return redirect(
            "/publication/"
        )

    service = PublisherService()

    pdf_path = service.publication_output_path(
        project_name=current_project,
        publication_id=publication_id,
    )

    if not pdf_path.exists():

        flash(
            "Generate the Publication PDF first.",
            "error",
        )

        return redirect(
            "/publication/"
        )

    return send_file(
        pdf_path,
        mimetype="application/pdf",
        as_attachment=False,
    )