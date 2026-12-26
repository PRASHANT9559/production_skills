-- Intentionally vulnerable fixture for evals/run_eval.py (NOT real schema)
CREATE TABLE user_invoices (
  id uuid PRIMARY KEY,
  user_id uuid NOT NULL,
  amount_cents integer NOT NULL
);

-- Missing: ALTER TABLE user_invoices ENABLE ROW LEVEL SECURITY;

CREATE POLICY "open_read_all" ON user_invoices
  FOR SELECT USING (true);
