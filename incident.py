class Incident:
    def __init__(self, incident_id, title, priority, status):
        self.incident_id = incident_id
        self.title = title
        self.priority = priority
        self.status = status

    def to_dict(self):
        return {
            "incident_id": self.incident_id,
            "title": self.title,
            "priority": self.priority,
            "status": self.status
        }
