# -*- coding: utf-8 -*-
"""进阶版：用 ECharts 绘图。安装：pip install streamlit-echarts pyecharts"""
import streamlit as st
from pyecharts.charts import Bar, Pie, Line
from pyecharts import options as opts
from streamlit_echarts import st_pyecharts

from data_utils import load_data

st.set_page_config(page_title="安防视频日报看板（ECharts版）", page_icon="📈", layout="wide")
st.title("📈 安防视频日报看板 · ECharts 版")
st.caption("这一版保留了你熟悉的 ECharts 交互（悬浮提示、图例点击）")

df = load_data()

dev_counts = df["设备类别"].value_counts()
stat_counts = df["整改状态"].value_counts()


def draw_bar():
    c = (
        Bar()
        .add_xaxis(dev_counts.index.tolist())
        .add_yaxis("问题数", dev_counts.values.tolist(), itemstyle_opts=opts.ItemStyleOpts(color="#5470c6"))
        .set_global_opts(
            title_opts=opts.TitleOpts(title="按设备类别统计"),
            xaxis_opts=opts.AxisOpts(axislabel_opts=opts.LabelOpts(rotate=30)),
        )
    )
    return c


def draw_pie():
    c = (
        Pie()
        .add("", [list(z) for z in zip(stat_counts.index.tolist(), stat_counts.values.tolist())])
        .set_global_opts(title_opts=opts.TitleOpts(title="整改状态分布"))
        .set_series_opts(label_opts=opts.LabelOpts(formatter="{b}: {c}"))
    )
    return c


def draw_line():
    dates = [str(d)[:10] for d in df["日期"].unique()]
    dates.sort()
    values = [int((df["日期"].astype(str).str[:10] == d).sum()) for d in dates]
    c = (
        Line()
        .add_xaxis(dates)
        .add_yaxis("问题数", values, is_smooth=True)
        .set_global_opts(title_opts=opts.TitleOpts(title="每日问题趋势"))
    )
    return c


col1, col2 = st.columns(2)
with col1:
    st_pyecharts(draw_bar(), height="420px")
with col2:
    st_pyecharts(draw_pie(), height="420px")
st_pyecharts(draw_line(), height="380px")
