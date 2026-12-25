PRAGMA foreign_keys = ON;


-- ============================================
-- TABLE 1: CUSTOMERS
-- ============================================

CREATE TABLE IF NOT EXISTS customers
(
    customer_id     TEXT PRIMARY KEY NOT NULL,
    customer_name   TEXT NOT NULL,
    email           TEXT NOT NULL UNIQUE,
    city            TEXT,
    created_at      TEXT DEFAULT CURRENT_TIMESTAMP
);


-- ============================================
-- TABLE 2: INVOICES
-- ============================================

CREATE TABLE IF NOT EXISTS invoices
(
    invoice_id      TEXT PRIMARY KEY NOT NULL,
    customer_id     TEXT NOT NULL,
    invoice_date    TEXT NOT NULL,
    due_date        TEXT NOT NULL,
    invoice_amount  INTEGER NOT NULL,
    description     TEXT,
    created_at      TEXT DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_invoice_customer
        FOREIGN KEY (customer_id)
        REFERENCES customers(customer_id),

    CONSTRAINT chk_invoice_amount
        CHECK (
            typeof(invoice_amount) = 'integer'
            AND invoice_amount > 0
        ),

    CONSTRAINT chk_due_date
        CHECK (due_date >= invoice_date)
);


-- ============================================
-- TABLE 3: PAYMENTS
-- ============================================

CREATE TABLE IF NOT EXISTS payments
(
    payment_id      TEXT PRIMARY KEY NOT NULL,
    invoice_id      TEXT NOT NULL,
    payment_date    TEXT NOT NULL,
    payment_amount  INTEGER NOT NULL,
    payment_method  TEXT NOT NULL,
    created_at      TEXT DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_payment_invoice
        FOREIGN KEY (invoice_id)
        REFERENCES invoices(invoice_id),

    CONSTRAINT chk_payment_amount
        CHECK (
            typeof(payment_amount) = 'integer'
            AND payment_amount > 0
        ),

    CONSTRAINT chk_payment_method
        CHECK (
            payment_method IN
            (
                'UPI',
                'NEFT',
                'RTGS',
                'IMPS',
                'Credit Card',
                'Cash'
            )
        )
);


-- ============================================
-- INDEXES
-- ============================================

CREATE INDEX IF NOT EXISTS idx_invoice_customer
ON invoices(customer_id);


CREATE INDEX IF NOT EXISTS idx_invoice_due_date
ON invoices(due_date);


CREATE INDEX IF NOT EXISTS idx_payment_invoice
ON payments(invoice_id);


CREATE INDEX IF NOT EXISTS idx_payment_date
ON payments(payment_date);


-- 4. Create views
CREATE VIEW IF NOT EXISTS vw_invoice_summary AS
SELECT
    i.invoice_id,
    i.customer_id,
    c.customer_name,
    c.email,
    i.invoice_date,
    i.due_date,
    i.invoice_amount,
    COALESCE(SUM(p.payment_amount), 0) AS total_paid,
    i.invoice_amount - COALESCE(SUM(p.payment_amount), 0)
        AS outstanding_amount
FROM invoices i
INNER JOIN customers c
    ON i.customer_id = c.customer_id
LEFT JOIN payments p
    ON i.invoice_id = p.invoice_id
GROUP BY
    i.invoice_id,
    i.customer_id,
    c.customer_name,
    c.email,
    i.invoice_date,
    i.due_date,
    i.invoice_amount;