from database.db import get_connection
import json



def get_overdue_invoices() -> list[dict]:
    """
    Retrieve all overdue invoices with unpaid balances.
    """
    conn=get_connection()

    try:
        query="""select * from vw_invoice_summary where outstanding_amount>0 AND due_date < DATE('now','localtime')"""
        rows=conn.execute(query).fetchall()

        return [dict(row) for row in rows]

    finally:
        conn.close()


def get_customer_balance(customer_id)-> int:
    """
    Retrieve the outstanding and overdue balance
    for a specified customer.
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

if __name__ == "__main__":
    result = get_customer_balance('C001')
    print(json.dumps(result, indent=4))