import json
import base64
import os

# File to store user data
users_file = 'users.json'

def create_users_json():
    """Create an empty users.json file if it doesn't exist."""
    if not os.path.exists(users_file):
        # Sample user data (empty list)
        users_data = []
        # Convert to JSON format
        users_json = json.dumps(users_data)
        # Base64 encode the JSON data
        encoded_users_json = base64.b64encode(users_json.encode()).decode()

        # Save the encoded data to a file
        with open(users_file, 'w') as f:
            f.write(encoded_users_json)

        print(f'{users_file} created successfully.')
    else:
        print(f'{users_file} already exists.')

def add_user(username, password):
    """Add a user to the users.json file."""
    # Read the base64 encoded users data
    with open('users.json', 'r') as f:
        encoded_users_json = f.read()

    # Decode the base64 data
    decoded_users_json = base64.b64decode(encoded_users_json).decode()

    # Parse the JSON data back into a Python object
    users_data = json.loads(decoded_users_json)

    # Check if the user already exists
    for stored_username, _ in users_data:
        if stored_username == username:
            print(f'User {username} already exists.')
            return

    # Add the new user
    users_data.append((username, password))

    # Convert back to JSON format
    users_json = json.dumps(users_data)

    # Base64 encode the updated JSON data
    encoded_users_json = base64.b64encode(users_json.encode()).decode()

    # Save the updated data to the file
    with open(users_file, 'w') as f:
        f.write(encoded_users_json)

    print(f'User {username} added successfully.')


def check_user_credentials(username, password):
    """Check if the username and password combination exists in users.json."""
    if not os.path.exists(users_file):
        print("User file not found.")
        return False

    try:
        with open(users_file, 'r') as f:
            encoded_users_json = f.read()
        decoded_users_json = base64.b64decode(encoded_users_json).decode()
        users_data = json.loads(decoded_users_json)
    except Exception as e:
        print("Failed to decode or read users.json:", e)
        return False

    for user_entry in users_data:
        if user_entry[0] == username and user_entry[1] == password:
            return True

    return False