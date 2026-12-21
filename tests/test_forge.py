#!/usr/bin/env python3
"""Entry point alias for The Forge v2.6.2 test suite (`python tests/test_forge.py` or `pytest`)."""

import unittest

if __name__ == "__main__":
    from test_forge_comprehensive import TestForgeCoreSuite  # noqa: F401
    unittest.main(verbosity=2)
