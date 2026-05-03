import json
import random
import string
import os

def generate_noise(length=500):
    """Generates a random string of text to serve as noise."""
    letters = string.ascii_letters + string.digits + " " + string.punctuation
    return ''.join(random.choice(letters) for _ in range(length))

def generate_serial():
    """Generates a random 8-digit serial number string."""
    digits = ''.join(random.choices(string.digits, k=8))
    return f"SN: {digits}"

def create_json_files(num_files=5, output_dir="data/raw"):
    # Creates the folder if it doesn't exist
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    for _ in range(num_files):
        # Generate unique content
        serial_number = generate_serial()
        data = {
            "metadata": generate_noise(100),
            "payload": f"{generate_noise(200)} {serial_number} {generate_noise(200)}",
            "system_logs": [generate_noise(50) for _ in range(3)],
            "checksum": generate_noise(32)
        }

        # Generate a random filename
        file_name = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10)) + ".json"
        file_path = os.path.join(output_dir, file_name)

        with open(file_path, 'w') as f:
            json.dump(data, f, indent=4)

    print(f"Successfully created {num_files} files in '{output_dir}'.")

if __name__ == "__main__":
    create_json_files(5)