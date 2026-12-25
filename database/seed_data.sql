PRAGMA foreign_keys = ON;

BEGIN TRANSACTION;


-- ============================================
-- 1. INSERT CUSTOMER DATA
-- ============================================

INSERT INTO customers
(
    customer_id,
    customer_name,
    email,
    city
)
VALUES
('C001', 'ABC Technologies',
 'accounts.abc@example.com', 'Mumbai'),

('C002', 'XYZ Solutions',
 'finance.xyz@example.com', 'Pune'),

('C003', 'Delta Systems',
 'accounts.delta@example.com', 'Bangalore'),

('C004', 'Nova Enterprises',
 'finance.nova@example.com', 'Delhi'),

('C005', 'Apex Industries',
 'accounts.apex@example.com', 'Hyderabad'),

('C006', 'Vertex Consulting',
 'finance.vertex@example.com', 'Chennai'),

('C007', 'Orion Digital',
 'accounts.orion@example.com', 'Mumbai'),

('C008', 'Zenith Infotech',
 'finance.zenith@example.com', 'Kolkata'),

('C009', 'Quantum Analytics',
 'accounts.quantum@example.com', 'Gurgaon'),

('C010', 'BlueWave Solutions',
 'finance.bluewave@example.com', 'Noida');


-- ============================================
-- 2. INSERT INVOICE DATA
-- All amounts are stored in paise
-- ============================================

INSERT INTO invoices
(
    invoice_id,
    customer_id,
    invoice_date,
    due_date,
    invoice_amount,
    description
)
VALUES

-- Customer C001

('INV001', 'C001',
 DATE('now','localtime','-60 days'),
 DATE('now','localtime','-30 days'),
 2000000, 'Software Development'),

('INV002', 'C001',
 DATE('now','localtime','-15 days'),
 DATE('now','localtime','+15 days'),
 1500000, 'Cloud Maintenance'),

('INV003', 'C001',
 DATE('now','localtime','-90 days'),
 DATE('now','localtime','-60 days'),
 3000000, 'Data Migration'),

('INV004', 'C001',
 DATE('now','localtime','-40 days'),
 DATE('now','localtime','-10 days'),
 2500000, 'Technical Support'),


-- Customer C002

('INV005', 'C002',
 DATE('now','localtime','-75 days'),
 DATE('now','localtime','-45 days'),
 5000000, 'ERP Implementation'),

('INV006', 'C002',
 DATE('now','localtime','-20 days'),
 DATE('now','localtime','+10 days'),
 1800000, 'Database Maintenance'),

('INV007', 'C002',
 DATE('now','localtime','-35 days'),
 DATE('now','localtime','-5 days'),
 1200000, 'API Integration'),

('INV008', 'C002',
 DATE('now','localtime','-120 days'),
 DATE('now','localtime','-90 days'),
 4000000, 'Application Development'),


-- Customer C003

('INV009', 'C003',
 DATE('now','localtime','-50 days'),
 DATE('now','localtime','-20 days'),
 2200000, 'Business Intelligence'),

('INV010', 'C003',
 DATE('now','localtime','-10 days'),
 DATE('now','localtime','+20 days'),
 3500000, 'Data Engineering'),

('INV011', 'C003',
 DATE('now','localtime','-100 days'),
 DATE('now','localtime','-70 days'),
 4500000, 'Infrastructure Upgrade'),

('INV012', 'C003',
 DATE('now','localtime','-45 days'),
 DATE('now','localtime','-15 days'),
 1000000, 'Annual Maintenance'),


-- Customer C004

('INV013', 'C004',
 DATE('now','localtime','-65 days'),
 DATE('now','localtime','-35 days'),
 2800000, 'Website Development'),

('INV014', 'C004',
 DATE('now','localtime','-25 days'),
 DATE('now','localtime','+5 days'),
 1600000, 'IT Consulting'),

('INV015', 'C004',
 DATE('now','localtime','-30 days'),
 DATE('now','localtime'),
 1900000, 'Server Maintenance'),


-- Customer C005

('INV016', 'C005',
 DATE('now','localtime','-150 days'),
 DATE('now','localtime','-120 days'),
 6000000, 'Enterprise Software'),

('INV017', 'C005',
 DATE('now','localtime','-55 days'),
 DATE('now','localtime','-25 days'),
 3200000, 'Cloud Migration'),

('INV018', 'C005',
 DATE('now','localtime','-12 days'),
 DATE('now','localtime','+18 days'),
 1400000, 'Security Assessment'),

('INV019', 'C005',
 DATE('now','localtime','-80 days'),
 DATE('now','localtime','-50 days'),
 2700000, 'Analytics Dashboard'),


-- Customer C006

('INV020', 'C006',
 DATE('now','localtime','-70 days'),
 DATE('now','localtime','-40 days'),
 2400000, 'ETL Development'),

('INV021', 'C006',
 DATE('now','localtime','-18 days'),
 DATE('now','localtime','+12 days'),
 3800000, 'Data Warehousing'),

('INV022', 'C006',
 DATE('now','localtime','-48 days'),
 DATE('now','localtime','-18 days'),
 1100000, 'Production Support'),


-- Customer C007

('INV023', 'C007',
 DATE('now','localtime','-95 days'),
 DATE('now','localtime','-65 days'),
 5500000, 'AI Implementation'),

('INV024', 'C007',
 DATE('now','localtime','-5 days'),
 DATE('now','localtime','+25 days'),
 2100000, 'Application Testing'),

('INV025', 'C007',
 DATE('now','localtime','-42 days'),
 DATE('now','localtime','-12 days'),
 1700000, 'System Integration'),


-- Customer C008

('INV026', 'C008',
 DATE('now','localtime','-85 days'),
 DATE('now','localtime','-55 days'),
 3300000, 'Database Optimization'),

('INV027', 'C008',
 DATE('now','localtime','-8 days'),
 DATE('now','localtime','+22 days'),
 2600000, 'DevOps Consulting'),

('INV028', 'C008',
 DATE('now','localtime','-135 days'),
 DATE('now','localtime','-105 days'),
 4800000, 'Platform Engineering'),


-- Customer C009
-- Both invoices are fully paid

('INV029', 'C009',
 DATE('now','localtime','-60 days'),
 DATE('now','localtime','-30 days'),
 2000000, 'Dashboard Development'),

('INV030', 'C009',
 DATE('now','localtime','-40 days'),
 DATE('now','localtime','-10 days'),
 3000000, 'Data Analytics');


-- Customer C010 intentionally has no invoices


-- ============================================
-- 3. INSERT PAYMENT DATA
-- ============================================

INSERT INTO payments
(
    payment_id,
    invoice_id,
    payment_date,
    payment_amount,
    payment_method
)
VALUES

-- INV001: Two partial payments
-- Invoice = 20000, Paid = 8000

('P001', 'INV001',
 DATE('now','localtime','-45 days'),
 500000, 'UPI'),

('P002', 'INV001',
 DATE('now','localtime','-35 days'),
 300000, 'NEFT'),


-- INV003: Fully paid

('P003', 'INV003',
 DATE('now','localtime','-65 days'),
 3000000, 'NEFT'),


-- INV005: Partially paid

('P004', 'INV005',
 DATE('now','localtime','-50 days'),
 2000000, 'NEFT'),


-- INV007: Fully paid

('P005', 'INV007',
 DATE('now','localtime','-10 days'),
 1200000, 'UPI'),


-- INV008: Partially paid

('P006', 'INV008',
 DATE('now','localtime','-95 days'),
 1500000, 'IMPS'),


-- INV009: Fully paid

('P007', 'INV009',
 DATE('now','localtime','-25 days'),
 2200000, 'NEFT'),


-- INV011: Partially paid

('P008', 'INV011',
 DATE('now','localtime','-75 days'),
 2000000, 'NEFT'),


-- INV013: Fully paid

('P009', 'INV013',
 DATE('now','localtime','-40 days'),
 2800000, 'IMPS'),


-- INV016: Partially paid

('P010', 'INV016',
 DATE('now','localtime','-125 days'),
 2500000, 'NEFT'),


-- INV019: Fully paid

('P011', 'INV019',
 DATE('now','localtime','-55 days'),
 2700000, 'UPI'),


-- INV020: Partially paid

('P012', 'INV020',
 DATE('now','localtime','-45 days'),
 1000000, 'NEFT'),


-- INV023: Partially paid

('P013', 'INV023',
 DATE('now','localtime','-70 days'),
 2500000, 'IMPS'),


-- INV029: Fully paid

('P014', 'INV029',
 DATE('now','localtime','-35 days'),
 2000000, 'NEFT'),


-- INV030: Fully paid

('P015', 'INV030',
 DATE('now','localtime','-15 days'),
 3000000, 'UPI');


COMMIT;