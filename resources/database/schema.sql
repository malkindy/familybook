-- ============================================================================
-- Family Book Version 1
-- SQLite Database Schema
--
-- File: src/familybook/db/schema.sql
--
-- Generated from:
--   FB-1000  Physical Database Schema
--   FB-1100  SQLite DDL Implementation Standard
--
-- This file is a direct implementation of the approved physical schema.
-- No architectural decisions are introduced here.
-- ============================================================================

PRAGMA foreign_keys = ON;

BEGIN TRANSACTION;

-- ============================================================================
-- Table: person
-- ============================================================================

CREATE TABLE person (

    person_id INTEGER PRIMARY KEY,

    gedcom_id TEXT NOT NULL,
    sex TEXT NOT NULL,
    given_name TEXT,
    surname TEXT,
    name_original TEXT,

    birth_date_qualifier TEXT,
    birth_calendar TEXT,
    birth_year INTEGER,
    birth_month INTEGER,
    birth_day INTEGER,
    birth_end_calendar TEXT,
    birth_end_year INTEGER,
    birth_end_month INTEGER,
    birth_end_day INTEGER,
    birth_date_original TEXT,

    death_date_qualifier TEXT,
    death_calendar TEXT,
    death_year INTEGER,
    death_month INTEGER,
    death_day INTEGER,
    death_end_calendar TEXT,
    death_end_year INTEGER,
    death_end_month INTEGER,
    death_end_day INTEGER,
    death_date_original TEXT,

    publication_id TEXT NOT NULL,

    UNIQUE (
        gedcom_id
    ),

    UNIQUE (
        publication_id
    ),

    CHECK (
        sex IN ('M', 'F')
    ),

    CHECK (
        birth_date_qualifier IS NULL
        OR birth_date_qualifier IN (
            'EXACT',
            'ABT',
            'BEF',
            'AFT',
            'BET'
        )
    ),

    CHECK (
        death_date_qualifier IS NULL
        OR death_date_qualifier IN (
            'EXACT',
            'ABT',
            'BEF',
            'AFT',
            'BET'
        )
    ),

    CHECK (
        birth_calendar IS NULL
        OR birth_calendar IN (
            'GREGORIAN',
            'HIJRI'
        )
    ),

    CHECK (
        birth_end_calendar IS NULL
        OR birth_end_calendar IN (
            'GREGORIAN',
            'HIJRI'
        )
    ),

    CHECK (
        death_calendar IS NULL
        OR death_calendar IN (
            'GREGORIAN',
            'HIJRI'
        )
    ),

    CHECK (
        death_end_calendar IS NULL
        OR death_end_calendar IN (
            'GREGORIAN',
            'HIJRI'
        )
    ),

    CHECK (
        (
            birth_date_qualifier IS NULL
            AND birth_calendar IS NULL
            AND birth_year IS NULL
            AND birth_month IS NULL
            AND birth_day IS NULL
            AND birth_end_calendar IS NULL
            AND birth_end_year IS NULL
            AND birth_end_month IS NULL
            AND birth_end_day IS NULL
        )
        OR
        (
            birth_date_qualifier IS NOT NULL
            AND birth_calendar IS NOT NULL
            AND birth_year IS NOT NULL
        )
    ),

    CHECK (
        (
            death_date_qualifier IS NULL
            AND death_calendar IS NULL
            AND death_year IS NULL
            AND death_month IS NULL
            AND death_day IS NULL
            AND death_end_calendar IS NULL
            AND death_end_year IS NULL
            AND death_end_month IS NULL
            AND death_end_day IS NULL
        )
        OR
        (
            death_date_qualifier IS NOT NULL
            AND death_calendar IS NOT NULL
            AND death_year IS NOT NULL
        )
    ),

    CHECK (
        birth_month IS NULL
        OR (
            birth_year IS NOT NULL
            AND birth_month BETWEEN 1 AND 12
        )
    ),

    CHECK (
        birth_day IS NULL
        OR (
            birth_year IS NOT NULL
            AND birth_month IS NOT NULL
            AND birth_day BETWEEN 1 AND 31
        )
    ),

    CHECK (
        death_month IS NULL
        OR (
            death_year IS NOT NULL
            AND death_month BETWEEN 1 AND 12
        )
    ),

    CHECK (
        death_day IS NULL
        OR (
            death_year IS NOT NULL
            AND death_month IS NOT NULL
            AND death_day BETWEEN 1 AND 31
        )
    ),

    CHECK (
        birth_end_month IS NULL
        OR (
            birth_end_year IS NOT NULL
            AND birth_end_month BETWEEN 1 AND 12
        )
    ),

    CHECK (
        birth_end_day IS NULL
        OR (
            birth_end_year IS NOT NULL
            AND birth_end_month IS NOT NULL
            AND birth_end_day BETWEEN 1 AND 31
        )
    ),

    CHECK (
        death_end_month IS NULL
        OR (
            death_end_year IS NOT NULL
            AND death_end_month BETWEEN 1 AND 12
        )
    ),

    CHECK (
        death_end_day IS NULL
        OR (
            death_end_year IS NOT NULL
            AND death_end_month IS NOT NULL
            AND death_end_day BETWEEN 1 AND 31
        )
    ),

    CHECK (
        (
            birth_date_qualifier = 'BET'
            AND birth_end_calendar IS NOT NULL
            AND birth_end_year IS NOT NULL
        )
        OR
        (
            birth_date_qualifier IS NULL
            OR birth_date_qualifier <> 'BET'
        )
    ),

    CHECK (
        (
            death_date_qualifier = 'BET'
            AND death_end_calendar IS NOT NULL
            AND death_end_year IS NOT NULL
        )
        OR
        (
            death_date_qualifier IS NULL
            OR death_date_qualifier <> 'BET'
        )
    ),

    CHECK (
        birth_date_qualifier = 'BET'
        OR (
            birth_end_calendar IS NULL
            AND birth_end_year IS NULL
            AND birth_end_month IS NULL
            AND birth_end_day IS NULL
        )
    ),

    CHECK (
        death_date_qualifier = 'BET'
        OR (
            death_end_calendar IS NULL
            AND death_end_year IS NULL
            AND death_end_month IS NULL
            AND death_end_day IS NULL
        )
    )
);

-- ============================================================================
-- Table: family
-- ============================================================================

CREATE TABLE family (

    family_id INTEGER PRIMARY KEY,

    gedcom_id TEXT NOT NULL,
    spouse_1_id INTEGER,
    spouse_2_id INTEGER,
    publication_id TEXT NOT NULL,

    UNIQUE (
        gedcom_id
    ),

    UNIQUE (
        publication_id
    ),

    CHECK (
        spouse_1_id IS NULL
        OR spouse_2_id IS NULL
        OR spouse_1_id <> spouse_2_id
    ),

    FOREIGN KEY (spouse_1_id)
        REFERENCES person(person_id)
        ON DELETE RESTRICT,

    FOREIGN KEY (spouse_2_id)
        REFERENCES person(person_id)
        ON DELETE RESTRICT
);

-- ============================================================================
-- Table: family_child
-- ============================================================================

CREATE TABLE family_child (

    family_child_id INTEGER PRIMARY KEY,

    family_id INTEGER NOT NULL,
    child_person_id INTEGER NOT NULL,
    child_order INTEGER NOT NULL,

    UNIQUE (
        family_id,
        child_person_id
    ),

    UNIQUE (
        family_id,
        child_order
    ),

    CHECK (
        child_order > 0
    ),

    FOREIGN KEY (family_id)
        REFERENCES family(family_id)
        ON DELETE CASCADE,

    FOREIGN KEY (child_person_id)
        REFERENCES person(person_id)
        ON DELETE RESTRICT
);

-- ============================================================================
-- Table: import
-- ============================================================================

CREATE TABLE import (

    import_id INTEGER PRIMARY KEY,

    original_filename TEXT NOT NULL,
    source_hash TEXT NOT NULL,
    gedcom_version TEXT,
    character_encoding TEXT,
    source_application TEXT,
    imported_at TEXT NOT NULL,
    person_count INTEGER,
    family_count INTEGER,
    family_child_count INTEGER,

    CHECK (
        person_count IS NULL
        OR person_count >= 0
    ),

    CHECK (
        family_count IS NULL
        OR family_count >= 0
    ),

    CHECK (
        family_child_count IS NULL
        OR family_child_count >= 0
    )
);

-- ============================================================================
-- Table: production_profile
-- ============================================================================

CREATE TABLE production_profile (

    production_profile_id INTEGER PRIMARY KEY,

    name TEXT NOT NULL,
    description TEXT,
    printer_name TEXT,
    created_at TEXT NOT NULL,
    updated_at TEXT NOT NULL,

    UNIQUE (
        name
    )
);

-- ============================================================================
-- Table: publication
-- ============================================================================

CREATE TABLE publication (

    publication_id INTEGER PRIMARY KEY,

    production_profile_id INTEGER NOT NULL,
    created_at TEXT NOT NULL,
    updated_at TEXT NOT NULL,

    FOREIGN KEY (production_profile_id)
        REFERENCES production_profile(production_profile_id)
        ON DELETE RESTRICT
);

-- ============================================================================
-- Table: publication_content
-- ============================================================================

CREATE TABLE publication_content (

    publication_content_id INTEGER PRIMARY KEY,

    publication_id INTEGER NOT NULL,
    content_type TEXT NOT NULL,
    content_text TEXT NOT NULL,
    created_at TEXT NOT NULL,
    updated_at TEXT NOT NULL,

    UNIQUE (
        publication_id,
        content_type
    ),

    CHECK (
        content_type IN (
            'TITLE',
            'SUBTITLE',
            'INTRODUCTION',
            'ACKNOWLEDGEMENTS',
            'DEDICATION',
            'EXPLANATORY_TEXT',
            'BACK_COVER_TEXT',
            'REFERENCES'
        )
    ),

    FOREIGN KEY (publication_id)
        REFERENCES publication(publication_id)
        ON DELETE CASCADE
);

-- ============================================================================
-- Table: theme_property
-- ============================================================================

CREATE TABLE theme_property (

    theme_property_id INTEGER PRIMARY KEY,

    code TEXT NOT NULL,
    property_group TEXT NOT NULL,
    data_type TEXT NOT NULL,
    unit TEXT,
    classification TEXT NOT NULL,

    value_boolean INTEGER,
    value_integer INTEGER,
    value_decimal REAL,
    value_text TEXT,

    display_order INTEGER,
    active INTEGER NOT NULL,
    updated_at TEXT NOT NULL,

    UNIQUE (
        code
    ),

    CHECK (
        property_group IN (
            'PAGE',
            'CHART',
            'PERSON_BOX',
            'TYPOGRAPHY',
            'RELATIONSHIP_LINES',
            'SPACING',
            'COLORS_STYLING',
            'PUBLICATION_ELEMENTS'
        )
    ),

    CHECK (
        data_type IN (
            'BOOLEAN',
            'INTEGER',
            'DECIMAL',
            'TEXT',
            'ENUM',
            'COLOR',
            'FONT'
        )
    ),

    CHECK (
        classification IN (
            'USER_CONFIGURABLE',
            'USER_CONFIGURABLE_SYSTEM_ENFORCED',
            'OPTIONAL_USER_CONFIGURABLE'
        )
    ),

    CHECK (
        value_boolean IS NULL
        OR value_boolean IN (0, 1)
    ),

    CHECK (
        active IN (0, 1)
    ),

    CHECK (
        active = 0
        OR (
            (
                CASE WHEN value_boolean IS NOT NULL THEN 1 ELSE 0 END +
                CASE WHEN value_integer IS NOT NULL THEN 1 ELSE 0 END +
                CASE WHEN value_decimal IS NOT NULL THEN 1 ELSE 0 END +
                CASE WHEN value_text IS NOT NULL THEN 1 ELSE 0 END
            ) = 1
        )
    )
);

-- ============================================================================
-- Table: production_profile_value
-- ============================================================================

CREATE TABLE production_profile_value (

    production_profile_value_id INTEGER PRIMARY KEY,

    production_profile_id INTEGER NOT NULL,
    code TEXT NOT NULL,
    property_group TEXT NOT NULL,
    data_type TEXT NOT NULL,
    unit TEXT,
    value_boolean INTEGER,
    value_integer INTEGER,
    value_decimal REAL,
    value_text TEXT,
    updated_at TEXT NOT NULL,

    UNIQUE (
        production_profile_id,
        code
    ),

    CHECK (
        property_group IN (
            'PDF',
            'PAGE',
            'BLEED',
            'MARKS',
            'COLOR',
            'IMAGE',
            'LINE',
            'TRANSPARENCY',
            'OVERPRINT',
            'FONT',
            'PREFLIGHT',
            'APPROVAL'
        )
    ),

    CHECK (
        data_type IN (
            'BOOLEAN',
            'INTEGER',
            'DECIMAL',
            'TEXT',
            'ENUM'
        )
    ),

    CHECK (
        value_boolean IS NULL
        OR value_boolean IN (0, 1)
    ),

    CHECK (
        (
            CASE WHEN value_boolean IS NOT NULL THEN 1 ELSE 0 END +
            CASE WHEN value_integer IS NOT NULL THEN 1 ELSE 0 END +
            CASE WHEN value_decimal IS NOT NULL THEN 1 ELSE 0 END +
            CASE WHEN value_text IS NOT NULL THEN 1 ELSE 0 END
        ) = 1
    ),

    FOREIGN KEY (production_profile_id)
        REFERENCES production_profile(production_profile_id)
        ON DELETE CASCADE
);

-- ============================================================================
-- Table: production_artifact
-- ============================================================================

CREATE TABLE production_artifact (

    production_artifact_id INTEGER PRIMARY KEY,

    publication_id INTEGER NOT NULL,

    artifact_type TEXT NOT NULL,

    artifact_purpose TEXT NOT NULL,

    file_reference TEXT NOT NULL,

    filename TEXT NOT NULL,

    checksum TEXT NOT NULL,

    file_size_bytes INTEGER NOT NULL,

    generated_at TEXT NOT NULL,

    renderer_name TEXT NOT NULL,

    renderer_version TEXT NOT NULL,

    generation_state_version INTEGER NOT NULL,

    generation_state TEXT NOT NULL,

    CHECK (artifact_type = 'PDF'),

    CHECK (artifact_purpose IN ('PREVIEW', 'DEVELOPMENT', 'FINAL')),

    CHECK (length(checksum) = 64 AND checksum NOT GLOB '*[^0-9a-fA-F]*'),

    CHECK (file_size_bytes > 0),

    CHECK (generation_state_version >= 1),

    FOREIGN KEY (publication_id) REFERENCES publication(publication_id) ON DELETE RESTRICT
);

-- ============================================================================
-- Table: production_evaluation
-- ============================================================================

CREATE TABLE production_evaluation (

    production_evaluation_id INTEGER PRIMARY KEY,

    production_artifact_id INTEGER NOT NULL,

    evaluation_result TEXT NOT NULL,

    evaluator_name TEXT NOT NULL,

    evaluator_version TEXT NOT NULL,

    evaluated_at TEXT NOT NULL,

    requirements_reference TEXT NOT NULL,

    evidence_reference TEXT,

    CHECK (evaluation_result IN ('PASS', 'FAIL', 'NOT_EVALUATED')),

    FOREIGN KEY (production_artifact_id) REFERENCES production_artifact(production_artifact_id) ON DELETE RESTRICT
);

-- ============================================================================
-- Table: production_finding
-- ============================================================================

CREATE TABLE production_finding (

    production_finding_id INTEGER PRIMARY KEY,

    production_evaluation_id INTEGER NOT NULL,

    requirement_code TEXT NOT NULL,

    evaluation_result TEXT NOT NULL,

    severity TEXT NOT NULL,

    is_blocking INTEGER NOT NULL,

    expected_condition TEXT,

    observed_condition TEXT,

    evidence_reference TEXT,

    evidence_provenance TEXT NOT NULL,

    page_or_location TEXT,

    message TEXT NOT NULL,

    created_at TEXT NOT NULL,

    CHECK (evaluation_result IN ('PASS', 'FAIL', 'NOT_EVALUATED')),

    CHECK (severity IN ('INFO', 'WARNING', 'ERROR')),

    CHECK (is_blocking IN (0, 1)),

    FOREIGN KEY (production_evaluation_id) REFERENCES production_evaluation(production_evaluation_id) ON DELETE RESTRICT
);

-- ============================================================================
-- Table: production_preflight_run
-- ============================================================================

CREATE TABLE production_preflight_run (

    production_preflight_run_id INTEGER PRIMARY KEY,

    production_artifact_id INTEGER NOT NULL,

    preflight_provider TEXT,

    preflight_version TEXT,

    preflight_profile_reference TEXT,

    execution_status TEXT NOT NULL,

    preflight_result TEXT NOT NULL,

    executed_at TEXT,

    report_reference TEXT,

    report_checksum TEXT,

    CHECK (execution_status IN ('PENDING', 'RUNNING', 'COMPLETED', 'FAILED')),

    CHECK (preflight_result IN ('PASS', 'FAIL', 'NOT_EVALUATED')),

    CHECK ((preflight_result = 'NOT_EVALUATED' OR execution_status = 'COMPLETED')),

    CHECK ((execution_status = 'COMPLETED' AND report_reference IS NOT NULL AND report_checksum IS NOT NULL) OR execution_status <> 'COMPLETED'),

    CHECK ((execution_status NOT IN ('RUNNING', 'COMPLETED', 'FAILED') OR (preflight_provider IS NOT NULL AND executed_at IS NOT NULL))),

    CHECK ((report_checksum IS NULL OR (length(report_checksum) = 64 AND report_checksum NOT GLOB '*[^0-9a-fA-F]*'))),

    FOREIGN KEY (production_artifact_id) REFERENCES production_artifact(production_artifact_id) ON DELETE RESTRICT
);

-- ============================================================================
-- Table: production_preflight_finding
-- Provider-neutral observations extracted from retained external evidence.
-- The original report remains authoritative; these rows are interpretations.
-- ============================================================================

CREATE TABLE production_preflight_finding (

    production_preflight_finding_id INTEGER PRIMARY KEY,

    production_preflight_run_id INTEGER NOT NULL,

    finding_order INTEGER NOT NULL CHECK (finding_order >= 1),

    severity TEXT NOT NULL CHECK (length(trim(severity)) > 0),

    original_message TEXT NOT NULL CHECK (length(trim(original_message)) > 0),

    affected_pages TEXT,

    UNIQUE (production_preflight_run_id, finding_order),

    FOREIGN KEY (production_preflight_run_id)
        REFERENCES production_preflight_run(production_preflight_run_id)
        ON DELETE RESTRICT
);

-- ============================================================================
-- Table: production_authorization
-- ============================================================================

CREATE TABLE production_authorization (

    production_authorization_id INTEGER PRIMARY KEY,

    production_artifact_id INTEGER NOT NULL,

    authorization_type TEXT NOT NULL,

    authorization_requirement TEXT NOT NULL,

    authorized_by TEXT NOT NULL,

    authorized_role TEXT NOT NULL,

    authorized_at TEXT NOT NULL,

    decision_reason TEXT,

    evidence_reference TEXT,

    related_authorization_id INTEGER,

    warning_finding_id INTEGER,

    warning_preflight_run_id INTEGER,

    warning_report_checksum TEXT,

    warning_report_locator TEXT,

    CHECK (authorization_type IN ('APPROVAL', 'REJECTION', 'REVOCATION', 'WARNING_ACCEPTANCE')),

    CHECK ((authorization_type = 'REVOCATION' AND related_authorization_id IS NOT NULL) OR (authorization_type <> 'REVOCATION' AND related_authorization_id IS NULL)),

    CHECK ((authorization_type = 'WARNING_ACCEPTANCE' AND ((warning_finding_id IS NOT NULL AND warning_preflight_run_id IS NULL AND warning_report_checksum IS NULL AND warning_report_locator IS NULL) OR (warning_finding_id IS NULL AND warning_preflight_run_id IS NOT NULL AND warning_report_checksum IS NOT NULL AND warning_report_locator IS NOT NULL))) OR (authorization_type <> 'WARNING_ACCEPTANCE' AND warning_finding_id IS NULL AND warning_preflight_run_id IS NULL AND warning_report_checksum IS NULL AND warning_report_locator IS NULL)),

    CHECK ((warning_report_checksum IS NULL OR (length(warning_report_checksum) = 64 AND warning_report_checksum NOT GLOB '*[^0-9a-fA-F]*'))),

    FOREIGN KEY (production_artifact_id) REFERENCES production_artifact(production_artifact_id) ON DELETE RESTRICT,

    FOREIGN KEY (related_authorization_id) REFERENCES production_authorization(production_authorization_id) ON DELETE RESTRICT,

    FOREIGN KEY (warning_finding_id) REFERENCES production_finding(production_finding_id) ON DELETE RESTRICT,

    FOREIGN KEY (warning_preflight_run_id) REFERENCES production_preflight_run(production_preflight_run_id) ON DELETE RESTRICT
);

-- ============================================================================
-- Table: production_artifact_event
-- ============================================================================

CREATE TABLE production_artifact_event (

    production_artifact_event_id INTEGER PRIMARY KEY,

    production_artifact_id INTEGER NOT NULL,

    event_type TEXT NOT NULL,

    event_at TEXT NOT NULL,

    actor_identity TEXT NOT NULL,

    event_reason TEXT,

    artifact_checksum TEXT NOT NULL,

    related_artifact_id INTEGER,

    delivery_reference TEXT,

    readiness_evidence_reference TEXT,

    CHECK (event_type IN ('SELECT_CURRENT_MASTER', 'SUPERSEDE', 'ARCHIVE', 'DELIVER')),

    CHECK (length(artifact_checksum) = 64 AND artifact_checksum NOT GLOB '*[^0-9a-fA-F]*'),

    CHECK ((event_type = 'DELIVER' AND delivery_reference IS NOT NULL AND readiness_evidence_reference IS NOT NULL) OR (event_type <> 'DELIVER' AND delivery_reference IS NULL AND readiness_evidence_reference IS NULL)),

    FOREIGN KEY (production_artifact_id) REFERENCES production_artifact(production_artifact_id) ON DELETE RESTRICT,

    FOREIGN KEY (related_artifact_id) REFERENCES production_artifact(production_artifact_id) ON DELETE RESTRICT
);

CREATE INDEX idx_production_artifact_publication_generated_at
    ON production_artifact (publication_id, generated_at);

COMMIT;

-- ============================================================================
-- End of Schema
-- ============================================================================
