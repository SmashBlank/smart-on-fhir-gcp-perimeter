import os
import firebase_admin
from firebase_admin import credentials
from firebase_admin import auth

# 1. Initialize our connection to the Identity Server.
# Because you are running this inside Google Cloud Shell, it automatically inherits 
# your login details without needing any dangerous password files.
if not firebase_admin._apps:
    cred = credentials.ApplicationDefault()
    firebase_admin.initialize_app(cred, {
        'projectId': 'healthcare-dev-497314',
    })

def create_compliant_patient():
    # Define our fake patient profile details
    email = "patient.doe@example.com"
    password = "SecurePassword123!"
    
    # This is the target ID of the patient record that will live in our database
    target_fhir_id = "9a7b1c3d-e5f6-7a8b-9c0d-1e2f3a4b5c6d"

    try:
        # Step A: Tell Identity Platform to create a login account for this user
        user = auth.create_user(
            email=email,
            password=password,
            display_name="John Doe"
        )
        print(f"Successfully created login account for user ID: {user.uid}")

        # Step B: Stamp the custom SMART on FHIR security data directly onto this user account.
        # This acts like writing a room number directly onto an access card.
        auth.set_custom_user_claims(user.uid, {
            'patient': target_fhir_id,          # Binds this specific patient file ID to their account
            'roles': ['patient'],                # Flags that this user is a patient, not a doctor
            'fhirUser': f"Patient/{target_fhir_id}"
        })
        print(f"Successfully stamped Patient ID [{target_fhir_id}] directly into their token metadata.")

        # Step C: Read back the profile from the server to double-check that our data is saved perfectly
        updated_user = auth.get_user(user.uid)
        print("\n--- Verified Saved Token Metadata Payload ---")
        print(updated_user.custom_claims)

    except Exception as e:
        print(f"Something went wrong during execution: {str(e)}")

if __name__ == "__main__":
    create_compliant_patient()
