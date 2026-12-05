# Family Book

Family Book is an open-source genealogy publication system
for transforming GEDCOM family history data into structured,
print-oriented family books.

## Features

- GEDCOM data import and project management.
- Arabic names and right-to-left publication layout.
- Hijri calendar support.
- Automatic family tree layout and relationship routing.
- Configurable publication themes.
- Individual indexes and references.
- PDF generation through Prince.
- Configurable printing production profiles.
- Technical PDF inspection and production readiness assessment.
- Optional external preflight report import.

## System Requirements

- Linux.
- Python 3.12 or later.
- Git.
- Python virtual environment support.
- Prince PDF rendering engine for PDF generation.
- Appropriate ICC profiles for print production.

## Installation

Clone the Family Book source repository:

```bash
git clone https://github.com/malkindy/familybook.git
cd familybook
```

Create an independent Python environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e .
python -m pip check
```

The installation automatically obtains the required
Family Book edition of the GEDCOM parser from its
public GitHub repository.

Family Book currently operates from its source directory.

## PDF Rendering Engine

Install Prince separately from:

https://www.princexml.com/

Verify the installation:

```bash
prince --version
```

Family Book has been tested with Prince 16.2.

Prince is proprietary software. Users must obtain an
appropriate license for their intended use.

## ICC Colour Profile

The demonstration production profile requires
PSO Coated v3, available from:

https://www.eci.org/

Obtain PSOcoated_v3.icc and place it in:

    resources/production/icc/PSOcoated_v3.icc

Create the directory if necessary.

Verify the profile:

```bash
sha256sum resources/production/icc/PSOcoated_v3.icc
```

Expected SHA-256 checksum:

    c30ad2c01e8f93135ec7682c535e0a81bc2d177c301e196376c5f5838b5c8e86

ICC profiles are not bundled with Family Book.

## Starting Family Book

From the repository root, activate the virtual environment:

```bash
source .venv/bin/activate
python web/app.py
```

Open the application in your browser:

    http://127.0.0.1:5000

Family Book is configured for local operation by default.

### Trusted Local Network Access

To enable access from another computer on a trusted local network:

```bash
export FAMILYBOOK_HOST=192.168.1.100
export FAMILYBOOK_PORT=5000
export FAMILYBOOK_TRUSTED_HOSTS=localhost,127.0.0.1,192.168.1.100
python web/app.py
```

Replace 192.168.1.100 with your server's actual IP address.

Open http://192.168.1.100:5000 in your browser.

| Variable | Default | Purpose |
|---|---|---|
| FAMILYBOOK_HOST | 127.0.0.1 | Listening address |
| FAMILYBOOK_PORT | 5000 | Listening port |
| FAMILYBOOK_TRUSTED_HOSTS | 127.0.0.1,localhost | Permitted hosts |

Remote access must be explicitly enabled.

Family Book does not provide user authentication.
Only enable network access on a trusted, access-controlled
local network. Do not expose the application to the internet.

The built-in Flask server is not intended for public
internet deployment.

Debug mode is disabled by default.

An optional FAMILYBOOK_SECRET_KEY environment variable
can provide a persistent session signing key.
Otherwise, a random key is generated at startup.

## Demonstration Project

A fictional Arabic genealogy dataset is included:

    projects/example.ged

The dataset contains:

- 124 individuals.
- 31 families.
- 91 family-child relationships.

Create a project through the web interface and import
this GEDCOM file.

The supplied default theme and testing production profile
can be used to explore publication generation.

No real personal genealogy records are included in the
demonstration dataset.

## Production Compliance

Family Book provides technical PDF inspection and
production readiness assessment against configured
production requirements.

These checks support print production preparation but
do not constitute independent PDF/X-4 certification.

Some requirements may need external verification
or additional evidence.

Adobe Acrobat preflight report import is an optional
complementary workflow.

## Development and Verification

Install development dependencies:

```bash
python -m pip install -e ".[dev]"
```

Development verification scripts are located in:

    verification/

Technical specifications and historical development
documentation are located in:

    Docs/

Some historical verification procedures require specific
project configurations or external evidence.

## Data Privacy

Project databases, personal GEDCOM files, generated PDFs
and local production resources should not be committed
to the public source repository.

The included demonstration GEDCOM file must remain
fictional.

## Security and Deployment

Family Book is designed for local, single-user operation.

The application includes the following safeguards:

- Localhost binding by default and configurable trusted hosts.
- Debug mode disabled by default.
- Random session secret unless explicitly configured.
- HTTP-only and SameSite Strict session cookies.
- Same-origin checks for modifying HTTP requests.
- GEDCOM filename and filesystem path validation.
- Protection against accidental genealogy file overwrites.
- Publication output path and symbolic link checks.
- Configurable maximum HTTP request size.

The default maximum request size is 100 MiB.
It can be changed through the environment variable
`FAMILYBOOK_MAX_UPLOAD_BYTES`, expressed in bytes.

Runtime genealogy and publication directories are created
automatically and excluded from Git tracking.

Family Book does not currently provide multi-user authentication,
role-based authorization, comprehensive token-based CSRF protection,
or complete filesystem and process isolation.

Modifying HTTP requests must include a valid same-origin
Origin or Referer header.

Do not expose the application directly to the internet or
untrusted networks. Use trusted genealogy files, themes,
production profiles and external inspection reports.

Keep Python dependencies and external rendering and inspection
tools updated.

The implemented safeguards have undergone targeted verification,
but do not constitute an independent security audit.

## License

Family Book is licensed under the GNU Affero General
Public License, version 3.0 only (AGPL-3.0-only).

See LICENSE for the complete license terms.

Third-party components retain their respective licenses.

See THIRD-PARTY-NOTICES.md for details.
