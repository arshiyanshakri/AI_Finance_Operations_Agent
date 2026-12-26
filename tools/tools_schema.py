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

}

draft_payment_reminder = {
    
}