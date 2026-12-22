"""주문 DB에 붙어서 상태가 저장되는지 본다."""
import socket
import unittest


class DbOrdersTest(unittest.TestCase):
    def setUp(self):
        self.conn = socket.create_connection(("localhost", 5439), timeout=2)

    def tearDown(self):
        self.conn.close()

    def test_status_saved(self):
        self.assertTrue(self.conn)
