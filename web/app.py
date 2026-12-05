"""
Family Book Web Application.

Application Entry Point.
"""

import os
import secrets

from flask import Flask
from flask import session, request, abort
from urllib.parse import urlsplit

# ------------------------------------------------------------------
# Blueprints
# ------------------------------------------------------------------

from routes.home import home
from routes.projects import projects
from routes.importer import importer
from routes.themes import themes
from routes.trees import trees
from routes import publication
from datetime import datetime
from zoneinfo import ZoneInfo

from config import (
    PROJECTS_DIRECTORY,
    GENEALOGY_DIRECTORY,
    PUBLICATIONS_DIRECTORY,
)

for directory in (
    PROJECTS_DIRECTORY,
    GENEALOGY_DIRECTORY,
    PUBLICATIONS_DIRECTORY,
):
    directory.mkdir(parents=True, exist_ok=True)

app = Flask(__name__)

app.config.update(
    MAX_CONTENT_LENGTH=int(
        os.environ.get(
            "FAMILYBOOK_MAX_UPLOAD_BYTES",
            str(100 * 1024 * 1024),
        )
    ),
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE="Strict",
)

if app.config["MAX_CONTENT_LENGTH"] <= 0:
    raise ValueError("Upload size limit must be positive")

app.secret_key = os.environ.get("FAMILYBOOK_SECRET_KEY") or secrets.token_hex(32)
app.config["TRUSTED_HOSTS"] = [
    host.strip()
    for host in os.environ.get(
        "FAMILYBOOK_TRUSTED_HOSTS",
        "127.0.0.1,localhost",
    ).split(",")
    if host.strip()
]

if not app.config["TRUSTED_HOSTS"]:
    raise ValueError("At least one trusted host is required")


@app.before_request
def protect_local_requests():

    if request.method in ("GET", "HEAD", "OPTIONS"):
        return

    if request.headers.get("Sec-Fetch-Site") == "cross-site":
        abort(403)

    source = (
        request.headers.get("Origin")
        or request.headers.get("Referer")
    )

    if not source:
        abort(403)

    try:
        supplied = urlsplit(source)
        expected = urlsplit(request.host_url)

        if (
            supplied.scheme != expected.scheme
            or supplied.hostname != expected.hostname
            or supplied.port != expected.port
        ):
            abort(403)

    except ValueError:
        abort(403)


@app.template_filter(
    "oman_datetime"
)
def oman_datetime(
    value: str,
) -> str:
    """
    Format an ISO timestamp for display
    in Oman local time.
    """

    timestamp = datetime.fromisoformat(
        value
    )

    oman_time = timestamp.astimezone(
        ZoneInfo(
            "Asia/Muscat"
        )
    )

    return oman_time.strftime(
        "%-d %b %Y, %-I:%M %p"
    )

# ------------------------------------------------------------------
# Register Blueprints
# ------------------------------------------------------------------

app.register_blueprint(home)
app.register_blueprint(projects)
app.register_blueprint(importer)
app.register_blueprint(themes)
app.register_blueprint(trees)
app.register_blueprint(
    publication.publication
)

@app.context_processor
def inject_current_project():

    return {
        "current_project": session.get(
            "current_project"
        )
    }

if __name__ == "__main__":
    app.run(
        host=os.environ.get(
            "FAMILYBOOK_HOST",
            "127.0.0.1",
        ),
        port=int(
            os.environ.get("FAMILYBOOK_PORT", "5000")
        ),
        debug=False,
    )