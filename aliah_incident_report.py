def submit_report():
    print("\n=== SUBMIT NEW REPORT ===")

    reporter = input("Enter reporter name: ")
    incident = input("Enter incident type (lost id / room issue / lab equipment damage / bullying): ").lower()
    priority = input("Enter priority (low / medium / high): ").lower()
    description = input("Enter incident description: ")
    evidence = input("Is there evidence attached? (yes/no): ").lower()

    evidence_attached = evidence == "yes"

    if incident not in valid_incident:
        status = "Rejected"
    elif len(description.strip()) < 20:
        status = "Needs Revision"
    elif priority == "High" and evidence_attached:
        status = "for review"
    else:
        status = "On progress"


    report = {
        "ID" : len(report) + 1,
        "Reporter": reporter,
        "incident": incident,
        "Priority": priority,
        "description": description,
        "Evidence Attached": evidence_attached,
        "status": status
    }            

    report.append(report)
    print("Report submitted successfully.")
    print()