# Al Sahel Medical Service Suite

Custom Frappe App for Automated Service Contract & Maintenance Management

## Demo

https://github.com/user-attachments/assets/4a008df1-c17b-4959-904b-44d110befdf9

## Project Overview

Al Sahel Medical Service Suite is a custom-built Frappe application designed to manage medical equipment service contracts and automate preventive maintenance workflows. The solution ensures predictable servicing, complete traceability, and SLA compliance, while remaining fully upgrade-safe with ERPNext.

This app is developed as part of a Senior Frappe/ERPNext Developer assessment and follows ERPNext best practices without modifying core functionality.

## Business Use Case

Al Sahel Medical Supplies Trading L.L.C sells and services medical equipment covered under:

- **PPM** (Planned Preventive Maintenance)
- **AMC** (Annual Maintenance Contract)

Each equipment requires automated scheduling, reminders, visit tracking, and service history visibility.

## Key Features

### 1. Service Contract Management

- Custom **Service Contract Management** DocType
- Supports PPM and AMC contract types
- Fields: Customer, Company, Contract Start/End Dates, Contract Type, Periodicity, Number of Visits
- Status workflow: Draft → Active → Expired
- Equipment managed via child table with auto-populated Serial No and warranty/AMC expiry dates

### 2. Automated Maintenance Scheduling

- Auto-creates **Maintenance Schedules** when a contract is activated
- Schedules linked to contracts via `custom_service_contract_management` field
- Duplicate schedule prevention per equipment row
- Daily scheduled task + 9 AM cron job calculates `custom_next_visit_date` based on pending/partially completed schedule rows

### 3. Maintenance Visit Tracking

- Extends ERPNext core **Maintenance Visit** with custom fields
- Auto-populates warranty/AMC status from Serial No on validate
- Custom fields on Maintenance Visit Purpose child table:
  - Warranty Expiry Date
  - AMC Expiry Date
  - Maintenance Status (Under Warranty / Out of Warranty / Under AMC / Out of AMC)

### 4. Delivery Note Enhancement

- Adds **"Create Warranty Claim"** button on submitted Delivery Notes
- Auto-maps customer, company, and item details to the Warranty Claim
- Prevents duplicate warranty claims for the same Delivery Note

### 5. REST APIs

Whitelisted API endpoints with permission checks:

| Endpoint | Description |
|---|---|
| `get_schedules()` | Returns all submitted Maintenance Schedules with next visit dates |
| `get_visits_by_schedule(maintenance_schedule)` | Fetches all Maintenance Visits linked to a schedule |
| `update_visit_status(visit, completion_status)` | Updates visit completion status (Partially/Fully Completed) |
| `get_equipment_history(item_code, serial_no)` | Retrieves service history by item code or serial number |

### 6. Admin Workspace

- Custom workspace **"Al Sahel Medical Service-Administrator"** with shortcuts to:
  - Service Contract Management
  - Maintenance Schedule
  - Maintenance Visit
  - Delivery Note

## Workflow

```
Create Service Contract
  └─ Add equipment, set dates, contract type (PPM/AMC)
  └─ Activate contract (status → Active)
       └─ Auto-creates Maintenance Schedules
            └─ Scheduler calculates next visit dates (daily + 9 AM)
                 └─ Create Maintenance Visits
                      └─ Auto-populates warranty/AMC status from Serial No
                           └─ Update visit status via API or form
```

## Installation

```bash
# Get the app
bench get-app https://github.com/<your-org>/al_sahel_medical.git

# Install on your site
bench --site <site-name> install-app al_sahel_medical

# Run migrations
bench --site <site-name> migrate
```

## Project Structure

```
al_sahel_medical/
├── al_sahel_medical/
│   ├── api/
│   │   ├── api.py                  # REST API endpoints
│   │   ├── maintenance_visit.py    # Maintenance Visit hooks & scheduler
│   │   └── warranty.py             # Warranty Claim creation from Delivery Note
│   ├── custom/
│   │   ├── maintenance_schedule.json
│   │   └── maintenance_visit_purpose.json
│   ├── doctype/
│   │   └── service_contract_management/
│   │       ├── service_contract_management.json
│   │       ├── service_contract_management.py
│   │       └── service_contract_management.js
│   └── fixtures/
│       └── workspace.json
├── public/
│   └── js/
│       └── delivery_note.js        # Delivery Note custom button
├── hooks.py                        # App hooks configuration
└── modules.txt
```

## Tech Stack

- **Framework:** Frappe 15.x
- **Python:** >= 3.10
- **License:** MIT

## License

MIT
