def generate_incident_id(incidents):
    if not incidents:
        return 1
    return incidents[-1]["incident_id"] + 1
