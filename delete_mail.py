import pickle
import os
import time
from google.auth.transport.requests import Request
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

# Setup authentication
SCOPES = ['https://mail.google.com/']


def authenticate_gmail():
    creds = None
    if os.path.exists('token.pickle'):
        with open('token.pickle', 'rb') as token:
            creds = pickle.load(token)
    
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                'credentials.json', SCOPES)
            creds = flow.run_local_server(port=0)
        with open('token.pickle', 'wb') as token:
            pickle.dump(creds, token)
    
    return build('gmail', 'v1', credentials=creds)


def get_message_count(service, query):
    """Get count of messages matching query"""
    try:
        results = service.users().messages().list(userId='me', q=query, maxResults=1).execute()
        # Use the resultSizeEstimate if available
        if 'resultSizeEstimate' in results:
            return results['resultSizeEstimate']
        else:
            return len(results.get('messages', []))
    except Exception as e:
        print(f"Error counting messages: {e}")
        return 0
    
    
def delete_emails_by_query(service, query, max_results=1000, dry_run=True):
    """Delete emails matching a query"""
    try:
        print(f"\n{'='*60}")
        print(f"Query: {query}")
        
        # Get count first
        total_count = get_message_count(service, query)
        print(f"Estimated messages found: {total_count}")
        
        if total_count == 0:
            print("No messages found.")
            return 0
        
        if dry_run:
            print("DRY RUN MODE - No emails will be deleted")
            print("Set dry_run=False to actually delete these emails")
            return total_count
        
        # Search for emails to delete
        results = service.users().messages().list(
            userId='me', q=query, maxResults=max_results).execute()
        
        messages = results.get('messages', [])
        
        if not messages:
            print("No messages found to delete")
            return 0
        
        print(f"Deleting {len(messages)} messages...")
        
        # Get message IDs
        message_ids = [msg['id'] for msg in messages]
        
        # Batch delete (Gmail API supports up to 1000 at a time)
        if message_ids:
            service.users().messages().batchDelete(
                userId='me', 
                body={'ids': message_ids}
            ).execute()
            print(f"✓ Successfully deleted {len(message_ids)} messages")
            return len(message_ids)
            
    except HttpError as error:
        if error.resp.status == 403:
            print(f"❌ Permission error: {error}")
            print("Make sure you have the correct scopes and re-authenticate")
        else:
            print(f"❌ HTTP Error: {error}")
        return 0
    except Exception as error:
        print(f'❌ An error occurred: {error}')
        return 0

# Usage
service = authenticate_gmail()

# Delete promotional emails older than 1 year
# delete_emails_by_query(service, "category:promotions older_than:365d", dry_run=False)

# # Delete large emails
# delete_emails_by_query(service, "larger:10M", dry_run=False)

# # Delete from specific senders
# delete_emails_by_query(service, "from:info@email.jumia.com.ng", dry_run=False)

queries = [
    "category:promotions older_than:180d",  # Old promotions
    # "category:social older_than:90d",       # Old social notifications
    "category:updates older_than:30d",      # Old app updates
    "is:unread older_than:365d",           # Old unread emails
    # "from:noreply older_than:30d",         # Automated emails
    # "subject:unsubscribe older_than:90d",  # Marketing emails
    # "larger:5M older_than:180d",           # Large old emails
    # "has:attachment older_than:730d",      # Very old attachments
]

for query in queries:
    delete_emails_by_query(service, query, max_results=1000, dry_run=False)
    time.sleep(1)  # Be nice to the API