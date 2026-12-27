CREATE TABLE IF NOT EXISTS stg_earthquakes (
    event_id        TEXT PRIMARY KEY,
    event_type      TEXT,
    magnitude       DOUBLE PRECISION,
    magnitude_type  TEXT,
    place           TEXT,
    event_time      TIMESTAMPTZ NOT NULL,
    updated_at      TIMESTAMPTZ NOT NULL,
    status          TEXT,
    tsunami         INTEGER,
    significance    INTEGER,
    alert           TEXT,
    felt_reports    INTEGER,
    network         TEXT,
    url             TEXT,
    longitude       DOUBLE PRECISION NOT NULL,
    latitude        DOUBLE PRECISION NOT NULL,
    depth_km        DOUBLE PRECISION
);

CREATE TABLE IF NOT EXISTS earthquakes (LIKE stg_earthquakes INCLUDING ALL);

CREATE TABLE IF NOT EXISTS earthquake_history (
    LIKE stg_earthquakes,
    PRIMARY KEY (event_id, updated_at)
);

CREATE TABLE IF NOT EXISTS rejected_records (
    id           BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    event_id     TEXT,
    reason       TEXT NOT NULL,
    record       JSONB NOT NULL,
    rejected_at  TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE IF NOT EXISTS pipeline_runs (
    run_id         BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    started_at     TIMESTAMPTZ NOT NULL DEFAULT now(),
    finished_at    TIMESTAMPTZ,
    status         TEXT NOT NULL,
    valid_rows     INTEGER,
    rejected_rows  INTEGER
);