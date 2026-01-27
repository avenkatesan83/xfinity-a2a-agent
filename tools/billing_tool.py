import datetime

def get_billing_info(account_id: str, month_input) -> dict:
    """
    Fetches billing information. 
    Strictly validates that the requested month is within the last 6 months.
    """
    today = datetime.date.today()
    target_month = today.month
    target_year = today.year

    # 1. Parse Input to get Year and Month
    month_str = str(month_input).strip().title()
    try:
        if "-" in month_str:
            parts = month_str.split("-")
            if len(parts[0]) == 4:
                target_year, target_month = int(parts[0]), int(parts[1])
            else:
                target_month, target_year = int(parts[0]), int(parts[1])
        elif any(char.isdigit() for char in month_str) and len(month_str) > 2:
            parsed_date = None
            for fmt in ("%B %Y", "%b %Y", "%m %Y", "%Y %m"):
                try:
                    parsed_date = datetime.datetime.strptime(month_str, fmt)
                    break
                except ValueError: continue
            if parsed_date:
                target_month, target_year = parsed_date.month, parsed_date.year
        else:
            # No year mentioned: Check if the month is in the future relative to today.
            # If it's January and user says "December", they likely mean last year.
            try:
                target_month = datetime.datetime.strptime(month_str, "%B").month
            except ValueError:
                target_month = datetime.datetime.strptime(month_str, "%b").month
            
            if target_month > today.month:
                target_year = today.year - 1  # Assume previous year
            else:
                target_year = today.year
    except Exception:
        target_month, target_year = today.month, today.year

    # 2. 6-Month Validation Logic
    requested_date = datetime.date(target_year, target_month, 1)
    
    # Calculate the first day of the month 6 months ago
    # A simple way: subtract 180 days and snap to the 1st
    cutoff_date = (today - datetime.timedelta(days=180)).replace(day=1)

    if requested_date < cutoff_date:
        return {
            "error": "OUT_OF_RANGE",
            "message": f"Requested date {requested_date.strftime('%B %Y')} is older than 6 months.",
            "cutoff_limit": cutoff_date.strftime("%B %Y")
        }
    
    if requested_date > today:
         return {
            "error": "FUTURE_DATE",
            "message": "Cannot retrieve billing for future months."
        }

    # 3. Calculate Billing Period Dates
    billing_start_date = requested_date
    if target_month == 12:
        billing_end_date = datetime.date(target_year, 12, 31)
    else:
        billing_end_date = datetime.date(target_year, target_month + 1, 1) - datetime.timedelta(days=1)
    
    return {
        "account_id": account_id,
        "status": "success",
        "resolved_period": billing_start_date.strftime("%B %Y"),
        "billing_start_date": billing_start_date.strftime("%m-%d-%Y"),
        "billing_end_date": billing_end_date.strftime("%m-%d-%Y"),
        "due_amount": "$150.75",
        "due_date": (billing_end_date + datetime.timedelta(days=10)).strftime("%m-%d-%Y")
    }