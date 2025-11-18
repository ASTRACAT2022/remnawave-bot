# test_api.py
import unittest
from unittest.mock import patch, MagicMock

# It's important to import the class from the correct path
from vpn_bot.remnawave_api import RemnawaveAPI
from vpn_bot import config

class TestRemnawaveAPI(unittest.TestCase):

    def setUp(self):
        """Set up a new API instance for each test."""
        self.api = RemnawaveAPI()
        # We need to configure the test settings
        config.API_BASE_URL = "https://fake-api.com"
        config.API_TOKEN = "fake-token"

    @patch('vpn_bot.remnawave_api.RemnawaveAPI._request')
    def test_create_user_success(self, mock_request):
        """Test successful user creation."""
        mock_request.return_value = {
            'subscription_link': 'http://sub.link',
            'uuid': 'test-uuid'
        }
        
        result = self.api.create_user('testuser')
        self.assertTrue(result['success'])
        self.assertEqual(result['sub_link'], 'http://sub.link')
        self.assertEqual(result['uuid'], 'test-uuid')

    @patch('requests.post')
    def test_encrypt_link_success(self, mock_post):
        """Test successful link encryption."""
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.text = "happ://crypto.link"
        mock_post.return_value = mock_response

        encrypted_link = self.api.encrypt_link("http://sub.link")
        self.assertEqual(encrypted_link, "happ://crypto.link")

    @patch('vpn_bot.remnawave_api.RemnawaveAPI.get_user_by_username')
    @patch('vpn_bot.remnawave_api.RemnawaveAPI.get_user_hwid_devices')
    def test_get_user_stats_success(self, mock_hwid_devices, mock_get_user):
        """Test successful retrieval of user stats."""
        mock_get_user.return_value = {'uuid': 'test-uuid', 'traffic_usage': 1024}
        mock_hwid_devices.return_value = [{'id': 1}]

        stats = self.api.get_user_stats('testuser')
        self.assertEqual(stats['traffic_usage'], 1024)
        self.assertEqual(stats['hwid_count'], 1)

    @patch('vpn_bot.remnawave_api.RemnawaveAPI.get_user_by_username')
    @patch('vpn_bot.remnawave_api.RemnawaveAPI._request')
    def test_delete_user_success(self, mock_request, mock_get_user):
        """Test successful user deletion."""
        mock_get_user.return_value = {'uuid': 'test-uuid'}
        mock_request.return_value = True  # Simulate a successful DELETE request

        result = self.api.delete_user('testuser')
        self.assertTrue(result)

if __name__ == '__main__':
    unittest.main()
