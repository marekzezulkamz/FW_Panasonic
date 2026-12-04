#!/usr/bin/env python3
"""Host-side regression model for the stream_type cases observed in AS650 3.114.

This is deliberately a model of the literal SLisp case clauses documented in
analysis/HEVC_BINARY_EVIDENCE.md, not an emulator or execution of Panasonic's
proprietary SLisp runtime.
Run: python3 tools/test_pmt_stream_types.py
"""
import unittest

# Values transcribed from the three 3.114 source locations:
# surfer/sc-fun.lsp main PMT case, simplified PMT case,
# and rsv_exec/rec_exec.lsp recording/timeshift case.
MAIN_VIDEO_TYPES = frozenset({0x01, 0x02, 0x1B, 0x42})
SIMPLIFIED_VIDEO_TYPES = frozenset({0x01, 0x02, 0x1B})
RECORDING_VIDEO_TYPES = frozenset({0x01, 0x02, 0x1B})

# DVB stream_type values relevant to the regression check.
EXPECTED = {
    0x01: True,   # MPEG-1 video
    0x02: True,   # MPEG-2 video
    0x1B: True,   # AVC / H.264
    0x24: False,  # HEVC / H.265
    0x03: False,  # MPEG-1 audio
    0x04: False,  # MPEG-2 audio
    0x0F: False,  # AAC audio
    0x11: False,  # LATM AAC audio
    0x06: False,  # private data (may carry descriptors, not video by type)
}


class As650PmtStreamTypeTests(unittest.TestCase):
    def test_main_parser_matches_observed_case(self):
        for stream_type, expected in EXPECTED.items():
            with self.subTest(stream_type=hex(stream_type)):
                self.assertEqual(stream_type in MAIN_VIDEO_TYPES, expected)

    def test_simplified_parser_matches_observed_case(self):
        for stream_type in (0x01, 0x02, 0x1B):
            self.assertIn(stream_type, SIMPLIFIED_VIDEO_TYPES)
        self.assertNotIn(0x24, SIMPLIFIED_VIDEO_TYPES)
        self.assertNotIn(0x42, SIMPLIFIED_VIDEO_TYPES)

    def test_recording_parser_does_not_select_hevc(self):
        self.assertNotIn(0x24, RECORDING_VIDEO_TYPES)
        self.assertEqual(RECORDING_VIDEO_TYPES, {0x01, 0x02, 0x1B})

    def test_hevc_is_missing_from_all_three_dispatches(self):
        self.assertFalse(any(0x24 in table for table in (
            MAIN_VIDEO_TYPES, SIMPLIFIED_VIDEO_TYPES, RECORDING_VIDEO_TYPES
        )))


if __name__ == "__main__":
    unittest.main(verbosity=2)
