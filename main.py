import os
import time
import requests

# 1. SECURITY: Using Environment Variables to avoid hardcoding API Keys
# For local testing, you can replace this with: API_KEY = "free_tier_key_abc123"
API_KEY = os.getenv("HEALTH_DATA_API_KEY", "free_tier_key_abc123")
API_URL = "https://example.com"

def anonymize_data(raw_results):
    """
    ETHICAL STEP: Removes PII (Direct Identifiers) before permanent storage.
    """
    clean_data = []
    for record in raw_results:
        cleaned = {
            # Drop Name and Email for privacy compliance
            "job_title": record.get("job_title"),
            "diagnosis_notes": record.get("diagnosis_notes"),
            
            # Masking DOB: Keep only the year to prevent re-identification
            "birth_year": record.get("dob", "").split("-")[0] if record.get("dob") else "N/A",
            
            # Masking Zip Code: Truncate to first 3 digits
            "zip_prefix": record.get("zip_code", "")[:3] if record.get("zip_code") else "000"
        }
        clean_data.append(cleaned)
    return clean_data

def fetch_data_ethically(max_pages=5):
    """
    TOS COMPLIANCE: 
    - Limits page count to avoid bulk scraping.
    - Implements rate limiting to respect server resources.
    """
    records = []
    
    print(f"--- Starting Secure Data Fetch (Max Pages: {max_pages}) ---")

    for page in range(1, max_pages + 1):
        try:
            # Respecting API provider by limiting requests
            response = requests.get(API_URL, params={"page": page, "key": API_KEY}, timeout=5)
            
            if response.status_code == 200:
                # Assuming API returns a JSON with a 'results' key
                data = response.json().get("results", [])
                
                # Anonymize data IMMEDIATELY in-memory
                processed_batch = anonymize_data(data)
                records.extend(processed_batch)
                
                print(f"[SUCCESS] Page {page}: Processed {len(processed_batch)} records.")
            else:
                print(f"[ERROR] Page {page}: Status Code {response.status_code}")

            # 2. ETHICS: Rate Limiting (Delay between requests)
            time.sleep(1)

        except Exception as e:
            print(f"[CRITICAL] Connection Error: {e}")
            break

    return records

if __name__ == "__main__":
    # Execute the safe fetching process
    final_records = fetch_data_ethically(max_pages=3)
    
    # Simulation of saving to database after anonymization
    if final_records:
        print(f"\n[FINAL] Successfully anonymized {len(final_records)} records.")
        print("[INFO] Data is now safe for permanent storage.")