## A Python script to delete old emails from Gmail

## Step 1: Go to Google Cloud Console
## Step 2: Visit: [https://console.cloud.google.com/](https://console.cloud.google.com/)
## Step 3: Create/Select Project
    - Click "Select a project" dropdown at the top
    - Click "New Project"
    - Name it something like "Gmail Cleanup"
    - Click "Create"
## Step 4: Enable Gmail API
    - In the left sidebar, go to "APIs & Services" → "Library"
    - Search for "Gmail API"
    - Click on Gmail API result
    - Click "Enable"
## Step 5: Create Credentials
    - Go to "APIs & Services" → "Credentials" (left sidebar)
    - Click "+ CREATE CREDENTIALS" at the top
    - Select "OAuth client ID"
## Step 6: Configure OAuth Consent Screen (if prompted)
    - If you see "OAuth consent screen required", click "CONFIGURE CONSENT SCREEN"
    - Choose "External" (unless you have a Google Workspace account)
    - Fill in required fields:
        - App name: "Gmail Cleanup Script"
        - User support email: your email
        - Developer contact: your email
    - Click "Save and Continue" through the steps
    - Add your email as a test user in the "Test users" section
## Step 7: Create OAuth Client ID
    - Back to "Credentials" page
    - Click "+ CREATE CREDENTIALS" → "OAuth client ID"
    - Application type: "Desktop application"
    - Name: "Gmail Cleanup Desktop"
    - Click "Create"
## Step 8: Download Credentials
    - A popup will show your client ID and secret
    - Click "Download JSON"
    - Rename the downloaded file to credentials.json
    - Put this file in the same folder as your Python script


## Important Notes:
- The downloaded file contains your client secret - keep it secure
- For personal use, you can leave the app in "Testing" mode
- You might see security warnings since it's unverified - this is normal for personal scripts
- The first time you run your script, it will open a browser for authentication

Once you have the credentials.json file, you can run the `delete_mail.py` script. It will handle the authentication flow automatically.
