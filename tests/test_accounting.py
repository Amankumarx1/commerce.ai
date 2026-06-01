import unittest
from utils.validations import validate_journal_entry

class TestAccounting(unittest.TestCase):
    def test_valid_journal_entry(self):
        errors = validate_journal_entry('2026-04-01', 'Cash A/c', 1000.0, 1000.0)
        self.assertEqual(len(errors), 0)

if __name__ == '__main__':
    unittest.main()
