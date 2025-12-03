import os
import xml.etree.ElementTree as ET
from xml.dom import minidom

# Base directory
directory = r"C:\OpCon\Config"

def get_all_files(path):
    return [f for f in os.listdir(path) if os.path.isfile(os.path.join(path, f))]

def get_folders(path):
    return [f for f in os.listdir(path) if os.path.isdir(os.path.join(path, f))]

# list only files
# def get_filesonly(path):
#     return[f for f in os.listdir(path) if os.path.isfile(os.path.join(path, f))]

def update_xml(file_path):
    try:
        tree = ET.parse(file_path)
        root = tree.getroot()

        updated = False
        for event in root.findall(".//eventTracing/add"):
            old_level = event.get("level")
            event.set("level", "2")
            print(f"Updated level from {old_level} -> {event.get('level')}")
            updated = True

        if updated:
            # Convert to pretty XML
            xml_str = ET.tostring(root, encoding="utf-8")
            pretty_xml = minidom.parseString(xml_str).toprettyxml(indent="   ")

            with open(file_path, "w", encoding="utf-8") as f:
                f.write(pretty_xml)

            print(f"✅ XML file updated and saved: {file_path}")
        else:
            print(f"⚠️ No <add> nodes found inside <eventTracing> in {file_path}")

    except ET.ParseError as e:
        print(f"❌ Error parsing {file_path}: {e}")

# Main loop
folders = get_folders(directory)
print(f"No of Folders : {len(folders)}")

for folder in folders:
    folder_path = os.path.join(directory, folder)
    print(f"Checking folder: {folder_path}")

    if "OpCon.Diagnostics.Config.xml" in get_all_files(folder_path):
        file_path = os.path.join(folder_path, "OpCon.Diagnostics.Config.xml")
        update_xml(file_path)
    else:
        print("File not found")
