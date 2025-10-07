# agilescrumexample
# Agile Scrum Process Model - Simple Python Simulation
# Author: Dr. R. Renuga Devi (Example Project)

# Define Backlog (Product Owner)
product_backlog = [
    {"feature": "User Login", "status": "Backlog"},
    {"feature": "Dashboard", "status": "Backlog"},
    {"feature": "Report Generation", "status": "Backlog"},
    {"feature": "Notifications", "status": "Backlog"}
]

# Define Scrum Roles
product_owner = "Priya"
scrum_master = "Rahul"
development_team = ["Anita", "Kumar", "Vijay"]

# Function to display backlog
def show_backlog():
    print("\n📋 Product Backlog:")
    for i, item in enumerate(product_backlog, 1):
        print(f"{i}. {item['feature']} - {item['status']}")

# Function for Sprint Planning
def sprint_planning():
    print("\n🗓️ Sprint Planning Meeting")
    sprint_items = product_backlog[:2]  # Selecting first 2 items for sprint
    for item in sprint_items:
        item["status"] = "In Progress"
    print(f"Team {development_team} started Sprint 1 with {len(sprint_items)} tasks.")

# Function for Daily Scrum
def daily_scrum():
    print("\n📅 Daily Scrum Meeting:")
    print("Each team member shares updates and blockers:")
    for member in development_team:
        print(f"- {member} gives daily update ✅")

# Function for Sprint Review
def sprint_review():
    print("\n🔍 Sprint Review:")
    for item in product_backlog[:2]:
        item["status"] = "Done"
        print(f"✔️ {item['feature']} marked as Done.")
    print("Stakeholders reviewed and approved completed features.")

# Function for Sprint Retrospective
def sprint_retrospective():
    print("\n💬 Sprint Retrospective:")
    print("Team discussed what went well and what to improve next sprint.")

# --- Scrum Cycle Simulation ---
print("🚀 Agile Scrum Process Simulation Started")
print(f"👩‍💼 Product Owner: {product_owner}")
print(f"🧑‍💻 Scrum Master: {scrum_master}")
print(f"👥 Development Team: {', '.join(development_team)}")

show_backlog()
sprint_planning()
daily_scrum()
sprint_review()
sprint_retrospective()
show_backlog()

print("\n✅ Sprint 1 Completed Successfully!")
