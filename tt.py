# test_sendgrid.py
import os
from sendgrid import SendGridAPIClient
from sendgrid.helpers.mail import Mail, Email, To, Content

def test_sendgrid_key():
    api_key = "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"
    
    try:
        sg = SendGridAPIClient(api_key)
        
        # Try to make a simple API call to test the key
        response = sg.client.user.account.get()
        
        if response.status_code == 200:
            print("✅ SendGrid API key is VALID")
            return True
        else:
            print(f"❌ SendGrid API key test failed: {response.status_code}")
            return False
            
    except Exception as e:
        print(f"❌ SendGrid API key ERROR: {e}")
        return False

if __name__ == "__main__":
    test_sendgrid_key()