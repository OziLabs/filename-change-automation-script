import os
import json
import re

def process_and_clean_jsons(raw_dir="data/raw", cleaned_dir="data/cleaned"):
    # Checks the input directory exists
    if not os.path.exists(raw_dir):
        print(f"Error: Raw directory '{raw_dir}' not found.")
        return

    # Creates the cleaned folder if it doesn't exist
    if not os.path.exists(cleaned_dir):
        os.makedirs(cleaned_dir)
        print(f"Created directory: {cleaned_dir}")

    # Regex to find "SN: " followed by any other digits
    sn_pattern = r"SN: (\d+)"
    count = 0

    for filename in os.listdir(raw_dir):
        if filename.endswith(".json"):
            raw_path = os.path.join(raw_dir, filename)
            
            try:
                with open(raw_path, 'r') as f:
                    # Load the JSON and convert to string to search all fields
                    json_data = json.load(f)
                    content = json.dumps(json_data)
                    
                match = re.search(sn_pattern, content)
                
                if match:
                    # Extract digits and build new path
                    sn_value = match.group(1)
                    new_name = f"SN_{sn_value}.json"
                    cleaned_path = os.path.join(cleaned_dir, new_name)

                    # Check for collisions in the cleaned folder
                    if os.path.exists(cleaned_path):
                        print(f"Skipping {filename}: {new_name} already exists in cleaned folder.")
                    else:
                        # Copy to cleaned folder with the new name instead of renaming the original
                        with open(cleaned_path, 'w') as f:
                            json.dump(json_data, f, indent=4)
                        print(f"Cleaned & Copied: {filename} -> {new_name}")
                        count += 1
                else:
                    print(f"No SN found in {filename}")

            except Exception as e:
                print(f"Could not process {filename}: {e}")

    print("\nProcessing Complete!")
    print(f"Total files moved to cleaned folder: {count}")

if __name__ == "__main__":
    # paths
    process_and_clean_jsons(
        raw_dir="data/raw", 
        cleaned_dir="data/cleaned"
    )