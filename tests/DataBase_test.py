import sqlite3
import os
#
def test_DataBaseConnection():
    db_path = os.path.join(os.path.dirname(__file__), '..', 'decoded_data', 'SpeedGuardDB.db')
    connection = sqlite3.connect(db_path)
    cursor = connection.cursor()
    assert connection is not None
    assert cursor is not None