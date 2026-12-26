from database.db import get_connection
import json


def get_overdue_invoices() -> list[dict]:
    """
    Retrieve all unpaid or partially paid invoices
    whose due dates have passed.

    Returns:
        A list of overdue invoices with customer details,
        due dates and outstanding amounts in INR.
    """
    conn=get_connection()

    try:
        query="""select * from vw_invoice_summary where outstanding_amount>0 
        AND due_date < DATE('now','localtime')"""
        rows=conn.execute(query).fetchall()
        #print(rows)

        return [dict(row) for row in rows] #List comprehension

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
                SUM(invoice_amount) AS total_billed,
                SUM(total_paid) AS total_paid,
                SUM(outstanding_amount) AS outstanding_balance,
                SUM(
                    CASE
                        WHEN due_date < DATE('now', 'localtime')
                        AND outstanding_amount > 0
                        THEN outstanding_amount
                        ELSE 0
                    END
                ) AS overdue_balance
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

    Returns:
    A dictionary containing the outstanding payments across all customers.
    """
    conn=get_connection()
    try:
        query="""Select "INR" as currency, 
        sum(invoice_amount) as total_invoiced,
        sum(total_paid) as total_received,
        sum(outstanding_amount) as total_outstanding,
        sum(
                            CASE
                                WHEN due_date < DATE('now', 'localtime')
                                AND outstanding_amount > 0
                                THEN outstanding_amount
                                ELSE 0
                            END
                        ) AS total_overdue,
        sum(
                                CASE
                                    WHEN due_date >= DATE('now', 'localtime')
                                    AND outstanding_amount > 0
                                    THEN outstanding_amount
                                    ELSE 0
                                END
                            ) AS total_upcoming,
        COUNT(
            DISTINCT CASE
                WHEN outstanding_amount > 0
                THEN customer_id
            END
        ) AS customers_with_dues,
        COUNT(
            DISTINCT CASE
                WHEN due_date < DATE('now', 'localtime')
                AND outstanding_amount > 0
                THEN invoice_id
            END
        ) AS overdue_invoice_count
        from vw_invoice_summary"""

        row = conn.execute(query).fetchone()

        return dict(row) if row else {
                "message": "All customers dues are clear."
            }

    finally:
        conn.close()



def draft_payment_reminder(customer_id: str) -> dict:

    """
    Retrieve customer and overdue invoice details to prepare
    a professional payment reminder email.

    Only prepare reminders for overdue invoices.
    Do not send emails.

    Args:
        customer_id: Unique customer identifier, e.g. C001.

    Returns:
        Customer details, overdue invoice information and
        payment reminder eligibility. All amounts are in INR.
    """

    # Retrieve customer balance using Tool 2
    balance = get_customer_balance(customer_id)

    # Validate customer records
    if "message" in balance:
        return {
            "status": "no_records",
            "message": balance["message"]
        }

    # Check outstanding balance
    if balance["outstanding_balance"] <= 0:
        return {
            "status": "no_dues",
            "message": "Customer has no outstanding balance."
        }

    # Check overdue balance
    if balance["overdue_balance"] <= 0:
        return {
            "status": "not_overdue",
            "message": "Customer has no overdue payments."
        }

    # Retrieve overdue invoice details
    conn = get_connection()

    try:
        query = """
            SELECT
                email,
                invoice_id,
                invoice_date,
                due_date,
                invoice_amount AS invoice_amount,
                total_paid AS total_paid,
                outstanding_amount AS outstanding_amount,

                CAST(
                    JULIANDAY(DATE('now', 'localtime'))
                    - JULIANDAY(due_date)
                    AS INTEGER
                ) AS days_overdue

            FROM vw_invoice_summary

            WHERE customer_id = ?
            AND outstanding_amount > 0
            AND due_date < DATE('now', 'localtime')

            ORDER BY due_date ASC
        """

        rows = conn.execute(query, (customer_id,)).fetchall()

        if not rows:
            return {
                "status": "not_overdue",
                "message": "No overdue invoices found."
            }

        # Convert rows into dictionaries
        invoices = [dict(row) for row in rows]

        customer_email = invoices[0]["email"]

        for invoice in invoices:
            invoice.pop("email")

        #print(balance)
        # Return structured information
        return {
            "status": "ready_to_draft",
            "customer_id": customer_id,
            "customer_name": balance["customer_name"],
            "customer_email": customer_email,
            "currency": "INR",
            "total_outstanding": balance["outstanding_balance"],
            "total_overdue": balance["overdue_balance"],
            "overdue_invoice_count": len(invoices),
            "overdue_invoices": invoices
        }

    finally:
        conn.close()

if __name__ == "__main__":
    result = draft_payment_reminder('C001')
    print(json.dumps(result, indent=4))