# -*- coding: utf-8 -*-
"""数据加载工具：优先读取 data/整改表.xlsx，否则生成内置示例数据。"""
import os
import random
from datetime import date, timedelta

import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, "data", "整改表.xlsx")

DEVICES = [
    "车载安防主机", "摄像头", "硬盘录像机", "显示器", "交换机", "电源模块",
    "无线天线", "传感器", "存储硬盘", "网络模块", "控制板", "视频线缆",
]
CATEGORIES = ["设备缺项", "画面异常", "存储异常", "网络故障", "电源故障", "其他"]
WORKSHOPS = ["运转车间", "检修车间", "技术车间", "综合车间"]
STATUS = ["已整改", "整改中", "待整改"]


def make_demo_data(n=160):
    """生成内置示例数据：clone 下来无需 Excel 也能直接演示。"""
    random.seed(2026)
    rows = []
    start = date(2026, 11, 1)
    for _ in range(n):
        device = random.choice(DEVICES)
        category = random.choice(CATEGORIES)
        rows.append({
            "日期": start + timedelta(days=random.randint(0, 32)),
            "机车号": f"机车{random.randint(1, 29):03d}",
            "设备类别": device,
            "问题分类": category,
            "问题描述": f"{device}出现{category}，需核查处理",
            "责任车间": random.choice(WORKSHOPS),
            "整改状态": random.choice(STATUS),
        })
    return pd.DataFrame(rows)


def load_data():
    """有 Excel 就读 Excel，没有就用内置示例数据。"""
    if os.path.exists(DATA_FILE):
        return pd.read_excel(DATA_FILE)
    return make_demo_data()
