# -*- coding: utf-8 -*-
"""
安防视频日报整改看板（Streamlit 版）
------------------------------------------------
数据源：data/整改表.xlsx
若文件不存在，自动使用内置示例数据，clone 下来即可直接运行。
"""
import streamlit as st
from data_utils import load_data

st.set_page_config(page_title="安防视频日报看板", page_icon="📊", layout="wide")


@st.cache_data(show_spinner=False)
def get_data():
    return load_data()


df = get_data()

st.title("📊 安防视频日报整改看板")
st.caption("数据源：data/整改表.xlsx（未找到文件时自动使用内置示例数据）")

# ---- 顶部指标 ----
c1, c2, c3, c4 = st.columns(4)
c1.metric("问题总数", len(df))
c2.metric("涉及机车", df["机车号"].nunique())
c3.metric("设备类别", df["设备类别"].nunique())
rate = (df["整改状态"] == "已整改").mean() * 100 if len(df) else 0
c4.metric("整改完成率", f"{rate:.1f}%")

st.divider()

# ---- 侧边筛选 ----
with st.sidebar:
    st.header("筛选条件")
    locos = st.multiselect("机车号", sorted(df["机车号"].unique()))
    devs = st.multiselect("设备类别", sorted(df["设备类别"].unique()))
    stats = st.multiselect("整改状态", sorted(df["整改状态"].unique()))

f = df.copy()
if locos:
    f = f[f["机车号"].isin(locos)]
if devs:
    f = f[f["设备类别"].isin(devs)]
if stats:
    f = f[f["整改状态"].isin(stats)]

st.subheader(f"筛选结果：{len(f)} 条")

# ---- 图表 ----
left, right = st.columns(2)
with left:
    st.markdown("**按设备类别统计**")
    st.bar_chart(f["设备类别"].value_counts())
with right:
    st.markdown("**整改状态分布**")
    st.bar_chart(f["整改状态"].value_counts())

st.markdown("**每日问题趋势**")
st.line_chart(f.groupby("日期").size().rename("问题数"))

st.markdown("**问题明细**")
st.dataframe(f, use_container_width=True, hide_index=True)
