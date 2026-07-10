import os
import sys
import time

devices_list = []
device_id_counter = 1 


#Boot Loading System 
def boot_system():
    clear_screen()
    print("=========================================")
    print("      LOADING CLASSROOM SYSTEM      ")
    print("=========================================")
    time.sleep(0.4)
    
    print("Connecting to core system modules...", end="")
    sys.stdout.flush()
    time.sleep(0.6)
    print(" OK!")

    print("Checking local memory resources...", end="")
    sys.stdout.flush()
    time.sleep(0.6)
    print(" OK!")
    
    print("Loading user interface components...", end="")
    sys.stdout.flush()
    for _ in range(5):
        time.sleep(0.2)
        print("■", end="")
        sys.stdout.flush()
    print(" 100%")
    
    time.sleep(0.5)
    print("\nSYSTEM READY. STARTING APPLICATION...")
    time.sleep(0.8)


# To clear and make the terminal clean
def clear_screen():
   if os.name == 'nt':
        os.system('cls')
   else:
        os.system('clear')

def loading_animation(message):
    print(message, end="")
    for _ in range(3):
        time.sleep(0.4)
        print(".", end="")
        sys.stdout.flush()
    print("\n")

# Add Device Function 
def add_device():
    global device_id_counter
    print("\n--- Adding a New Device ---")
    
    device_name = input("Enter device name: ").strip()
    device_room = input("Enter room/location: ").strip()
    
    if not device_name or not device_room:
        print("Error: Device name and room cannot be empty!")
        input("\nPress Enter to return to the main menu...")
        return  
    
    status = "Online"
    
   
    new_device = {
        "id": device_id_counter,
        "name": device_name,
        "room": device_room,
        "status": status
    }
    
    devices_list.append(new_device)
    device_id_counter += 1
    
    loading_animation("Saving device to memory")
    print(f"'{device_name}' has been added to {device_room} as {status}.")
    input("\nPress Enter to return to the main menu...")


#View devices function 
def view_devices():
    print("\n--- Device List ---")
    
    if not devices_list:
        print("No devices found in the database.")
        input("\nPress Enter to return to the main menu...")
        return
        
    for device in devices_list:
        device_id = device["id"]
        name = device["name"]
        room = device["room"]
        status = device["status"]
        
        print("ID:", device_id, "| Name:", name, "| Room:", room, "| Status:", status)

    input("\nPress Enter to return to the main menu...")


# update status on devices created 
def update_status():
    print("\n--- Update Device Status ---")
    
    device_name = input("Enter the name of the device to update: ").strip()
    
    if not device_name:
        print("Device name cannot be empty!")
        input("\nPress Enter to return to the main menu...")
        return
        
    found_device = None
    for device in devices_list:
        if device["name"].lower() == device_name.lower():
            found_device = device
            break
            
    if found_device is None:
        print(f"No device found with the name '{device_name}'.")
        input("\nPress Enter to return to the main menu...")
        return
        
    print("\nAvailable statuses: Online, Offline, Under maintenance")
    new_status = input("Enter new status: ").strip()
    
    if new_status not in ["Online", "Offline", "Under maintenance"]:
        print("Invalid status! You must enter 'Online', 'Offline', or 'Under maintenance'.")
        input("\nPress Enter to return to the main menu...")
        return
        
    found_device["status"] = new_status

    loading_animation("Updating status in memory")
    print(f"'{found_device['name']}' status has been updated to '{new_status}'.")
    input("\nPress Enter to return to the main menu...")

# Search Device Function 
def search_device():
    print("\n--- Search for a Device ---")
    
    search_name = input("Enter the device name to search: ").strip()
    
    if not search_name:
        print("Search query cannot be empty!")
        input("\nPress Enter to return to the main menu...")
        return
        
    for device in devices_list:
        if device["name"].lower() == search_name.lower():
            print("\nDevice Found:")
            print("ID:", device["id"], "| Name:", device["name"], "| Room:", device["room"], "| Status:", device["status"])
            input("\nPress Enter to return to the main menu...")
            return
            
    print(f"No device found with the name '{search_name}'.")
    input("\nPress Enter to return to the main menu...")


# Menu and Navigation
def menu_navigation():
    menu_lines = [
        "===================================",
        "===CLASSROOM MANAGER===",
        "===================================",
        "1. Add a new device",
        "2. Update device status",
        "3. View all devices",
        "4. Search for a device",
        "5. Exit",
        "==================================="
    ]
    
    for line in menu_lines:
        print(line)
        time.sleep(0.04)

def main():
    boot_system()
    
    while True:
        clear_screen()
        menu_navigation()
        choice = input("Select an option (1-5): ").strip()
        
        if choice == "1":
            clear_screen()
            print("\n[Option 1: Add a device]")
            add_device()
            
        elif choice == "2":
            clear_screen()
            print("\n[Option 2: Update status]")
            update_status()
            
        elif choice == "3":
            clear_screen()
            print("\n[Option 3: Device list]")
            view_devices()
            
        elif choice == "4":
            clear_screen()
            print("\n[Option 4: Search device]")
            search_device()
            
        elif choice == "5":
            print("\nExiting Classroom System!")
            sys.stdout.flush()
            for _ in range(5):
                time.sleep(0.2)
                print("■", end="")
                sys.stdout.flush()
            print("EXIT")
            break
            
        else:
            print("\nPlease enter a number between 1 and 5.")
            input("\nPress Enter to try again...")

if __name__ == "__main__":
    main()