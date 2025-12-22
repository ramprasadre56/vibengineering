from server.auth.sheets_client import GoogleSheetsClient

from vibengineering.core.logger import vibengineering_logger


def test_import():
    assert vibengineering_logger is not None
    assert GoogleSheetsClient is not None
