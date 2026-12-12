import re
from datetime import datetime
import json
from pathlib import Path

vendors = []
vendor_counter = 1
DOCUMENT_CATEGORIES = [
    "Business Registration Certificate",
    "Tax Registration Certificate",
    "Business Address Proof",
    "Identity Proof",
]

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"

DATA_DIR.mkdir(parents=True, exist_ok=True)

DATA_FILE = DATA_DIR / "vendors.json"


def load_vendors():
    global vendors, vendor_counter

    if not DATA_FILE.exists():
        return

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            vendors = json.load(file)

        if not isinstance(vendors, list):
            print("Vendor data must be a list")
            vendors = []
            return

        required_fields = {
            "vendor_id",
            "company_name",
            "email",
            "contact_person",
            "contact_no",
            "business_type",
            "registration_date",
            "documents",
            "review",
        }

        for vendor in vendors:
            if not isinstance(vendor, dict):
                print("Vendor data must be a dictionary")
                vendors = []
                return

            missing_fields = required_fields - vendor.keys()

            if missing_fields:
                print(
                    f"Invalid vendor record. Missing fields: {', '.join(missing_fields)}"
                )
                vendors = []
                return

    except json.JSONDecodeError:
        print("Error: Vendor data file contains invalid JSON.")
    except OSError:
        print("Error: Vendor data file couldn't be accessed or read.")

    else:

        # restore vendor counter
        vendor_counter = 1
        for vendor in vendors:
            current_number = int(vendor["vendor_id"][4:])
            if current_number >= vendor_counter:
                vendor_counter = current_number + 1


load_vendors()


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
    vendor_info["review"] = {
        "status": "NOT REVIEWED",
        "comment": "",
        "reviewed_at": None,
    }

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


def get_vendor_by_id(vendor_id):
    vendor_id = vendor_id.strip().upper()

    for vendor in vendors:
        if vendor["vendor_id"] == vendor_id:
            return vendor

    return None


def submit_documents(vendor_id):

    vendor_id = vendor_id.strip().upper()

    selected_vendor = get_vendor_by_id(vendor_id)

    if selected_vendor is None:
        print("Vendor not found.")
        return
    print(f"Vendor Found: {selected_vendor['company_name']}")

    print("\nRequired Documents:\n")
    category_counter = 1
    for category in DOCUMENT_CATEGORIES:
        print(f"{category_counter}. {category}")
        category_counter += 1

    while True:
        try:
            category_no = int(input("Select document category (1-4): "))
        except ValueError:
            print("Invalid value: Enter a number.")
            continue

        if category_no < 1 or category_no > 4:
            print("Invalid input: Please enter input correctly.")
        else:
            break

    selected_category = DOCUMENT_CATEGORIES[category_no - 1]

    category_exists = False
    for doc in selected_vendor["documents"]:
        if doc["document_type"] == selected_category:
            category_exists = True
            break

    if category_exists:
        print("This vendor has already submitted this document category.")
        return

    print("Document category selected: ", selected_category)

    while True:
        document_number = input("Enter Document Number:").strip().upper()

        if document_number == "":
            print("Invalid input: cannot be empty or contain only spaces.")
            continue

        duplicate_found = False
        for vendor in vendors:
            for doc in vendor["documents"]:
                if doc["document_number"] == document_number:
                    duplicate_found = True
                    break

            if duplicate_found:
                break

        if duplicate_found:
            print(
                f"Document with Number: {document_number} already exists..., please enter the new document number."
            )
            continue
        else:
            break

    while True:
        document_name = input(
            "Enter Document Name (Example: ABC_Tax_Certificate.pdf): "
        ).strip()

        if document_name == "":
            print("Invalid input: cannot be empty or contain only spaces.")
        else:
            break

    while True:
        submission_date = input("Enter Submission Date(YYYY-MM-DD): ").strip()
        if submission_date == "":
            print("Invalid input: cannot be empty or contain only spaces.")
        else:
            try:
                submission_date_obj = datetime.strptime(submission_date, "%Y-%m-%d")
                break
            except ValueError:
                print("Invalid input: Enter valid date format (YYYY-MM-DD)")

    while True:
        expiry_date = input("Enter Expiry Date(YYYY-MM-DD): ").strip()
        if expiry_date == "":
            print("Invalid input: cannot be empty or contain only spaces.")
            continue

        try:
            expiry_date_obj = datetime.strptime(expiry_date, "%Y-%m-%d")
        except ValueError:
            print("Invalid input: Enter valid date format (YYYY-MM-DD)")
            continue

        if expiry_date_obj <= submission_date_obj:
            print("Invalid input: Expiry date must be later than submission date.")
            continue

        break

    document_info = {
        "document_number": document_number,
        "document_type": selected_category,
        "document_name": document_name,
        "submission_date": submission_date,
        "expiry_date": expiry_date,
    }

    selected_vendor["documents"].append(document_info)
    print("Document submitted successfully.")


def view_vendor_documents(vendor_id):
    vendor_id = vendor_id.strip().upper()
    selected_vendor = get_vendor_by_id(vendor_id)

    if selected_vendor is None:
        print("Vendor not found.")
        return

    print("Vendor found successfully:\n")
    print("Vendor ID:", selected_vendor["vendor_id"])
    print("Company Name:", selected_vendor["company_name"])

    if not selected_vendor["documents"]:
        print("Document doesn't exist yet.")
        return

    print("\nDocuments")
    for index, doc in enumerate(selected_vendor["documents"], start=1):
        print(
            f"{index}. {doc['document_type']}\nDocument Number: {doc['document_number']}\nDocument Name: {doc['document_name']}\nSubmission Date: {doc['submission_date']}\nExpiry Date: {doc['expiry_date']}\n"
        )


def get_expired_documents(vendor):
    today = datetime.today().date()
    expired_docs = []

    for doc in vendor["documents"]:
        expiry_date = datetime.strptime(doc["expiry_date"], "%Y-%m-%d").date()

        if expiry_date < today:
            expired_docs.append(doc)

    return expired_docs


def validate_documents(vendor_id):
    vendor_id = vendor_id.strip().upper()
    selected_vendor = get_vendor_by_id(vendor_id)

    if selected_vendor is None:
        print("Vendor not found.")
        return

    print("Vendor found successfully:\n")
    print("Vendor ID:", selected_vendor["vendor_id"])
    print("Company Name:", selected_vendor["company_name"])

    submitted_documents = {doc["document_type"] for doc in selected_vendor["documents"]}

    missing_docs = [
        category
        for category in DOCUMENT_CATEGORIES
        if category not in submitted_documents
    ]

    print("\n--- Missing Document Validation ---")
    if not missing_docs:
        print("All Documents are submitted.")
    else:
        print(f"Missing Documents: {len(missing_docs)}/{len(DOCUMENT_CATEGORIES)}")
        for missing_doc in missing_docs:
            print(missing_doc)

    # validate for expired documents
    expired_docs = get_expired_documents(selected_vendor)

    print("\n--- Expiry Date Validation ---")
    if not expired_docs:
        print("No expired documents found.")
    else:
        print("\nExpired Documents")

        for doc in expired_docs:
            print(
                f"Document Type: {doc['document_type']}\n"
                f"Document Number: {doc['document_number']}\n"
                f"Expiry Date: {doc['expiry_date']}\n"
            )


def generate_readiness_report(vendor_id):
    vendor_id = vendor_id.strip().upper()
    selected_vendor = get_vendor_by_id(vendor_id)

    if selected_vendor is None:
        print("Vendor not found.")
        return

    print("Vendor found successfully:\n")
    print("Vendor ID:", selected_vendor["vendor_id"])
    print("Company Name:", selected_vendor["company_name"])

    total_required_docs = len(DOCUMENT_CATEGORIES)

    total_submitted_docs = len(selected_vendor["documents"])

    total_missing_docs = total_required_docs - total_submitted_docs

    expired_docs = get_expired_documents(selected_vendor)

    total_expired_docs = len(expired_docs)

    # readiness status
    if total_expired_docs > 0:
        readiness_status = "NOT READY"
    elif total_missing_docs > 0:
        readiness_status = "PENDING"
    else:
        readiness_status = "READY"

    print("\n-----------Vendor Readiness Report-----------\n")
    print(f"Total Required Documents: {total_required_docs}")
    print(f"Total Submitted Documents: {total_submitted_docs}")
    print(f"Total Missing Documents: {total_missing_docs}")
    print(f"Total Expired Documents: {total_expired_docs}\n")
    print(f"Current Vendor Readiness Status based on documents: {readiness_status}")


def review_vendor_submission(vendor_id):
    vendor_id = vendor_id.strip().upper()

    selected_vendor = get_vendor_by_id(vendor_id)

    if selected_vendor is None:
        print("Vendor not found.")
        return

    print("Vendor found successfully:\n")
    print("Vendor ID:", selected_vendor["vendor_id"])
    print("Company Name:", selected_vendor["company_name"])

    print("Current Review Status:", selected_vendor["review"]["status"])
    print("Previous Review Comment:", selected_vendor["review"]["comment"])

    while True:
        print("\nReview Decision:")
        print("1. Approve\n2. Reject\n3. Requires Corrections\n")

        try:
            decision = int(input("Select Decision: "))

            if decision < 1 or decision > 3:
                print("Enter valid input for Decision(1-3)")
            else:
                break

        except ValueError:
            print("Invalid Input: Enter valid choice.")

    decision_status = ""

    if decision == 1:
        decision_status = "APPROVED"
    elif decision == 2:
        decision_status = "REJECTED"
    elif decision == 3:
        decision_status = "CORRECTIONS REQUIRED"

    while True:
        comments = input("Enter Review Comments:\n").strip()

        if comments == "":
            print("Invalid input: cannot be empty or contain only spaces.")
        else:
            break

    selected_vendor["review"]["status"] = decision_status
    selected_vendor["review"]["comment"] = comments
    selected_vendor["review"]["reviewed_at"] = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    print("Review Confirmation:")
    print(f"Vendor ID: {selected_vendor['vendor_id']}")
    print(f"Updated Review Status: {selected_vendor['review']['status']}")
    print(f"Review Completed at: {selected_vendor['review']['reviewed_at']}")


def save_vendors():
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(vendors, file, indent=4)

    print("Vendors Saved successfully.")


while True:
    print(
        "\n=======================================================\n          VENDOR ONBOARDING READINESS SYSTEM      \n=======================================================\n"
    )

    print(
        "1. Register New Vendor\n2. View All Vendors\n3. Search Vendor\n4. Submit Documents\n5. View Vendor Documents\n6. Validate Documents\n7. Generate Readiness Report\n8. Review Vendor Submission\n9. Exit\n"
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

            case 5:
                vendor_id = input("Enter Vendor Id to get details of Documents: ")
                view_vendor_documents(vendor_id)

            case 6:
                vendor_id = input("Enter Vendor Id to Validate Documents: ")
                validate_documents(vendor_id)

            case 7:
                vendor_id = input("Enter Vendor Id to get Document Report: ")
                generate_readiness_report(vendor_id)

            case 8:
                vendor_id = input("Enter Vendor Id to Review Vendor Submission: ")
                review_vendor_submission(vendor_id)

            case 9:
                print("Exiting Vendor Onboarding System")
                save_vendors()
                break

            case _:
                print("Invalid choice. Please select between 1 and 9.")

    except ValueError:
        print("Invalid Input: Enter valid choice.")
