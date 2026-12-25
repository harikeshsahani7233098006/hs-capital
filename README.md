# HS CAPITAL
Public informational stock-market and IPO starter project.

Languages: Hindi + English (starter bilingual UI)
Clients: Next.js website + Flutter Android app
API: FastAPI
Database: PostgreSQL (Docker Compose)

## Included
- Public market overview endpoint with clearly labeled demo data
- IPO listing endpoint with clearly labeled sample records
- Watchlist endpoint (in-memory starter; replace with authenticated persistence)
- Hindi/English language toggle in the web client
- Flutter Android starter screen
- Docker Compose for API + PostgreSQL

## Run the API
```bash
cd backend
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```
Open http://localhost:8000/docs

## Run the website
```bash
cd frontend
npm install
npm run dev
```
Open http://localhost:3000

Set `NEXT_PUBLIC_API_URL=http://localhost:8000` in `frontend/.env.local` if needed.

## Run Android
Install Flutter SDK and Android Studio, then:
```bash
cd mobile
flutter pub get
flutter run
```
Create the Flutter platform folders if absent with `flutter create .` from this directory.

## Run API + database with Docker
From project root:
```bash
docker compose up --build
```
API: http://localhost:8000

## Before public launch
This is a starter scaffold, not a live market-data service or production-ready financial platform.
1. Obtain contracts/licences from authorized NSE/BSE/US market-data vendors before redistributing live quotes.
2. Replace sample market and IPO data with a vendor API adapter; preserve source, exchange timestamp and delay status.
3. Implement user accounts, rate limiting, audit logs, backups, monitoring, security review and privacy policy.
4. IPO allotment should link to official registrar/exchange sources; never claim an allotment result without official confirmation.
5. GMP is unofficial and speculative. If displayed, label it prominently as unofficial, show source/time, and avoid presenting it as a prediction.
6. Do not add trading, investment advice, payment handling or broker execution without the relevant legal/compliance review.
7. Configure HTTPS, secrets, CORS allowlist and production database credentials. Never commit `.env` secrets.

## Branding
Product name: HS CAPITAL
Owner/brand line: Harikesh Sahani
Purpose: public informational app for Indian + US stocks and IPO information.

## Build an Android APK in GitHub Actions
1. Create a GitHub repository and upload this project.
2. Open the repository's **Actions** tab.
3. Select **Build HS CAPITAL Android APK** and choose **Run workflow** (or push a change under `mobile/`).
4. When the workflow finishes, open the run and download the `HS_CAPITAL-Android-APK` artifact.
5. The downloaded APK file is named `app-release.apk`; you can rename it to `HS_CAPITAL.apk`.

This workflow builds an unsigned release APK suitable for testing/sideloading. A Play Store release requires a properly signed Android App Bundle (AAB), signing-key management, app privacy disclosures, and store review.
