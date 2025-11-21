import re
import os
import time
import platform
import json
import csv
from pathlib import Path
from datetime import datetime

print("[*] Checking Requirements Module")
if platform.system().startswith("Linux"):
    try:
        import requests
    except ImportError:
        os.system("python3 -m pip install requests -q -q -q")
        import requests
    try:
        import termcolor
    except ImportError:
        os.system("python3 -m pip install termcolor -q -q -q")
        import termcolor
    try:
        import colorama
        from colorama import Fore, Back, Style
    except ImportError:
        os.system("python3 -m pip install colorama -q -q -q")
        import colorama
        from colorama import Fore, Back, Style
    try:
        from pystyle import *
    except:
        os.system("python3 -m pip install pystyle -q -q -q")
        from pystyle import *
elif platform.system().startswith("Windows"):
    try:
        import requests
    except ImportError:
        os.system("python -m pip install requests -q -q -q")
        import requests
    try:
        import termcolor
    except ImportError:
        os.system("python -m pip install termcolor -q -q -q")
        import termcolor
    try:
        import colorama
        from colorama import Fore, Back, Style
    except ImportError:
        os.system("python -m pip install colorama -q -q -q")
        import colorama
        from colorama import Fore, Back, Style
    try:
        from pystyle import *
    except:
        os.system("python -m pip install pystyle -q -q -q")
        from pystyle import *

colorama.init()

banner = Center.XCenter(r"""
    ______    _ _      ____        _       _ _   
   |  ____|  | (_)    / __ \      | |     (_) |  
   | |__ ___| |___  _| |  | |_ __ | | ___  _| |_ 
   |  __/ _ \ | \ \/ / |  | | '_ \| |/ _ \| | __|
   | | |  __/ | |>  <| |__| | |_) | | (_) | | |_ 
   |_|  \___|_|_/_/\_\\____/| .__/|_|\___/|_|\__|
                            | |                   
                            |_|                   
        SMS BROADCAST TOOL - MULTI-PROVIDER
          Version 2.0 | By BlackjuicePlug
      D7 • Twilio • AfricasTalking • Nexmo
         Professional SMS Gateway Tool
""")

# Configuration files
CONFIG_FILE = "sms_config.json"
CONTACTS_FILE = "contacts.json"
TEMPLATES_FILE = "templates.json"
HISTORY_FILE = "sms_history.json"

# Default configuration structure
DEFAULT_CONFIG = {
    "d7": {"api_token": "", "originator": ""},
    "twilio": {"account_sid": "", "auth_token": "", "from_number": ""},
    "africastalking": {"username": "", "api_key": "", "from": ""},
    "nexmo": {"api_key": "", "api_secret": "", "from": ""}
}


def load_json_file(filename, default=None):
    """Load JSON file or create with default"""
    if os.path.exists(filename):
        with open(filename, 'r') as f:
            return json.load(f)
    else:
        default = default or {}
        with open(filename, 'w') as f:
            json.dump(default, f, indent=4)
        return default


def save_json_file(filename, data):
    """Save data to JSON file"""
    with open(filename, 'w') as f:
        json.dump(data, f, indent=4)


def load_config():
    return load_json_file(CONFIG_FILE, DEFAULT_CONFIG)


def save_config(config):
    save_json_file(CONFIG_FILE, config)


def calculate_sms_segments(message):
    """Calculate number of SMS segments"""
    length = len(message)
    # Check if message contains unicode/special characters
    has_unicode = any(ord(char) > 127 for char in message)
    
    if has_unicode:
        if length <= 70:
            return 1
        else:
            return (length // 67) + (1 if length % 67 else 0)
    else:
        if length <= 160:
            return 1
        else:
            return (length // 153) + (1 if length % 153 else 0)


def validate_phone_number(phone):
    """Validate phone number format"""
    # Remove spaces and dashes
    phone = phone.replace(" ", "").replace("-", "")
    # Check if starts with + and has 10-15 digits
    pattern = r'^\+\d{10,15}$'
    return bool(re.match(pattern, phone))


def add_to_history(provider, recipients, message, status, cost=0):
    """Add sent message to history"""
    history = load_json_file(HISTORY_FILE, [])
    
    # Fix: Ensure history is always a list
    if not isinstance(history, list):
        history = []
    
    entry = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "provider": provider,
        "recipients": recipients if isinstance(recipients, list) else [recipients],
        "recipient_count": len(recipients) if isinstance(recipients, list) else 1,
        "message": message,
        "segments": calculate_sms_segments(message),
        "status": status,
        "cost": cost
    }
    history.append(entry)
    # Keep only last 1000 records
    if len(history) > 1000:
        history = history[-1000:]
    save_json_file(HISTORY_FILE, history)


def check_internet():
    print(termcolor.colored("[*] Checking Internet Connection", 'cyan'))
    url = "https://www.google.com"
    timeout = 5
    try:
        request = requests.get(url, timeout=timeout)
        print(Fore.GREEN + "[*] Connected to the Internet")
        os.system('cls' if os.name == 'nt' else 'clear')
        print(Colorate.Vertical(Colors.green_to_yellow, banner, 2))
        return True
    except (requests.ConnectionError, requests.Timeout) as exception:
        print(Fore.RED + '[*] No Internet Connection....')
        return False


def send_d7_sms(phone_numbers, message, config):
    """Send SMS via D7 Networks"""
    api_token = config['d7']['api_token']
    originator = config['d7']['originator']
    
    if not api_token or not originator:
        print(Fore.RED + "[!] D7 API credentials not configured")
        return False
    
    # The direct API endpoint
    url = "https://api.d7networks.com/messages/v1/send"
    headers = {
        'Content-Type': 'application/json',
        'Accept': 'application/json',
        'Authorization': f'Bearer {api_token}'
    }
    
    payload = {
        "messages": [{
            "channel": "sms",
            "recipients": phone_numbers,
            "content": message,
            "msg_type": "text",
            "data_coding": "text"
        }],
        "message_globals": {
            "originator": originator,
            "report_url": "https://your-webhook.com/reports"
        }
    }
    
    print(Fore.CYAN + f"[*] Sending from: {originator}")
    print(Fore.YELLOW + f"[*] Recipient network: {phone_numbers[0][:4]}...")
    
    try:
        response = requests.post(url, json=payload, headers=headers)
        if response.status_code in [200, 201]:
            result = response.json()
            print(Fore.GREEN + f"[✔] Batch message sent to {len(phone_numbers)} recipients")
            print(Fore.CYAN + f"[*] API Response: {json.dumps(result, indent=2)}")
            
            # Check if response indicates sender ID replacement
            if 'data' in result:
                for msg in result.get('data', []):
                    if 'originator' in msg:
                        actual_sender = msg.get('originator', 'Unknown')
                        if actual_sender != originator:
                            print(Fore.RED + f"[!] WARNING: Sender ID was replaced!")
                            print(Fore.YELLOW + f"    Requested: {originator}")
                            print(Fore.YELLOW + f"    Actually sent as: {actual_sender}")
                            print(Fore.CYAN + "[*] Contact D7 support to enable dedicated sender ID route")
            
            add_to_history("D7 Networks", phone_numbers, message, "success")
            return len(phone_numbers)
        else:
            print(Fore.RED + f"[X] Failed to send: {response.status_code}")
            print(Fore.RED + f"[X] Response: {response.text}")
            add_to_history("D7 Networks", phone_numbers, message, "failed")
            return 0
    except Exception as e:
        print(Fore.RED + f"[X] Error: {str(e)}")
        add_to_history("D7 Networks", phone_numbers, message, "error")
        return 0


def send_twilio_sms(phone_numbers, message, config):
    """Send SMS via Twilio"""
    account_sid = config['twilio']['account_sid']
    auth_token = config['twilio']['auth_token']
    from_number = config['twilio']['from_number']
    
    if not account_sid or not auth_token or not from_number:
        print(Fore.RED + "[!] Twilio API credentials not configured")
        return False
    
    url = f"https://api.twilio.com/2010-04-01/Accounts/{account_sid}/Messages.json"
    
    success_count = 0
    for phone in phone_numbers:
        payload = {'From': from_number, 'To': phone, 'Body': message}
        
        try:
            response = requests.post(url, data=payload, auth=(account_sid, auth_token))
            if response.status_code in [200, 201]:
                print(Fore.GREEN + f"[✔] Message sent to {phone}")
                success_count += 1
            else:
                print(Fore.RED + f"[X] Failed to send to {phone}")
        except Exception as e:
            print(Fore.RED + f"[X] Error sending to {phone}: {str(e)}")
        time.sleep(0.5)
    
    status = "success" if success_count > 0 else "failed"
    add_to_history("Twilio", phone_numbers, message, status)
    return success_count


def send_africastalking_sms(phone_numbers, message, config):
    """Send SMS via Africa's Talking"""
    username = config['africastalking']['username']
    api_key = config['africastalking']['api_key']
    sender = config['africastalking']['from']
    
    if not username or not api_key or not sender:
        print(Fore.RED + "[!] Africa's Talking API credentials not configured")
        return False
    
    url = "https://api.africastalking.com/version1/messaging"
    headers = {
        "apiKey": api_key,
        "Content-Type": "application/x-www-form-urlencoded",
        "Accept": "application/json"
    }
    
    recipients = ",".join(phone_numbers)
    payload = {'username': username, 'to': recipients, 'message': message, 'from': sender}
    
    try:
        response = requests.post(url, data=payload, headers=headers)
        if response.status_code == 201:
            print(Fore.GREEN + f"[✔] Batch message sent successfully")
            add_to_history("Africa's Talking", phone_numbers, message, "success")
            return len(phone_numbers)
        else:
            print(Fore.RED + f"[X] Failed to send")
            add_to_history("Africa's Talking", phone_numbers, message, "failed")
            return 0
    except Exception as e:
        print(Fore.RED + f"[X] Error: {str(e)}")
        add_to_history("Africa's Talking", phone_numbers, message, "error")
        return 0


def send_nexmo_sms(phone_numbers, message, config):
    """Send SMS via Nexmo (Vonage)"""
    api_key = config['nexmo']['api_key']
    api_secret = config['nexmo']['api_secret']
    from_number = config['nexmo']['from']
    
    if not api_key or not api_secret or not from_number:
        print(Fore.RED + "[!] Nexmo API credentials not configured")
        return False
    
    url = "https://rest.nexmo.com/sms/json"
    
    success_count = 0
    for phone in phone_numbers:
        payload = {'api_key': api_key, 'api_secret': api_secret, 'from': from_number, 'to': phone, 'text': message}
        
        try:
            response = requests.post(url, data=payload)
            result = response.json()
            if result['messages'][0]['status'] == '0':
                print(Fore.GREEN + f"[✔] Message sent to {phone}")
                success_count += 1
            else:
                print(Fore.RED + f"[X] Failed to send to {phone}")
        except Exception as e:
            print(Fore.RED + f"[X] Error sending to {phone}: {str(e)}")
        time.sleep(0.5)
    
    status = "success" if success_count > 0 else "failed"
    add_to_history("Nexmo", phone_numbers, message, status)
    return success_count


# ============ CONTACT MANAGEMENT ============

def manage_contacts():
    """Contact management system"""
    os.system('cls' if os.name == 'nt' else 'clear')
    print(Colorate.Vertical(Colors.green_to_yellow, banner, 2))
    
    contacts = load_json_file(CONTACTS_FILE, {"groups": {}})
    
    print(termcolor.colored("\n[*] Contact Management", 'cyan'))
    print(termcolor.colored("""
    1. View All Contacts
    2. Add Single Contact
    3. Create Contact Group
    4. Add Contact to Group
    5. Import from CSV
    6. Export to CSV
    7. Delete Contact
    8. Back to Main Menu
    """, 'yellow'))
    
    choice = input(termcolor.colored("Choose Option: ", 'cyan'))
    
    if choice == "1":
        view_contacts(contacts)
    elif choice == "2":
        add_single_contact(contacts)
    elif choice == "3":
        create_group(contacts)
    elif choice == "4":
        add_to_group(contacts)
    elif choice == "5":
        import_csv_contacts(contacts)
    elif choice == "6":
        export_csv_contacts(contacts)
    elif choice == "7":
        delete_contact(contacts)


def view_contacts(contacts):
    """View all contacts"""
    print(Fore.CYAN + "\n[*] All Contacts:")
    if not contacts.get("groups"):
        print(Fore.YELLOW + "No contacts found")
    else:
        for group_name, group_data in contacts["groups"].items():
            print(Fore.GREEN + f"\n📁 Group: {group_name}")
            for contact in group_data.get("contacts", []):
                print(Fore.WHITE + f"  - {contact['name']}: {contact['phone']}")
    input("\nPress Enter to continue...")


def add_single_contact(contacts):
    """Add single contact"""
    name = input(Fore.GREEN + "Enter contact name: ")
    phone = input(Fore.GREEN + "Enter phone number (with country code): ")
    
    if not validate_phone_number(phone):
        print(Fore.RED + "[!] Invalid phone number format")
        input("Press Enter to continue...")
        return
    
    group = input(Fore.GREEN + "Enter group name (or press Enter for 'Default'): ") or "Default"
    
    if group not in contacts["groups"]:
        contacts["groups"][group] = {"contacts": []}
    
    contacts["groups"][group]["contacts"].append({"name": name, "phone": phone})
    save_json_file(CONTACTS_FILE, contacts)
    print(Fore.GREEN + f"[✔] Contact '{name}' added to group '{group}'")
    input("Press Enter to continue...")


def create_group(contacts):
    """Create new contact group"""
    group_name = input(Fore.GREEN + "Enter new group name: ")
    if group_name in contacts["groups"]:
        print(Fore.RED + "[!] Group already exists")
    else:
        contacts["groups"][group_name] = {"contacts": []}
        save_json_file(CONTACTS_FILE, contacts)
        print(Fore.GREEN + f"[✔] Group '{group_name}' created")
    input("Press Enter to continue...")


def add_to_group(contacts):
    """Add contact to existing group"""
    if not contacts.get("groups"):
        print(Fore.RED + "[!] No groups exist. Create a group first.")
        input("Press Enter to continue...")
        return
    
    print(Fore.CYAN + "\nAvailable groups:")
    for idx, group in enumerate(contacts["groups"].keys(), 1):
        print(f"{idx}. {group}")
    
    group_choice = input(Fore.GREEN + "Select group number: ")
    try:
        group_name = list(contacts["groups"].keys())[int(group_choice) - 1]
        add_single_contact(contacts)
    except:
        print(Fore.RED + "[!] Invalid selection")
        input("Press Enter to continue...")


def import_csv_contacts(contacts):
    """Import contacts from CSV file"""
    csv_file = input(Fore.GREEN + "Enter CSV filename (e.g., contacts.csv): ")
    
    if not os.path.exists(csv_file):
        print(Fore.RED + f"[!] File '{csv_file}' not found")
        input("Press Enter to continue...")
        return
    
    group = input(Fore.GREEN + "Enter group name for these contacts: ") or "Imported"
    
    if group not in contacts["groups"]:
        contacts["groups"][group] = {"contacts": []}
    
    try:
        with open(csv_file, 'r') as f:
            reader = csv.DictReader(f)
            count = 0
            for row in reader:
                name = row.get('name', row.get('Name', 'Unknown'))
                phone = row.get('phone', row.get('Phone', ''))
                
                if validate_phone_number(phone):
                    contacts["groups"][group]["contacts"].append({"name": name, "phone": phone})
                    count += 1
                else:
                    print(Fore.YELLOW + f"[!] Skipped invalid number: {phone}")
        
        save_json_file(CONTACTS_FILE, contacts)
        print(Fore.GREEN + f"[✔] Imported {count} contacts to group '{group}'")
    except Exception as e:
        print(Fore.RED + f"[X] Error importing: {str(e)}")
    
    input("Press Enter to continue...")


def export_csv_contacts(contacts):
    """Export contacts to CSV"""
    filename = input(Fore.GREEN + "Enter output filename (e.g., export.csv): ")
    
    try:
        with open(filename, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['Name', 'Phone', 'Group'])
            
            for group_name, group_data in contacts.get("groups", {}).items():
                for contact in group_data.get("contacts", []):
                    writer.writerow([contact['name'], contact['phone'], group_name])
        
        print(Fore.GREEN + f"[✔] Contacts exported to '{filename}'")
    except Exception as e:
        print(Fore.RED + f"[X] Error exporting: {str(e)}")
    
    input("Press Enter to continue...")


def delete_contact(contacts):
    """Delete a contact"""
    phone = input(Fore.RED + "Enter phone number to delete: ")
    
    deleted = False
    for group_name, group_data in contacts.get("groups", {}).items():
        for contact in group_data.get("contacts", []):
            if contact['phone'] == phone:
                group_data["contacts"].remove(contact)
                deleted = True
                print(Fore.GREEN + f"[✔] Deleted {contact['name']} from {group_name}")
                break
        if deleted:
            break
    
    if deleted:
        save_json_file(CONTACTS_FILE, contacts)
    else:
        print(Fore.RED + "[!] Contact not found")
    
    input("Press Enter to continue...")


# ============ MESSAGE TEMPLATES ============

def manage_templates():
    """Template management system"""
    os.system('cls' if os.name == 'nt' else 'clear')
    print(Colorate.Vertical(Colors.green_to_yellow, banner, 2))
    
    templates = load_json_file(TEMPLATES_FILE, {"templates": []})
    
    print(termcolor.colored("\n[*] Message Templates", 'cyan'))
    print(termcolor.colored("""
    1. View All Templates
    2. Create New Template
    3. Use Template
    4. Delete Template
    5. Back to Main Menu
    """, 'yellow'))
    
    choice = input(termcolor.colored("Choose Option: ", 'cyan'))
    
    if choice == "1":
        view_templates(templates)
    elif choice == "2":
        create_template(templates)
    elif choice == "3":
        return use_template(templates)
    elif choice == "4":
        delete_template(templates)
    
    return None


def view_templates(templates):
    """View all templates"""
    print(Fore.CYAN + "\n[*] Saved Templates:")
    if not templates.get("templates"):
        print(Fore.YELLOW + "No templates found")
    else:
        for idx, template in enumerate(templates["templates"], 1):
            print(Fore.GREEN + f"\n{idx}. {template['name']}")
            print(Fore.WHITE + f"   Category: {template['category']}")
            print(Fore.CYAN + f"   Message: {template['message'][:100]}...")
    input("\nPress Enter to continue...")


def create_template(templates):
    """Create new template"""
    name = input(Fore.GREEN + "Template name: ")
    category = input(Fore.GREEN + "Category (Marketing/Alert/OTP/Other): ") or "Other"
    message = input(Fore.BLUE + "Message content: ")
    
    template = {
        "name": name,
        "category": category,
        "message": message,
        "created": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    
    templates["templates"].append(template)
    save_json_file(TEMPLATES_FILE, templates)
    print(Fore.GREEN + f"[✔] Template '{name}' saved")
    input("Press Enter to continue...")


def use_template(templates):
    """Select and use a template"""
    if not templates.get("templates"):
        print(Fore.RED + "[!] No templates available")
        input("Press Enter to continue...")
        return None
    
    print(Fore.CYAN + "\n[*] Select Template:")
    for idx, template in enumerate(templates["templates"], 1):
        print(f"{idx}. {template['name']} ({template['category']})")
    
    try:
        choice = int(input(Fore.GREEN + "Choose template number: "))
        selected = templates["templates"][choice - 1]
        print(Fore.CYAN + f"\nTemplate Message:\n{selected['message']}")
        return selected['message']
    except:
        print(Fore.RED + "[!] Invalid selection")
        return None


def delete_template(templates):
    """Delete a template"""
    if not templates.get("templates"):
        print(Fore.RED + "[!] No templates to delete")
        input("Press Enter to continue...")
        return
    
    view_templates(templates)
    try:
        idx = int(input(Fore.RED + "\nEnter template number to delete: "))
        deleted = templates["templates"].pop(idx - 1)
        save_json_file(TEMPLATES_FILE, templates)
        print(Fore.GREEN + f"[✔] Deleted template '{deleted['name']}'")
    except:
        print(Fore.RED + "[!] Invalid selection")
    input("Press Enter to continue...")


# ============ HISTORY & ANALYTICS ============

def view_history():
    """View message history and statistics"""
    os.system('cls' if os.name == 'nt' else 'clear')
    print(Colorate.Vertical(Colors.green_to_yellow, banner, 2))
    
    history = load_json_file(HISTORY_FILE, [])
    
    # Fix: Ensure history is always a list
    if not isinstance(history, list):
        history = []
        save_json_file(HISTORY_FILE, history)
    
    if not history:
        print(Fore.YELLOW + "\n[*] No message history found")
        input("Press Enter to continue...")
        return
    
    print(termcolor.colored("\n[*] Message History & Analytics", 'cyan'))
    print(termcolor.colored("""
    1. Recent Messages (Last 20)
    2. Statistics Summary
    3. Filter by Provider
    4. Filter by Date
    5. Export History to CSV
    6. Clear History
    7. Back to Main Menu
    """, 'yellow'))
    
    choice = input(termcolor.colored("Choose Option: ", 'cyan'))
    
    if choice == "1":
        show_recent_messages(history)
    elif choice == "2":
        show_statistics(history)
    elif choice == "3":
        filter_by_provider(history)
    elif choice == "4":
        filter_by_date(history)
    elif choice == "5":
        export_history(history)
    elif choice == "6":
        clear_history()


def show_recent_messages(history):
    """Show last 20 messages"""
    print(Fore.CYAN + "\n[*] Recent Messages:")
    for entry in history[-20:]:
        status_color = Fore.GREEN if entry['status'] == 'success' else Fore.RED
        print(f"\n{Fore.YELLOW}{entry['timestamp']}")
        print(f"{Fore.WHITE}Provider: {entry['provider']}")
        print(f"Recipients: {entry['recipient_count']}")
        print(f"Segments: {entry['segments']}")
        print(f"{status_color}Status: {entry['status']}")
        print(f"{Fore.CYAN}Message: {entry['message'][:50]}...")
    input("\nPress Enter to continue...")


def show_statistics(history):
    """Show overall statistics"""
    total_messages = len(history)
    successful = sum(1 for h in history if h['status'] == 'success')
    failed = sum(1 for h in history if h['status'] != 'success')
    total_recipients = sum(h['recipient_count'] for h in history)
    total_segments = sum(h['segments'] * h['recipient_count'] for h in history)
    
    providers = {}
    for h in history:
        providers[h['provider']] = providers.get(h['provider'], 0) + 1
    
    print(Fore.CYAN + "\n[*] Statistics Summary:")
    print(Fore.GREEN + f"Total Campaigns: {total_messages}")
    print(Fore.GREEN + f"Successful: {successful}")
    print(Fore.RED + f"Failed: {failed}")
    print(Fore.YELLOW + f"Total Recipients: {total_recipients}")
    print(Fore.YELLOW + f"Total SMS Segments: {total_segments}")
    print(Fore.CYAN + f"Success Rate: {(successful/total_messages*100):.1f}%")
    
    print(Fore.CYAN + "\n[*] By Provider:")
    for provider, count in providers.items():
        print(Fore.WHITE + f"{provider}: {count} campaigns")
    
    input("\nPress Enter to continue...")


def filter_by_provider(history):
    """Filter history by provider"""
    provider = input(Fore.GREEN + "Enter provider name: ")
    filtered = [h for h in history if provider.lower() in h['provider'].lower()]
    
    if filtered:
        show_recent_messages(filtered)
    else:
        print(Fore.RED + "[!] No messages found for this provider")
        input("Press Enter to continue...")


def filter_by_date(history):
    """Filter history by date"""
    date = input(Fore.GREEN + "Enter date (YYYY-MM-DD): ")
    filtered = [h for h in history if h['timestamp'].startswith(date)]
    
    if filtered:
        show_recent_messages(filtered)
    else:
        print(Fore.RED + "[!] No messages found for this date")
        input("Press Enter to continue...")


def export_history(history):
    """Export history to CSV"""
    filename = f"sms_history_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
    
    try:
        with open(filename, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['Timestamp', 'Provider', 'Recipients', 'Message', 'Segments', 'Status'])
            
            for entry in history:
                writer.writerow([
                    entry['timestamp'],
                    entry['provider'],
                    entry['recipient_count'],
                    entry['message'],
                    entry['segments'],
                    entry['status']
                ])
        
        print(Fore.GREEN + f"[✔] History exported to '{filename}'")
    except Exception as e:
        print(Fore.RED + f"[X] Error exporting: {str(e)}")
    
    input("Press Enter to continue...")


def clear_history():
    """Clear message history"""
    confirm = input(Fore.RED + "Are you sure you want to clear all history? (yes/no): ")
    if confirm.lower() == 'yes':
        save_json_file(HISTORY_FILE, [])
        print(Fore.GREEN + "[✔] History cleared")
    else:
        print(Fore.YELLOW + "[*] Cancelled")
    input("Press Enter to continue...")


# ============ MAIN FUNCTIONS ============

def configure_api():
    """Configure API credentials"""
    config = load_config()
    os.system('cls' if os.name == 'nt' else 'clear')
    print(Colorate.Vertical(Colors.green_to_yellow, banner, 2))
    print(termcolor.colored("\n[*] API Configuration", 'cyan'))
    print(termcolor.colored("""
    1. Configure D7 Networks
    2. Configure Twilio
    3. Configure Africa's Talking
    4. Configure Nexmo (Vonage)
    5. View Current Configuration
    6. Back to Main Menu
    """, 'yellow'))
    
    choice = input(termcolor.colored("Choose Provider: ", 'cyan'))
    
    if choice == "1":
        print(Fore.CYAN + "\n[*] Configuring D7 Networks")
        print(Fore.YELLOW + "\n📋 SENDER ID GUIDELINES:")
        print(Fore.WHITE + "- Alphanumeric: 3-11 characters (letters/numbers only)")
        print(Fore.WHITE + "- Numeric: Use a dedicated phone number")
        print(Fore.YELLOW + "\n⚠️  NAMIBIA SPECIFIC:")
        print(Fore.RED + "- Some Namibian networks don't support alphanumeric sender IDs")
        print(Fore.RED + "- If alphanumeric doesn't work, use a numeric sender")
        print(Fore.GREEN + "- Recommended: Use a phone number (e.g., +264811234567)")
        print(Fore.YELLOW + "\nExamples:")
        print(Fore.WHITE + "  Alphanumeric: BlackJuice, MyShop, FelixSploit")
        print(Fore.WHITE + "  Numeric: +264811234567, +264812345678\n")
        
        config['d7']['api_token'] = input("Enter API Token: ")
        originator = input("Enter Originator/Sender ID: ")
        
        # Check if numeric
        if originator.startswith('+'):
            print(Fore.GREEN + f"[✔] Using numeric sender: {originator}")
            print(Fore.CYAN + "[*] This will display as the phone number on recipient's device")
        else:
            print(Fore.YELLOW + f"[!] Using alphanumeric sender: {originator}")
            print(Fore.RED + "[!] Note: May not work on all Namibian networks")
            print(Fore.CYAN + "[*] If messages show random numbers, switch to numeric sender")
        
        config['d7']['originator'] = originator
        
        if not config['d7']['originator']:
            print(Fore.RED + "[!] Warning: Originator cannot be empty!")
            print(Fore.YELLOW + "[*] Please set a sender ID")
        
        save_config(config)
        print(Fore.GREEN + "\n[✔] D7 Configuration saved")
    
    elif choice == "2":
        print(Fore.CYAN + "\n[*] Configuring Twilio")
        config['twilio']['account_sid'] = input("Enter Account SID: ")
        config['twilio']['auth_token'] = input("Enter Auth Token: ")
        config['twilio']['from_number'] = input("Enter From Number (with country code): ")
        save_config(config)
        print(Fore.GREEN + "[✔] Twilio Configuration saved")
    
    elif choice == "3":
        print(Fore.CYAN + "\n[*] Configuring Africa's Talking")
        config['africastalking']['username'] = input("Enter Username: ")
        config['africastalking']['api_key'] = input("Enter API Key: ")
        config['africastalking']['from'] = input("Enter Sender ID: ")
        save_config(config)
        print(Fore.GREEN + "[✔] Africa's Talking Configuration saved")
    
    elif choice == "4":
        print(Fore.CYAN + "\n[*] Configuring Nexmo")
        config['nexmo']['api_key'] = input("Enter API Key: ")
        config['nexmo']['api_secret'] = input("Enter API Secret: ")
        config['nexmo']['from'] = input("Enter From Number/Name: ")
        save_config(config)
        print(Fore.GREEN + "[✔] Nexmo Configuration saved")
    
    elif choice == "5":
        print(Fore.CYAN + "\n[*] Current Configuration:")
        print(json.dumps(config, indent=4))
    
    input("\nPress Enter to continue...")


def single_sms():
    """Send SMS to a single recipient"""
    config = load_config()
    os.system('cls' if os.name == 'nt' else 'clear')
    print(Colorate.Vertical(Colors.green_to_yellow, banner, 2))
    
    print(termcolor.colored("\n[*] Single SMS Send", 'cyan'))
    print(termcolor.colored("""
    Select Provider:
    1. D7 Networks
    2. Twilio
    3. Africa's Talking
    4. Nexmo (Vonage)
    """, 'yellow'))
    
    provider = input(termcolor.colored("Choose Provider: ", 'cyan'))
    
    print(Fore.CYAN + "\n[*] Enter phone number")
    print(Fore.YELLOW + "Example: +2637123456789")
    phone_number = input(Fore.GREEN + "Phone Number: ").strip()
    
    if not validate_phone_number(phone_number):
        print(Fore.RED + "[!] Invalid phone number format. Must start with + and country code")
        input("Press Enter to continue...")
        return
    
    # Option to use template
    use_temp = input(Fore.CYAN + "\nUse a template? (y/n): ").lower()
    if use_temp == 'y':
        message = manage_templates()
        if not message:
            message = input(Fore.BLUE + "\n[*] Enter Your Message: ")
    else:
        message = input(Fore.BLUE + "\n[*] Enter Your Message: ")
    
    # Show message info
    segments = calculate_sms_segments(message)
    has_unicode = any(ord(char) > 127 for char in message)
    
    print(Fore.CYAN + f"\n[*] Message Info:")
    print(Fore.YELLOW + f"Characters: {len(message)}")
    print(Fore.YELLOW + f"SMS Segments: {segments}")
    if has_unicode:
        print(Fore.YELLOW + "[!] Contains unicode/special characters (70 chars per segment)")
    
    confirm = input(Fore.GREEN + "\nSend message? (y/n): ")
    if confirm.lower() != 'y':
        print(Fore.YELLOW + "[*] Cancelled")
        input("Press Enter to continue...")
        return
    
    print(Fore.YELLOW + f"\n[*] Sending message to {phone_number}...")
    time.sleep(1)
    
    phone_numbers = [phone_number]
    
    if provider == "1":
        success = send_d7_sms(phone_numbers, message, config)
    elif provider == "2":
        success = send_twilio_sms(phone_numbers, message, config)
    elif provider == "3":
        success = send_africastalking_sms(phone_numbers, message, config)
    elif provider == "4":
        success = send_nexmo_sms(phone_numbers, message, config)
    else:
        print(Fore.RED + "[!] Invalid provider selection")
        input("Press Enter to continue...")
        return
    
    if success:
        print(Fore.GREEN + f"\n[✔] Message sent successfully to {phone_number}")
    else:
        print(Fore.RED + "\n[X] Failed to send message")
    
    input("\nPress Enter to continue...")


def broadcast_sms():
    """Send SMS to multiple recipients"""
    config = load_config()
    os.system('cls' if os.name == 'nt' else 'clear')
    print(Colorate.Vertical(Colors.green_to_yellow, banner, 2))
    
    print(termcolor.colored("\n[*] SMS Broadcast", 'cyan'))
    print(termcolor.colored("""
    Select Recipient Source:
    1. Enter numbers manually
    2. Use contact group
    
    Then select provider:
    3. D7 Networks
    4. Twilio
    5. Africa's Talking
    6. Nexmo (Vonage)
    """, 'yellow'))
    
    source = input(termcolor.colored("Choose source (1 or 2): ", 'cyan'))
    
    phone_numbers = []
    
    if source == "1":
        print(Fore.CYAN + "\n[*] Enter phone numbers (comma-separated)")
        print(Fore.YELLOW + "Example: +2637123456789,+2637987654321")
        numbers_input = input(Fore.GREEN + "Phone Numbers: ")
        phone_numbers = [num.strip() for num in numbers_input.split(',')]
    
    elif source == "2":
        contacts = load_json_file(CONTACTS_FILE, {"groups": {}})
        if not contacts.get("groups"):
            print(Fore.RED + "[!] No contact groups found")
            input("Press Enter to continue...")
            return
        
        print(Fore.CYAN + "\n[*] Available Groups:")
        groups = list(contacts["groups"].keys())
        for idx, group in enumerate(groups, 1):
            count = len(contacts["groups"][group].get("contacts", []))
            print(f"{idx}. {group} ({count} contacts)")
        
        try:
            group_idx = int(input(Fore.GREEN + "Select group: ")) - 1
            selected_group = groups[group_idx]
            phone_numbers = [c['phone'] for c in contacts["groups"][selected_group]["contacts"]]
            print(Fore.GREEN + f"[✔] Loaded {len(phone_numbers)} contacts from '{selected_group}'")
        except:
            print(Fore.RED + "[!] Invalid selection")
            input("Press Enter to continue...")
            return
    else:
        print(Fore.RED + "[!] Invalid choice")
        input("Press Enter to continue...")
        return
    
    # Validate all numbers
    invalid_numbers = [num for num in phone_numbers if not validate_phone_number(num)]
    if invalid_numbers:
        print(Fore.RED + f"[!] Found {len(invalid_numbers)} invalid numbers:")
        for num in invalid_numbers:
            print(Fore.YELLOW + f"  - {num}")
        remove = input(Fore.CYAN + "Remove invalid numbers and continue? (y/n): ")
        if remove.lower() == 'y':
            phone_numbers = [num for num in phone_numbers if validate_phone_number(num)]
        else:
            input("Press Enter to continue...")
            return
    
    if not phone_numbers:
        print(Fore.RED + "[!] No valid phone numbers")
        input("Press Enter to continue...")
        return
    
    print(termcolor.colored("\n[*] Select Provider:", 'cyan'))
    print(termcolor.colored("""
    1. D7 Networks
    2. Twilio
    3. Africa's Talking
    4. Nexmo (Vonage)
    """, 'yellow'))
    
    provider = input(termcolor.colored("Choose Provider: ", 'cyan'))
    
    # Option to use template
    use_temp = input(Fore.CYAN + "\nUse a template? (y/n): ").lower()
    if use_temp == 'y':
        message = manage_templates()
        if not message:
            message = input(Fore.BLUE + "\n[*] Enter Your Message: ")
    else:
        message = input(Fore.BLUE + "\n[*] Enter Your Message: ")
    
    # Show message info
    segments = calculate_sms_segments(message)
    has_unicode = any(ord(char) > 127 for char in message)
    total_segments = segments * len(phone_numbers)
    
    print(Fore.CYAN + f"\n[*] Broadcast Summary:")
    print(Fore.YELLOW + f"Recipients: {len(phone_numbers)}")
    print(Fore.YELLOW + f"Message Length: {len(message)} characters")
    print(Fore.YELLOW + f"Segments per message: {segments}")
    print(Fore.YELLOW + f"Total SMS segments: {total_segments}")
    if has_unicode:
        print(Fore.YELLOW + "[!] Contains unicode/special characters")
    
    confirm = input(Fore.GREEN + "\nProceed with broadcast? (y/n): ")
    if confirm.lower() != 'y':
        print(Fore.YELLOW + "[*] Cancelled")
        input("Press Enter to continue...")
        return
    
    print(Fore.YELLOW + f"\n[*] Sending message to {len(phone_numbers)} recipients...")
    time.sleep(1)
    
    if provider == "1":
        success = send_d7_sms(phone_numbers, message, config)
    elif provider == "2":
        success = send_twilio_sms(phone_numbers, message, config)
    elif provider == "3":
        success = send_africastalking_sms(phone_numbers, message, config)
    elif provider == "4":
        success = send_nexmo_sms(phone_numbers, message, config)
    else:
        print(Fore.RED + "[!] Invalid provider selection")
        input("Press Enter to continue...")
        return
    
    if success:
        print(Fore.GREEN + f"\n[✔] Successfully sent {success} messages")
    else:
        print(Fore.RED + "\n[X] Failed to send messages")
    
    input("\nPress Enter to continue...")


def usage():
    """Usage guide"""
    os.system('cls' if os.name == 'nt' else 'clear')
    print(Colorate.Vertical(Colors.green_to_yellow, banner, 2))
    print(termcolor.colored('''
    USAGE GUIDE
    ===========
    
    1. Configure your API credentials first (Option 1)
    2. Phone numbers must include country code (e.g., +263712345678)
    3. For broadcast, separate numbers with commas OR use contact groups
    4. Use templates to save frequently used messages
    5. Check message history for delivery tracking
    
    PHONE NUMBER FORMAT:
    ✓ Correct: +263712345678
    ✗ Wrong: 0712345678 (missing country code)
    ✗ Wrong: 263712345678 (missing + sign)
    
    SMS SEGMENTS:
    - Standard SMS: 160 characters per segment
    - Unicode/Emoji: 70 characters per segment
    - Messages split into multiple segments automatically
    
    FEATURES:
    📞 Single & Broadcast SMS
    📋 Contact Management with Groups
    📝 Message Templates
    📊 History & Analytics
    💾 CSV Import/Export
    
    SUPPORTED PROVIDERS:
    - D7 Networks: Global SMS delivery
    - Twilio: Global SMS/Voice platform
    - Africa's Talking: African markets specialist
    - Nexmo (Vonage): Global communications
    
    NOTE: Always comply with local telecommunications regulations
          and obtain proper consent before sending messages.
    ''', 'magenta'))
    input("\nPress Enter to continue...")


def menu():
    """Main menu"""
    while True:
        os.system('cls' if os.name == 'nt' else 'clear')
        print(Colorate.Vertical(Colors.green_to_yellow, banner, 2))
        print(termcolor.colored("""
    1. Configure API Credentials
    2. Send Single SMS
    3. Send Broadcast SMS
    4. Manage Contacts
    5. Message Templates
    6. View History & Analytics
    7. Usage Guide
    8. Exit
    """, 'yellow'))
        
        choice = input(termcolor.colored("Choose From Given Options: ", 'cyan'))
        
        if choice == "1":
            configure_api()
        elif choice == "2":
            single_sms()
        elif choice == "3":
            broadcast_sms()
        elif choice == "4":
            manage_contacts()
        elif choice == "5":
            manage_templates()
        elif choice == "6":
            view_history()
        elif choice == "7":
            usage()
        elif choice == "8":
            os.system('cls' if os.name == 'nt' else 'clear')
            print(Colorate.Vertical(Colors.green_to_yellow, banner, 2))
            print(Fore.GREEN + "\n[+] Thanks For Using FelixSploit! Stay Secure.")
            break
        else:
            print(Fore.RED + "\n[+] Invalid Choice. Try Again")
            time.sleep(1)


def main():
    """Main entry point"""
    try:
        os.system('cls' if os.name == 'nt' else 'clear')
        if check_internet():
            menu()
        else:
            print(Fore.RED + "[!] Internet connection required")
    except KeyboardInterrupt:
        print(termcolor.colored("\n[*] You Pressed The Exit Button!", 'red'))
        quit()


if __name__ == "__main__":
    main()