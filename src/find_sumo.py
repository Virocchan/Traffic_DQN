import os

print("🕵️‍♂️ Searching for SUMO inside your Applications folder...")
# Start looking inside the app we know exists
search_path = "/Applications/SUMO sumo-gui.app"

found = False
for root, dirs, files in os.walk(search_path):
    # We are looking for the folder that contains 'tools' and 'data'
    if "tools" in dirs and "data" in dirs:
        print("\n✅ FOUND IT!")
        print(f"Your SUMO_HOME path is: {root}")
        found = True
        break

if not found:
    print("\n❌ Could not find the internal folders. Trying broader search...")