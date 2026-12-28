"""Unit tests for the YU-RIS YSTB v474 -> LRVN compiler."""

from __future__ import annotations

import struct
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import ystb_compile


class TestYstbCompile(unittest.TestCase):
    def test_clean_str_normalizes_quotes_and_whitespace(self) -> None:
        self.assertEqual(
            ystb_compile.clean_str('  "\u201cHello\u201d\u2026\u3000world\u2014ok"  '),
            '"Hello"... world--ok',
        )

    def test_decode_arg_val_types(self) -> None:
        self.assertEqual(ystb_compile._decode_arg_val(3, b"M\x00\x00hello"), ("hello", None))
        self.assertEqual(ystb_compile._decode_arg_val(0, b"B\x00\x00\x07"), (None, 7))
        self.assertEqual(ystb_compile._decode_arg_val(0, b"W\x00\x00" + struct.pack("<H", 512)), (None, 512))
        self.assertEqual(ystb_compile._decode_arg_val(0, b"I\x00\x00" + struct.pack("<i", -42)), (None, -42))

    def test_compile_ystb_rejects_invalid_header(self) -> None:
        self.assertIsNone(ystb_compile.compile_ystb(b"BAD!", set(), set(), set(), set(), set()))
        truncated = struct.pack("<4sIIIIII", b"YSTB", 474, 0, 100, 100, 100, 0)
        self.assertIsNone(ystb_compile.compile_ystb(truncated, set(), set(), set(), set(), set()))

    def test_encode_lrvn_roundtrip(self) -> None:
        st = ystb_compile.StrTab()
        ops = [
            (ystb_compile.OP_TEXT, [st.intern("Speaker"), st.intern("vo_001"), st.intern("Test line.")]),
            (ystb_compile.OP_BGM, [st.intern("m01"), st.intern("0")]),
        ]
        blob = ystb_compile.encode_lrvn(ops, st)
        magic, ver, op_count, _ = struct.unpack_from("<4sIII", blob, 0)
        self.assertEqual(magic, b"LRVN")
        self.assertEqual(ver, 1)
        self.assertEqual(op_count, 2)


if __name__ == "__main__":
    unittest.main()
