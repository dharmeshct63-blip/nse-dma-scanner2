def send_gmail_alert(scan_result: Dict) -> None:
    gmail_user = os.environ.get("GMAIL_USER", "").strip()
    gmail_pass = os.environ.get("GMAIL_APP_PASSWORD", "").replace(" ", "").strip()
    recipient = os.environ.get("ALERT_RECIPIENT", gmail_user).strip()

    if not gmail_user or not gmail_pass:
        print("GMAIL_USER or GMAIL_APP_PASSWORD not set; skipping email delivery.")
        return

    bo_count = len(scan_result.get("breakouts", []))
    form_count = len(scan_result.get("forming", []))
    trade_date = scan_result.get("trade_date", "N/A")

    msg = MIMEMultipart("alternative")
    msg["Subject"] = f"[50-200 DMA] {bo_count} Breakout Signals & {form_count} Forming ({trade_date})"
    msg["From"] = gmail_user
    msg["To"] = recipient
    msg.attach(MIMEText(build_html_report(scan_result), "html"))

    with smtplib.SMTP("smtp.gmail.com", 587, timeout=30) as server:
        server.ehlo()
        server.starttls()
        server.ehlo()
        server.login(gmail_user, gmail_pass)
        server.sendmail(gmail_user, [recipient], msg.as_string())
    print(f"Sent strategy alert to {recipient}.")
