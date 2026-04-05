# API Ethics and Data Privacy Assignment
**Program:** Applied AI & Machine Learning Essentials (IIT Patna)

## Task 1: PII Classification and Mitigation Strategy

Below is the classification and handling strategy for the healthcare dataset to ensure patient privacy before sharing data with research partners:


| Field Name | Classification | Proposed Action | Justification |
| :--- | :--- | :--- | :--- |
| **Full Name** | Direct PII | **Drop (Redact)** | Directly identifies the individual. Not required for general research. |
| **Email** | Direct PII | **Drop** | High-risk unique identifier. Poses identity theft risk if leaked. |
| **Date of Birth** | Indirect PII | **Mask (Year only)** | Full DOB allows re-identification. Year is sufficient for age-group analysis. |
| **Zip Code** | Indirect PII | **Truncate (First 3)** | Prevents pinpointing exact locations while maintaining regional demographics. |
| **Job Title** | Non-Sensitive | **Keep** | Useful for occupational health trends and is generally not unique. |
| **Diagnosis Notes**| Sensitive Info | **Anonymize** | Contains research data; must be scanned to remove hidden personal identifiers. |

---

## Task 2: Security and Ethical Audit of API Script

Upon auditing the provided code snippet, the following major ethical and security violations were identified:

### 1. Hardcoded API Credentials
**Violation:** The script contains a hardcoded API Key: `API_KEY = "free_tier_key_abc123"`. 
**Risk:** Storing secrets in plain text is a critical security vulnerability. On public repositories, anyone can steal this key to access sensitive data.

### 2. Bulk Data Scraping 
**Problem:** The script attempts to fetch 100 pages of data in a continuous loop (`range(1, 101)`). 
**Risk:** Most free-tier APIs prohibit bulk extraction of their entire database. This violates the Terms of Service  and can result in the API key being blacklisted.

### 3. Lack of Data De-identification
**Problem:** The script stores all records permanently using `save_to_database(records)` without any preprocessing.
**Risk:** Storing raw PII (Names/Emails) permanently without masking violates privacy laws like GDPR and HIPAA.

---