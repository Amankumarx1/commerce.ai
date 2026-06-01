import unittest
from app import app

class TestAuth(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_login_page_loads(self):
        res = self.client.get('/login')
        self.assertEqual(res.status_code, 200)

if __name__ == '__main__':
    unittest.main()
