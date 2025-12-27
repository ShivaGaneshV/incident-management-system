from incident import Incident
from storage import load_incidents, save_incidents
from utils import generate_incident_id

def create_incident():
    incidents = load_incidents()

    title = input("Enter incident title: ")
    priority = input("Priority (Low / Medium / High): ")
    status = "Open"

    incident_id = generate_incident_id(incidents)
    incident = Incident(incident_id, title, priority, status)

    incidents.append(incident.to_dict())
    save_incidents(incidents)

    print("✅ Incident created successfully")

def view_incidents():
    incidents = load_incidents()

    if not incidents:
        print("No incidents found.")
        return

    print("\nID | Title | Priority | Status")
    print("-" * 40)

    for i in incidents:
        print(f"{i['incident_id']} | {i['title']} | {i['priority']} | {i['status']}")

def update_incident_status():
    incidents = load_incidents()

    incident_id = int(input("Enter incident ID: "))
    new_status = input("New status (Open / In Progress / Resolved): ")

    for i in incidents:
        if i["incident_id"] == incident_id:
            i["status"] = new_status
            save_incidents(incidents)
            print("✅ Incident updated")
            return

    print("❌ Incident not found")

def main():
    while True:
        print("\nIncident Management System")
        print("1. Create Incident")
        print("2. View Incidents")
        print("3. Update Incident Status")
        print("4. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            create_incident()
        elif choice == "2":
            view_incidents()
        elif choice == "3":
            update_incident_status()
        elif choice == "4":
            print("Exiting...")
            break
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()
