from recensio.plone.browser.export import ChroniconExport

import unittest


class TestParseSftpConnection(unittest.TestCase):
    def test_resolves_host_port_and_remote_filename(self):
        cases = [
            (
                "sftp.server.de:22/uploads",
                ("sftp.server.de", 22, "/uploads/recensio.zip"),
            ),
            (
                "sftp.server.de/uploads",
                ("sftp.server.de", 22, "/uploads/recensio.zip"),
            ),
            (
                "sftp.server.de:2222",
                ("sftp.server.de", 2222, "/recensio.zip"),
            ),
            (
                "sftp.server.de",
                ("sftp.server.de", 22, "/recensio.zip"),
            ),
            (
                "sftp.server.de:2222/archive/chronicon",
                (
                    "sftp.server.de",
                    2222,
                    "/archive/chronicon/recensio.zip",
                ),
            ),
        ]
        for connection_string, expected in cases:
            with self.subTest(connection_string=connection_string):
                self.assertEqual(
                    ChroniconExport.parse_sftp_connection(
                        connection_string, "recensio.zip"
                    ),
                    expected,
                )

    def test_requires_server(self):
        with self.assertRaisesRegex(ValueError, "include a server"):
            _ = ChroniconExport.parse_sftp_connection("/uploads", "recensio.zip")
