# 安防视频日报整改看板（Streamlit 示例）

一个可直接运行的迷你看板，把 Excel 整改表变成交互式仪表盘。**不用写前端 JS，不用生成中间 json/js 文件，改完 Excel 刷新页面即可。**

## 它解决什么问题

| 你现在的流程 | 用这个项目后 |
| --- | --- |
| 改 Excel → 双击 bat → 生成 `dashboard_data.js` → 刷新浏览器 | 改 Excel → 刷新浏览器 |
| Flask + JS 手写图表和筛选 | 纯 Python 十几行搞定 |
| 图表交互要自己调 | Streamlit 自带筛选、悬浮、下载 |

## 快速开始（Windows）

```bash
pip install -r requirements.txt
```

然后**双击 `一键启动.bat`**，浏览器自动打开看板。

> 没放 Excel 也能跑：`data_utils.py` 内置了 160 条示例数据（29 台机车、12 个设备类别），clone 下来直接看效果。

## 换成你自己的数据

1. 把你的整改表另存为 `data/整改表.xlsx`
2. 保证包含这些列：**日期、机车号、设备类别、问题分类、问题描述、责任车间、整改状态**
3. 刷新浏览器即可（如果没自动更新，点右上角 Rerun）

列名不一致时，改 `data_utils.py` 里 `load_data()` 的列名映射即可。

## 文件说明

| 文件 | 作用 |
| --- | --- |
| `app.py` | 主看板（指标卡 + 筛选 + 柱状图/折线图 + 明细表） |
| `app_echarts.py` | 进阶版，用你熟悉的 ECharts 绘图，交互更强 |
| `data_utils.py` | 数据加载 + 示例数据生成 |
| `generate_sample_data.py` | 生成示例 Excel 到 `data/整改表.xlsx` |
| `一键启动.bat` | 双击启动（符合你的习惯） |
| `requirements.txt` | 依赖清单 |

## 运行 ECharts 版

```bash
python -m streamlit run app_echarts.py
```

或把 `一键启动.bat` 里的 `app.py` 改成 `app_echarts.py`。

## 下一步可以做的

- 接入你现有的「碎修数据同步管道」，把同步结果直接喂给看板
- 加登录鉴权（`streamlit-authenticator`）给车间同事用
- 部署到内网服务器，替代本机 bat 刷新流程
