import re
from datetime import datetime

vendors = []
vendor_counter = 1


def register_vendor():
    global vendors, vendor_counter
    vendor_info = {}
    vendor_info["vendor_id"] = f"VEN-{vendor_counter:03d}"

    while True:
        vendor_info["company_name"] = input("Enter Company Name: ").strip()

        if vendor_info["company_name"] == "":
            print("Invalid input: cannot be empty or contain only spaces.")
        else:
            break

    while True:
        vendor_info["contact_person"] = input("Enter Contact Person: ").strip()

        if vendor_info["contact_person"] == "":
            print("Invalid input: cannot be empty or contain only spaces.")
        else:
            break

    while True:
        vendor_info["email"] = input("Enter Email: ").strip()
        if vendor_info["email"] == "":
            print("Invalid input: cannot be empty or contain only spaces.")
        elif re.fullmatch(
            r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$",
            vendor_info["email"],
        ):
            break
        else:
            print("Invalid Email")

    while True:
        vendor_info["contact_no"] = input("Enter Contact Number: ").strip()
        if vendor_info["contact_no"] == "":
            print("Invalid input: cannot be empty or contain only spaces.")
        elif not vendor_info["contact_no"].isdigit():
            print("Invalid input: Input must be in digit format.")
        elif not len(vendor_info["contact_no"]) == 10:
            print("Invalid input: Number must be of 10 digits.")
        else:
            break

    while True:
        vendor_info["business_type"] = input("Enter Business Type: ").strip()
        if vendor_info["business_type"] == "":
            print("Invalid input: cannot be empty or contain only spaces.")
        else:
            break

    while True:
        vendor_info["registration_date"] = input(
            "Enter Registration Date(YYYY-MM-DD): "
        ).strip()
        if vendor_info["registration_date"] == "":
            print("Invalid input: cannot be empty or contain only spaces.")
        else:
            try:
                datetime.strptime(vendor_info["registration_date"], "%Y-%m-%d")
                break
            except ValueError:
                print("Invalid input: Enter valid date format (YYYY-MM-DD)")

    vendor_info["documents"] = []

    vendors.append(vendor_info)
    vendor_counter += 1

    print(
        f"\nVendor registered successfully, {vendor_info['vendor_id']}, {vendor_info['company_name']}"
    )


def view_all_vendors():
    if not vendors:
        print("No vendors registered yet.")
        return

    print(
        "\n=======================================================\n          VENDOR LIST      \n=======================================================\n"
    )

    print("VENDOR ID   |   COMPANY NAME   |   BUSINESS TYPE")

    for vendor in vendors:
        print(
            f"{vendor['vendor_id']}  |  {vendor['company_name']}   |   {vendor['business_type']}"
        )


def search_vendor(search):
    if not vendors:
        print("No vendors registered yet.")
        return

    search = search.strip().lower()

    found = False

    for vendor in vendors:
        if (
            vendor["vendor_id"].lower() == search
            or vendor["company_name"].lower() == search
            or vendor["email"].lower() == search
        ):
            print("Vendor found successfully:\n")
            print("Vendor Details")
            print("Vendor Id:", vendor["vendor_id"])
            print("Company Name:", vendor["company_name"])
            print("Email:", vendor["email"])
            print("Contact Person:", vendor["contact_person"])
            print("Contact number:", vendor["contact_no"])
            print("Business Type:", vendor["business_type"])
            print("Registration Date:", vendor["registration_date"])
            found = True
            break

    if not found:
        print("Vendor not found.")


def submit_documents(vendor_id):
    document_categories = [
        "Business Registration Certificate",
        "Tax Registration Certificate",
        "Business Address Proof",
        "Identity Proof",
    ]

    if not vendors:
        print("No vendors registered yet.")
        return

    found = False

    vendor_id = vendor_id.strip().upper()

    for vendor in vendors:
        if vendor["vendor_id"] == vendor_id:
            print(f"Vendor Found: {vendor['company_name']}")
            found = True
            break

    if not found:
        print("Vendor not found.")
        return

    print("\nRequired Documents:\n")
    category_counter = 1
    for category in document_categories:
        print(f"{category_counter}. {category}")
        category_counter += 1

    while True:
        category_no = int(input("Select document category (1-4): "))
        if category_no < 1 or category_no > 4:
            print("Invalid input: Please enter input correctly.")
        else:
            break

    for vendor in vendors:
        if vendor["vendor_id"] == vendor_id:
            vendor["document_category"] = category


while True:
    print(
        "\n=======================================================\n          VENDOR ONBOARDING READINESS SYSTEM      \n=======================================================\n"
    )

    print(
        "1. Register New Vendor\n2. View All Vendors\n3. Search Vendor\n4. Submit Documents\n5. Validate Documents\n6. Generate Readiness Report\n7. Review Vendor Submission\n8. Exit\n"
    )

    try:
        choice = int(input("\nSelect an option: "))

        match choice:
            case 1:
                register_vendor()

            case 2:
                view_all_vendors()

            case 3:
                search = input(
                    "Enter Vendor Id OR Vendor Company Name OR Email to Search:"
                )
                search_vendor(search)

            case 4:
                vendor_id = input("Enter Vendor Id to Select: ")
                submit_documents(vendor_id)

            case 8:
                print("Exiting Vendor Onboarding System")
                break

            case _:
                print("Invalid choice. Please select between 1 and 8.")

    except ValueError:
        print("Invalid Input: Enter valid choice.")
