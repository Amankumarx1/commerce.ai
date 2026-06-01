import unittest
from utils.calculations import calculate_gst

class TestGST(unittest.TestCase):
    def test_gst_calculation(self):
        res = calculate_gst(1000.0, 18, 'intra')
        self.assertEqual(res['cgst'], 90.0)
        self.assertEqual(res['sgst'], 90.0)

if __name__ == '__main__':
    unittest.main()
