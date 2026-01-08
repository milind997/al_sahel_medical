 Al Sahel Medical Service Suite

Custom Frappe App for Automated Service Contract & Maintenance Management

 Project Overview

Al Sahel Medical Service Suite is a custom-built Frappe application designed to manage medical equipment service contracts and automate preventive maintenance workflows.
The solution ensures predictable servicing, complete traceability, and SLA compliance, while remaining fully upgrade-safe with ERPNext.

This app is developed as part of a Senior Frappe / ERPNext Developer assessment and follows ERPNext best practices without modifying core functionality.

 Business Use Case

Al Sahel Medical Supplies Trading L.L.C sells and services medical equipment covered under:

PPM (Planned Preventive Maintenance)

AMC (Annual Maintenance Contract)

Each equipment requires automated scheduling, reminders, visit tracking, and service history visibility.

🚀 Key Features
1️⃣ Custom App Foundation

Custom Frappe app: al_sahel_medical

Installable on ERPNext

Clean, modular, and upgrade-safe architecture

No ERPNext core code changes

2️⃣ Service Contract Management

Custom Service Contract DocType

Supports PPM and AMC contracts

Fields include:

Customer

Company

Contract Start & End Dates

Contract Type

Status (Draft / Active / Expired)

Equipment managed via child table

3️⃣ Automated Maintenance Scheduling

Auto-creates Maintenance Schedules on contract activation

Schedules linked directly to contracts and equipment

4️⃣ Maintenance Execution

Uses ERPNext core Maintenance Visit

Tracks:

Visit status (Planned / Partially Completed / Fully Completed)

AMC / Warranty applicability

Supports Material Request creation for spare parts

5️⃣ Notifications & Reminders

Automated reminders triggered at:

1 Month before

1 Week before

1 Day before

Recipients:

Customer

Service Manager

Service Engineer

Notification channels:

ERPNext System Notifications

Email Notifications

Google Task integration

Duplicate notifications are prevented using validation logic.

6️⃣ ERPNext Integration

Delivery Note Enhancement

“Create Warranty Claim” button

Seamless integration with:

Maintenance

Stock

Warranty

Material Requests

7️⃣ API & Mobile Integration

Secure REST APIs with token-based authentication

APIs available to:

Fetch upcoming maintenance schedules

Update maintenance visit status

Retrieve equipment service history

Designed for external systems and mobile applications
