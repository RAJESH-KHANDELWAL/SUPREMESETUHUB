-- Initial PostgreSQL schema for fictional non-explicit world metadata.
CREATE SCHEMA IF NOT EXISTS mukti_mahal;
CREATE TABLE IF NOT EXISTS mukti_mahal.worlds (
    world_id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name text NOT NULL CHECK (length(trim(name)) > 0),
    default_locale text NOT NULL DEFAULT 'hi-IN',
    created_at timestamptz NOT NULL DEFAULT CURRENT_TIMESTAMP
);
