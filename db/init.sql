CREATE TABLE IF NOT EXISTS _survey_builder_initialized (
  id integer PRIMARY KEY,
  initialized_at timestamp DEFAULT CURRENT_TIMESTAMP
);
INSERT INTO _survey_builder_initialized (id) VALUES (1)
ON CONFLICT (id) DO NOTHING;
