# -*- coding: utf-8 -*-
# TsuContact - thuộc hệ sinh thái TsuMIND (trang chủ: src/app_info.py ECOSYSTEM_URL)
# Điểm khởi chạy mỏng. Toàn bộ mã nguồn nằm trong src/ (xem docs/ARCHITECTURE.md).
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.main.app import main

if __name__ == "__main__":
    raise SystemExit(main())
