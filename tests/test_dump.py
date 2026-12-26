"""Where the dump command looks for the files a dump comes with, and names
the slob it makes."""

import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from mw2slob import cli, dump


SINGLE_DUMP = ("enwiki_namespace_0.tar.gz",)
CHUNKED_DUMP = ("enwiki_namespace_0_chunk_0.tar.gz", "enwiki_namespace_0_chunk_1.tar.gz")


class DumpDefaultsTest(unittest.TestCase):
    def assert_default_siteinfo(self, dump_files):
        siteinfo = {"general": {"sitename": "Wikipedia"}}
        with TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "enwiki_namespace_0.siteinfo.json").write_text(
                json.dumps(siteinfo), encoding="utf-8"
            )
            args = cli.arg_parser().parse_args(["dump", *(str(root / f) for f in dump_files)])
            self.assertEqual(dump.get_siteinfo(args), siteinfo)

    def assert_default_outname(self, dump_files):
        args = cli.arg_parser().parse_args(["dump", *(f"/d/{f}" for f in dump_files)])
        self.assertEqual(dump.get_outname(args), "enwiki_namespace_0.slob")

    def test_single_dump_siteinfo(self):
        self.assert_default_siteinfo(SINGLE_DUMP)

    def test_chunked_dump_siteinfo(self):
        self.assert_default_siteinfo(CHUNKED_DUMP)

    def test_single_dump_outname(self):
        self.assert_default_outname(SINGLE_DUMP)

    def test_chunked_dump_outname(self):
        self.assert_default_outname(CHUNKED_DUMP)
