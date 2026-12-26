from database.db import get_connection
import json



def get_overdue_invoices() -> list[dict]:
    """
    Retrieve all unpaid or partially paid invoices
    whose due dates have passed.

    Returns:
        A list of overdue invoices with customer details,
        due dates and outstanding amounts in paise.
    """
    conn=get_connection()

    try:
        query="""select * from vw_invoice_summary where outstanding_amount>0 AND due_date < DATE('now','localtime')"""
        rows=conn.execute(query).fetchall()

        return [dict(row) for row in rows]

    finally:
        conn.close()


def get_customer_balance(customer_id: str) -> dict:
    """
    Retrieve the financial balance of a specific customer,
    including total billed, total paid, outstanding balance
    and overdue balance in INR.

    Args:
        customer_id: Unique customer identifier, e.g. C001.

    Returns:
        A dictionary containing the customer's financial summary.
    """
    conn=get_connection()

    try:
        query = """
            SELECT
                customer_id,
                customer_name,
                COUNT(invoice_id) AS total_invoices,
                SUM(invoice_amount) / 100.0 AS total_billed,
                SUM(total_paid) / 100.0 AS total_paid,
                SUM(outstanding_amount) / 100.0 AS outstanding_balance,
                SUM(
                    CASE
                        WHEN due_date < DATE('now', 'localtime')
                        AND outstanding_amount > 0
                        THEN outstanding_amount
                        ELSE 0
                    END
                ) / 100.0 AS overdue_balance
            FROM vw_invoice_summary
            WHERE customer_id = ?
            GROUP BY customer_id, customer_name
        """

        row = conn.execute(query, (customer_id,)).fetchone()

        return dict(row) if row else {
            "message": "No invoices found for this customer"
        }

    finally:
        conn.close()


def summarize_outstanding_payments() -> dict:
    """
    Summarize outstanding payments across all customers.
    """
    pass


def draft_payment_reminder(customer_id: str) -> dict:
    """
    Prepare a payment reminder draft for a customer
    with overdue invoices.
    """
    pass


if __name__ == "__main__":
    result = get_customer_balance('C001')
    print(json.dumps(result, indent=4))