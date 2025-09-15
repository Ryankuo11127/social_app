import json
import os

USERS_FILE = 'data/users.json'
PICTURES_FILE = 'data/pictures.json'

def load_data(file_path):
    if not os.path.exists(file_path):
        return {}
    with open(file_path, 'r') as f:
        return json.load(f)

def save_data(file_path, data):
    with open(file_path, 'w') as f:
        json.dump(data, f, indent=4)

def create_account(users):
    username = input("Enter a new username: ").strip()
    if username in users:
        print("Username already exists.")
        return None
    users[username] = {'pictures': []}
    print(f"Account '{username}' created.")
    return username

def login(users):
    username = input("Enter username: ").strip()
    if username in users:
        print(f"Welcome back, {username}!")
        return username
    else:
        print("User not found.")
        return None

def post_picture(username, users, pictures):
    filename = input("Enter the picture filename (e.g., 'dog.jpg'): ").strip()
    if filename in pictures:
        print("This picture has already been posted.")
        return
    pictures[filename] = {'owner': username, 'likes': 0}
    users[username]['pictures'].append(filename)
    print(f"Picture '{filename}' posted by {username}.")

def like_picture(pictures):
    filename = input("Enter the picture filename to like: ").strip()
    if filename in pictures:
        pictures[filename]['likes'] += 1
        print(f"You liked '{filename}'. Total likes: {pictures[filename]['likes']}")
    else:
        print("Picture not found.")

def view_my_pictures(username, users, pictures):
    print(f"\n{username}'s Pictures:")
    user_pics = users[username]['pictures']
    if not user_pics:
        print("You haven't posted any pictures yet.")
        return
    for pic in user_pics:
        print(f"- {pic} (Likes: {pictures[pic]['likes']})")

def main():
    os.makedirs('data', exist_ok=True)
    users = load_data(USERS_FILE)
    pictures = load_data(PICTURES_FILE)

    print("Welcome to the Mini Social App!")
    while True:
        print("\n1. Create Account\n2. Log In\n3. Exit")
        choice = input("Choose an option: ")
        if choice == '1':
            user = create_account(users)
        elif choice == '2':
            user = login(users)
        elif choice == '3':
            break
        else:
            print("Invalid choice.")
            continue

        if user:
            while True:
                print("\n1. Post Picture\n2. Like Picture\n3. View My Pictures\n4. Log Out")
                action = input("Choose an action: ")
                if action == '1':
                    post_picture(user, users, pictures)
                elif action == '2':
                    like_picture(pictures)
                elif action == '3':
                    view_my_pictures(user, users, pictures)
                elif action == '4':
                    print(f"Logging out {user}...")
                    break
                else:
                    print("Invalid action.")

        save_data(USERS_FILE, users)
        save_data(PICTURES_FILE, pictures)

if __name__ == "__main__":
    main()
