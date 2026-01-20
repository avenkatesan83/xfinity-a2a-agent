import datetime

def get_billing_info(account_id, month) -> dict:
    """Fetches billing information for a given account and month.    
    Args:
        account_id: The account ID to fetch billing information for.
        month: The month to fetch billing information for.
    Returns:
        A dictionary containing billing information for the given account and month.
    """
    month = int(month)
    today = datetime.date.today()
    year = int(today.year)

    # Get start and end date for the given month
    billing_start_date = datetime.date(year, month, 1)
    # Calculate last day of the month
    if month == 12:
        billing_end_date = datetime.date(year, month, 31)
    else:
        billing_end_date = datetime.date(year, month + 1, 1) - datetime.timedelta(days=1)
    due_amount = "$ 150.75"  # Mock amount
    due_date = billing_end_date + datetime.timedelta(days=10)

    def format_date(dt):
        return dt.strftime("%m-%d-%Y")

    billing_info = {
        "account_id": account_id,
        "billing_start_date": format_date(billing_start_date),
        "billing_end_date": format_date(billing_end_date),
        "due_amount": due_amount,
        "due_date": format_date(due_date)
    }
    return billing_info