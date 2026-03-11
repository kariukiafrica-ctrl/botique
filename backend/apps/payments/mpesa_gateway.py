import requests
import os

class MPesaClient:
    """Minimal M-Pesa integration client (stub).

    For production, implement OAuth token management, callback handling, and reconciliation.
    """
    def __init__(self, consumer_key=None, consumer_secret=None, env='sandbox'):
        self.consumer_key = consumer_key or os.getenv('MPESA_KEY')
        self.consumer_secret = consumer_secret or os.getenv('MPESA_SECRET')
        self.env = env
        self.base = 'https://sandbox.safaricom.co.ke' if env == 'sandbox' else 'https://api.safaricom.co.ke'

    def get_oauth_token(self):
        # Implement OAuth token retrieval
        return 'oauth-token-placeholder'

    def initiate_payment(self, phone, amount, account_reference, callback_url):
        token = self.get_oauth_token()
        # Build STK push request (this is a stub)
        headers = {'Authorization': f'Bearer {token}'}
        payload = {
            'BusinessShortCode': os.getenv('MPESA_SHORTCODE', '600000'),
            'Password': 'PASSWORD',
            'Timestamp': 'TIMESTAMP',
            'TransactionType': 'CustomerPayBillOnline',
            'Amount': amount,
            'PartyA': phone,
            'PartyB': os.getenv('MPESA_SHORTCODE', '600000'),
            'PhoneNumber': phone,
            'CallBackURL': callback_url,
            'AccountReference': account_reference,
            'TransactionDesc': 'Order payment'
        }
        # response = requests.post(self.base + '/stkpush/v1/processrequest', json=payload, headers=headers)
        # return response.json()
        return {'status': 'stubbed', 'payload': payload}
