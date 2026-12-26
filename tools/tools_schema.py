get_overdue_invoices = {
    "type": "function",
    "name": "get_overdue_invoices",
    "description": (
        "Retrieve all overdue invoices with unpaid balances."
    )
}

customer_balance_tool = {
    "type": "function",
    "name": "get_customer_balance",
    "description": (
        "Retrieves the outstanding, overdue and upcoming "
        "payment balances for a specific customer."
    ),
    "parameters": {
        "type": "object",
        "properties": {
            "customer_id": {
                "type": "string",
                "description": "Unique customer ID, e.g. C001"
            }
        },
        "required": ["customer_id"]
    }
}

summarize_outstanding_payments = {
    "type": "function",
    "name": "summarize_outstanding_payments",
    "description": (
        "Summarize outstanding payments across all customers."
    )
}

draft_payment_reminder_schema = {
    "name": "draft_payment_reminder",
    "description": (
        "Retrieve customer details and overdue invoice information "
        "to draft a professional payment reminder email for a "
        "specific customer. Use this tool when the user requests "
        "a payment reminder, overdue payment follow-up, or "
        "collection email. Returns customer information, overdue "
        "invoice IDs, due dates, outstanding amounts, days overdue "
        "and reminder eligibility. All monetary amounts are in INR. "
        "This tool does not send emails."
    ),
    "parameters": {
        "type": "object",
        "properties": {
            "customer_id": {
                "type": "string",
                "description": (
                    "Unique identifier of the customer for whom "
                    "the payment reminder needs to be drafted. "
                    "For example, C001 or C002."
                )
            }
        },
        "required": ["customer_id"]
    }
}