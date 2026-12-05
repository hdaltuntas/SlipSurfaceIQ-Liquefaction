"""`python -m liquefaction_app` launches SlipSurfaceIQ Liquefaction."""
from __future__ import annotations

import sys

from .cli import main

sys.exit(main())
