import unittest
from unittest.mock import patch
from io import StringIO
import sys
import src.cli

class TestCLI(unittest.TestCase):
    @patch('src.cli.evaluate')
    def test_cli_success(self, mock_evaluate):
        mock_evaluate.return_value = 4.0
        with patch('sys.stdout', new=StringIO()) as fake_out:
            with patch('sys.argv', ['cli.py', '2 + 2']):
                src.cli.main()
                self.assertEqual(fake_out.getvalue().strip(), '4.0')
        mock_evaluate.assert_called_with('2 + 2')

    @patch('src.cli.evaluate')
    def test_cli_error(self, mock_evaluate):
        mock_evaluate.side_effect = ValueError("Test Error")
        with patch('sys.stderr', new=StringIO()) as fake_err:
            with patch('sys.argv', ['cli.py', 'invalid']):
                with self.assertRaises(SystemExit) as cm:
                    src.cli.main()
                self.assertEqual(cm.exception.code, 1)
                self.assertIn("Error: Test Error", fake_err.getvalue())