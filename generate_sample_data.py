# -*- coding: utf-8 -*-
"""生成示例 Excel：data/整改表.xlsx（双击运行即可）"""
import os

import pandas as pd

from data_utils import BASE_DIR, DATA_FILE, make_demo_data

os.makedirs(os.path.join(BASE_DIR, "data"), exist_ok=True)
df = make_demo_data()
df.to_excel(DATA_FILE, index=False)
print(f"已生成：{DATA_FILE}（{len(df)} 条记录）")
