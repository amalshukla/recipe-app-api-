"""
Tests for custom management commands.
"""
# for mocking the database connection(behavior
from unittest.mock import patch 
from django.core.management import call_command 
from psycopg2 import OperationalError as Psycopg2Error  
from django.db.utils import OperationalError
from django.test import SimpleTestCase

class CommandTests(SimpleTestCase): 
    """Tests for custom management commands."""
    @patch('core.management.commands.wait_for_db.Command.check') # patching the check method to simulate database connection behavior
    def test_wait_for_db_ready(self, patched_check):
        """Test waiting for db when db is available."""
        patched_check.return_value = True
        call_command('wait_for_db')
        patched_check.assert_called_once_with(databases=['default']) # check if the check method was called with the correct arguments      

    @patch('core.management.commands.wait_for_db.Command.check')
    @patch('time.sleep') # patching the sleep method to avoid actual waiting during the test
    def test_wait_for_db_delay(self, patched_sleep, patched_check):
        """Test waiting for db when getting OperationalError."""
        patched_check.side_effect = [Psycopg2Error()] * 2 + [OperationalError()] * 3 + [True]
        call_command('wait_for_db')
        self.assertEqual(patched_check.call_count, 6)
        patched_check.assert_called_with(databases=['default'])