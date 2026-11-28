#!/usr/bin/env python3
"""Tests for the native Deck build's present.vsync default.

The default is a code default in src/main.c, the lowest tier of the
toolkit's config: it must sit before xbox_enhance_init, under a Linux-only
guard so the Windows exe that Proton runs stays stock, and no shipped
defaults file may set present.vsync, since that file is read above the code
default and would undo it on the Deck.

  python3 scripts/test_deck_vsync_default.py
  python3 -m pytest scripts/test_deck_vsync_default.py

Standard library only (Python 3.9: no tomllib), so it runs before any setup.
"""

import os
import re
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CALL = 'enhance_cfg_set_code_default("present.vsync", "on");'


def read(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as f:
        return f.read()


def strip_comments(src):
    src = re.sub(r"/\*.*?\*/", "", src, flags=re.S)
    return re.sub(r"//[^\n]*", "", src)


class DeckVsyncDefault(unittest.TestCase):
    def setUp(self):
        self.src = strip_comments(read("src/main.c"))

    def test_once_before_enhance_init(self):
        self.assertEqual(self.src.count(CALL), 1)
        init = self.src.find("xbox_enhance_init(")
        self.assertGreater(init, 0)
        self.assertLess(self.src.find(CALL), init)

    def test_deck_only(self):
        before = self.src[: self.src.find(CALL)].rstrip()
        self.assertTrue(before.endswith("if (xbox_host_is_deck())"), before[-80:])

    def test_linux_only(self):
        # The innermost open #if around the call must be the Linux guard: the
        # Windows exe (Proton on the Deck) and the Mac build stay stock.
        stack = []
        for line in self.src[: self.src.find(CALL)].splitlines():
            d = line.strip()
            if re.match(r"#\s*if", d):
                stack.append(d)
            elif re.match(r"#\s*endif", d):
                stack.pop()
            elif re.match(r"#\s*(else|elif)", d):
                stack[-1] = d
        self.assertTrue(stack, "the call is not under any #if")
        self.assertRegex(stack[-1], r"^#\s*if\s+defined\(__linux__\)$")

    def test_defaults_file_leaves_vsync_alone(self):
        section = None
        for line in read("packaging/config.default.toml").splitlines():
            line = line.split("#", 1)[0].strip()
            m = re.match(r"^\[([^\]]+)\]$", line)
            if m:
                section = m.group(1).strip()
                continue
            key = line.split("=", 1)[0].strip()
            self.assertFalse(
                (section == "present" and key == "vsync") or key == "present.vsync",
                "config.default.toml sets present.vsync: it would beat the Deck code default",
            )


if __name__ == "__main__":
    sys.exit(0 if unittest.main(exit=False).result.wasSuccessful() else 1)
