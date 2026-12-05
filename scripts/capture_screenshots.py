"""Capture verified Nordic Dark PySide6 screenshots of SlipSurfaceIQ Liquefaction."""
from __future__ import annotations

import os
import sys
from pathlib import Path

os.environ["QT_QPA_PLATFORM"] = "offscreen"

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from PySide6.QtWidgets import QApplication  # noqa: E402

from liquefaction_app.ui.main_window import MainWindow  # noqa: E402
from liquefaction_app.ui.theme import stylesheet  # noqa: E402


def main() -> int:
    out_dir = ROOT / "docs" / "screenshots"
    out_dir.mkdir(parents=True, exist_ok=True)

    app = QApplication.instance() or QApplication([])
    app.setStyleSheet(stylesheet())

    win = MainWindow(lang="tr")
    win.resize(1420, 860)
    win.show()
    app.processEvents()
    win.grab().save(str(out_dir / "liquefaction-summary-dark.png"))

    win.results_panel.tabs.setCurrentIndex(1)
    figs = list(win._last_result.get("figures") or [])
    chosen = "log" if "log" in figs else (figs[0] if figs else "")
    if chosen:
        win.results_panel.analysis_plot._select_view(chosen)
    app.processEvents()
    win.grab().save(str(out_dir / "liquefaction-chart-dark.png"))

    chosen2 = "fs" if "fs" in figs else (figs[1] if len(figs) > 1 else chosen)
    if chosen2 and win.input_panel.tabs.count() > 1:
        win.input_panel.tabs.setCurrentIndex(1)
        win.results_panel.analysis_plot._select_view(chosen2)
        app.processEvents()
        win.grab().save(str(out_dir / "liquefaction-chart2-dark.png"))

    win.dirty = False
    win.close()
    print("Captured screenshots in", out_dir)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
