# 1. Tell Terraform we want to use the official Google Cloud tools
terraform {
  required_providers {
    google = {
      source  = "hashicorp/google"
      version = "~> 5.0"
    }
  }
}

# 2. Tell Terraform to target your project and region
provider "google" {
  project               = "healthcare-dev-497314"
  region                = "us-central1"
  billing_project       = "healthcare-dev-497314"
  user_project_override = true
}

# 3. This block creates our specific Identity Platform settings
resource "google_identity_platform_config" "default" {
  project = "healthcare-dev-497314"

  # Enforce how user accounts handle sign-ins
  sign_in {
    allow_duplicate_emails = false # Stop two people from registering with the same email

    # Enable logging in with a traditional Email and Password combination
    email {
      enabled           = true
      password_required = true
    }
  }

  # These are safe domains allowed to handle user login screens
  authorized_domains = [
    "localhost",
    "healthcare-dev-497314.firebaseapp.com",
    "healthcare-dev-497314.firebaseauth.com"
  ]
}
