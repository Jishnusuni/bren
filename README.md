📌 Bren Corporation Customizations

Custom Frappe/ERPNext app containing business-specific features and API endpoints for Bren Corporation.
This app extends ERPNext by adding validation logic, data normalization utilities, and public APIs.

🚀 Features
1. Public API to Create Lead (allow_guest=True)

A whitelisted API endpoint is provided to create Leads from external systems (mobile apps, websites, or third-party integrations).

Supported fields:

```
first_name
last_name
mobile_no
email_id
project_name
source_name
```

2. Mobile Number Normalization

The mobile number is cleaned by removing all non-digit characters and extracting the last 10 digits.

Examples handled:

+91 9988990099

+919988990099

9988990099

All convert to:

```
9988990099
```

🧩 API Endpoint

Method: POST
URL:```/api/method/bren_corporation_customizations.api.lead.create_lead```

Payload Example:
```
{
    "first_name": "Rahul",
    "last_name": "Menon",
    "mobile_no": "+91 98765 43210",
    "email_id": "rahul@example.com",
    "company_name": "Bright Solutions",
    "source": "Website"
}
```
