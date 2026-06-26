# Enterprise SMART on FHIR Access Perimeter & Identity Isolation on GCP

## 📌 Project Overview
This repository contains the architecture-as-code and perimeter security configuration for an enterprise-grade, HIPAA-compliant **SMART on FHIR (Standalone Launch)** data plane built on Google Cloud Platform. 

The core mission of this project is **Blast Radius Minimization** and **Fine-Grained Resource Access Enforcement (RAE)**—proving how a health network can safely expose data to third-party consumer mobile applications (satisfying ONC §170.315(g)(10) mandates) without exposing the underlying master clinical database to broad data leaks or cross-tenant exfiltration.

---

## 🛠️ System Architecture & Component Inventory

The platform is designed as a self-contained environment running natively inside the Google Cloud ecosystem:

1. **Edge Policy Enforcement (API Gateway):** Serves as our reverse proxy "front door." It intercepts all incoming public traffic, isolates our private VPC network, handles rate limiting, and enforces stateless token validation at the edge.
2. **Identity Brokerage (Google Cloud Identity Platform):** Acts as our trusted OAuth2 / OIDC Authorization Server. It maps physical patient user log-ins to structural healthcare identifiers and issues cryptographically signed asymmetric RS256 JWT tokens.
3. **Transactional Healthcare Vault (Cloud Healthcare API):** A fully managed, compliant **FHIR R4 Core Store** database (`dev-fhir-core-store`) holding our longitudinal clinical records.

---

## 🔒 Implemented Security Guardrails

* **Stateless Signature Verification:** The API Gateway caches public keys from our Identity Provider's JSON Web Key Set (`JWKS`) endpoint, validating incoming token signatures entirely offline without incurring core database query overhead.
* **Context Token Anchoring:** Authenticated user profiles are bound to immutable custom structural claims (`fhirUser`, `patient`). This forces access parameters directly into the signed token payload, eliminating client-side tampering or parameter injection risks.
* **Perimeter Hardening:** Direct public network ingress to our transactional FHIR store is completely deactivated. Data access routes are brokered exclusively via machine-to-machine context propagation across private cloud routes.

---

## 🚀 Deployment Files inside this Repository

* `main.tf`: Declarative Terraform configuration provisioning our Identity Platform layout and sign-in options.
* `api_config.yaml`: The OpenAPI specifications detailing our proxy routes, backend targets, and Firebase auth enforcement blocks.
* `create_patient_identity.py`: Admin execution script using the `firebase-admin` SDK to mock users and inject custom clinical tracking attributes.
* `john_doe.json`: Sample FHIR R4 Patient data resource used to verify database serialization.
* `.gitignore`: Core filter file shielding workspace caches and sensitive system tokens from version tracking.

---

## 🧪 Verification & Local Edge Testing

### 1. Verification of the Security Perimeter (Unauthenticated Check)
When an external entity attempts to scrape or query the Patient directory without a cryptographic token, the API Gateway immediately intercepts and drops the call at the edge:

```bash
curl -i https://YOUR_GATEWAY_URL/Patient
