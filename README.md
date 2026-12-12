# Vendor Onboarding Readiness System

A command-line Python application for managing vendor registration, document submissions, document validation, and onboarding readiness.

## Overview

The Vendor Onboarding Readiness System helps manage vendor information and evaluate whether vendors have submitted the required documents for onboarding.

The application uses Python dictionaries and lists for data management and JSON files for persistent storage.

## Features

- **Vendor Registration:** Register vendors with company details, contact information, and registration dates.
- **Input Validation:** Validate email addresses, contact numbers, and dates.
- **Vendor Management:** View all registered vendors and search by vendor ID, company name, or email.
- **Document Submission:** Submit required vendor documents with document numbers, names, submission dates, and expiry dates.
- **Duplicate Prevention:** Prevent duplicate document categories for a vendor and duplicate document numbers across vendors.
- **Document Validation:** Identify missing and expired documents.
- **Readiness Reports:** Generate reports showing submitted, missing, and expired documents with an overall readiness status.
- **Reviewer Workflow:** Approve, reject, or request corrections for vendor submissions with review comments.
- **JSON Persistence:** Save vendor records to a JSON file and restore them when the application restarts.

## Technologies Used

- Python
- JSON
- Regular Expressions
- `datetime`
- `pathlib`

No external Python packages are required.

## Project Structure

```text
vendor-onboarding/
│
├── app/
│   └── main.py
│
├── data/
│   └── vendors.json
│
└── README.md
```

## Requirements

- Python 3.10 or above.

## Getting Started

### 1. Clone the repository

```bash
git clone <your-github-repository-url>
```

### 2. Navigate to the project directory

```bash
cd vendor-onboarding
```

### 3. Run the application

```bash
python app/main.py
```

The application automatically creates the `data` directory when necessary and stores vendor information in `data/vendors.json`.

## Application Menu

| Option | Functionality             |
| ------ | ------------------------- |
| 1      | Register New Vendor       |
| 2      | View All Vendors          |
| 3      | Search Vendor             |
| 4      | Submit Documents          |
| 5      | View Vendor Documents     |
| 6      | Validate Documents        |
| 7      | Generate Readiness Report |
| 8      | Review Vendor Submission  |
| 9      | Exit                      |

## Vendor Readiness Rules

The application evaluates readiness using the following rules:

- **READY:** All required documents have been submitted and none are expired.
- **PENDING:** One or more required documents are missing, with no expired documents.
- **NOT READY:** At least one submitted document has expired.

Documents expiring on the current date are considered valid through that day.

## Data Storage

Vendor information is stored locally in a JSON file.

The application saves data when the user exits through the menu. Vendor details, submitted documents, and review information are restored when the application starts again.

## Project Scope and Limitations

- This is a standalone command-line application.
- Document records contain metadata; actual document uploads are not implemented.
- JSON is used for storage instead of a relational database.
- Email validation checks basic formatting and does not verify whether an email address exists.
- The readiness calculation is based on the application's configured document requirements, not legal or regulatory verification.

## Learning Outcomes

This project provided practical experience with:

- Python fundamentals and data structures.
- Functions and modular code reuse.
- Input validation and exception handling.
- File handling and JSON serialization.
- Date validation and comparisons.
- Building a real-world, menu-driven application.
- Implementing basic business rules and workflows.

---
