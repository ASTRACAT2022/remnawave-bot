# remnawave_api.py
import requests
import logging

from .config import API_BASE_URL, API_TOKEN

class RemnawaveAPI:
    def __init__(self):
        self.base_url = API_BASE_URL
        self.headers = {
            'Authorization': f'Bearer {API_TOKEN}',
            'Content-Type': 'application/json',
        }

    def _request(self, method, endpoint, data=None):
        """Helper method for making API requests."""
        url = f"{self.base_url}/{endpoint}"
        try:
            response = requests.request(method, url, headers=self.headers, json=data)
            response.raise_for_status()  # Raise an exception for bad status codes
            return response.json()
        except requests.exceptions.RequestException as e:
            logging.error(f"API request failed: {e}")
            return None

    def create_user(self, username):
        """Creates a new user and returns their subscription link and uuid."""
        data = {'username': username}
        response = self._request('POST', 'users', data=data)
        if response:
            return {
                'success': True,
                'sub_link': response.get('subscription_link'),
                'uuid': response.get('uuid')
            }
        return None

    def encrypt_link(self, url):
        """Encrypts a link using the Happ CryptoLink API."""
        try:
            response = requests.post(
                "https://crypto.happ.su/api.php",
                json={'url': url},
                headers={'Content-Type': 'application/json'}
            )
            response.raise_for_status()
            # The API returns the encrypted link directly in the body
            return response.text
        except requests.exceptions.RequestException as e:
            logging.error(f"CryptoLink API request failed: {e}")
            return None

    def get_user_by_username(self, username):
        """Retrieves a user by their username."""
        return self._request('GET', f'users/by-username/{username}')

    def get_user_hwid_devices(self, user_uuid):
        """Retrieves HWID devices for a specific user."""
        return self._request('GET', f'hwid/devices/{user_uuid}')

    def get_user_stats(self, username):
        """Retrieve user stats."""
        user = self.get_user_by_username(username)
        if not user:
            return None

        user_uuid = user.get('uuid')
        hwid_devices = self.get_user_hwid_devices(user_uuid)
        
        return {
            'traffic_usage': user.get('traffic_usage', 0),
            'hwid_count': len(hwid_devices) if hwid_devices else 0,
        }

    def delete_user(self, username):
        """Deletes a user by their username."""
        user = self.get_user_by_username(username)
        if not user:
            return False

        user_uuid = user.get('uuid')
        response = self._request('DELETE', f'users/{user_uuid}')
        return response is not None

    def get_all_users(self):
        """Retrieves all users (for admin panel)."""
        return self._request('GET', 'users')
