# Disney IT Operations: Ride Status Monitor
# Goal: Identify "Offline" systems and alert the maintenance team.

# Data: A dictionary of rides and their current system status
ride_systems = {
    "Space Mountain": "Online",
    "Haunted Mansion": "Offline",
    "Pirates of the Caribbean": "Online",
    "TRON Lightcycle Run": "Offline"
}

print("--- 🎢 Disney Park Tech: Morning Systems Check ---")

# Logic: Loop through the rides to find "Offline" statuses
for ride, status in ride_systems.items():
    if status == "Offline":
        print(f"🚨 ALERT: {ride} system is DOWN. Sending ticket to Maintenance...")
    else:
        print(f"✅ {ride}: Operational.")

print("\n--- Systems Check Complete ---")
