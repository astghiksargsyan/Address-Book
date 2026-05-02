import json
import os
import argparse

parser = argparse.ArgumentParser()
parser.add_argument("-f", "--file_name", required = True, help="Enter a file name")

args = parser.parse_args()
FILE = args.file_name

def load_file():
    """Load expenses from JSON, safe with errors."""
    if not os.path.exists(FILE):
        print("No data file—starting fresh!")
        return []
    
    try:
        with open(FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        print("Corrupted data—starting fresh!")
        return []
    except Exception as e:
        print(f"Error loading: {e}")
        return []
    
def save_to_json(contact):
    with open(FILE, 'w') as f:
        json.dump(contact, f, indent = 4)

contact_book = load_file()
def add_contact(contact_book):
    #2. Contact fields: name, phone, email, address (at least 3 fields)
    print("======== Add Contact ========")
    name = input("Enter a name: ")
    phone = input("Enter a phone number: ")
    email = input("Enter an email address: ")
    address = input("Enter an address: ")
    tag_input = input("enter a tag(Work, Family, etc.): ")
    tags = []
    for tag in tag_input.split(","):
        tags.append(tag.strip().title())      
    single_contact = {
        "name": name,
        "phone": phone,
        "email": email,
        "address": address,
        "tags" : tags
    }
    contact_book.append(single_contact)
    save_to_json(contact_book)
def save_report(contact):
    # Do I need to repeat this line inside the function?
    # I'm not sure how to implement this.
    # What I want:
    # When the user searches for a contact, I want them to optionally enter a report file name (e.g., report.txt)
    # so the result can be saved.
    # For example:
    # If I choose option 2 (Search contact), it should ask for the contact name,and I should add -r report.txt
    parser = argparse.ArgumentParser()
    parser.add_argument("-r", "--report_file_name", required = True, help="Enter a file name")
    args = parser.parse_args()
    REPORT = args.report_file_name
    with open(REPORT, "a") as f:
        f.write(str(contact))
#Search by name (case-insensitive)
def search_contact(contact_book):
    print("======== Search Contact ========")
    query = input("Enter a name: ").lower()
    for contact in contact_book:
        if query == contact["name"].lower():
            print(f"{contact["name"]} >>> {contact["phone"]}")
    save_report(str(contact)+"\n")
    return contact["name"], contact["phone"]

def view_all_contacts(contact_book):
    if not contact_book:
        print("No Items found")
    print("======== Available Contacts ========")
    for contact in contact_book:       
        print(f"{contact['name']},| {contact['phone']} | {contact['address'] } | {contact['tags'] } ")

def group_by_tags(contact_book):
    query_tag = input("Enter a tag")
    for contact in contact_book:
        if query_tag == contact["tags"].values():
            print(contact)

def group_by_category(contact_book):
    search_category = input("Enter a category, like: Work, Family, etc.: ").strip().title()
    found = False
    for contact in contact_book:
        if search_category in contact["tags"]:
            print(contact)
            found = True
    if not found:
        print("No contacts found in this category.")

def delete_contact():
    pass
def exit_function(contact_book):
    print("Goodbye!!!")
    exit()


#1 Menu: Add contact, Search contact, View all, Edit contact, Delete contact, Save & Load, Exit
menu_options = (
    ("1", "Add contact", add_contact),
    ("2", "Search contact", search_contact),
    ("3", "View all", view_all_contacts),
    ("4", "Group by category", group_by_category),
    ("5", "Delete contact", delete_contact),
    ("6", "Exit", exit_function)
)

def main():
    print("Contact Book")
    for id, name, _, in menu_options:
        print(f"{id}. {name}")
    opt = input("Chose an option: ")
    for id, _, funct in menu_options:
        if opt == id:
            result = funct(contact_book)
main()