# 实验5 Scrapy 框架实践

《大数据采集与处理》实验 5：用 Scrapy 框架完成两个爬虫案例。

- 案例 1（教材 7.4 节，P178）：贝壳网房源信息爬取（武汉新房）
- 案例 2（教材 7.5 节，P185）：古诗文网《唐诗三百首》爬取

## 项目结构

```
spider_lab6/
├── scrapy.cfg
├── houses.csv                 # 案例1 输出：30 条房源
├── tangshi300.csv             # 案例2 输出：320 首诗
├── requirements.txt
├── README.md
└── shell_project/
    ├── __init__.py
    ├── items.py               # ShellsItem、TangshiItem
    ├── settings.py            # 全局配置
    ├── middlewares.py         # 脚手架自带，未修改
    ├── pipelines.py           # 两个 CSV Pipeline
    └── spiders/
        ├── __init__.py
        ├── shell.py           # 案例1：贝壳网
        └── gushiwen.py        # 案例2：古诗文网
```

## 环境

- Python 3.14.4（Windows 11）
- Scrapy 2.20.0（依赖 Twisted、lxml、parsel、itemadapter、w3lib 等）
- 安装：`python -m pip install -r requirements.txt`

## 运行

在项目根目录 `spider_lab6` 下执行（本机 `Scripts` 不在 PATH，所以用 `python -m scrapy`）：

```powershell
python -m scrapy list                 # 列出 gushiwen、shell 两个爬虫
python -m scrapy crawl shell          # 案例1，输出 houses.csv（约 30 条）
python -m scrapy crawl gushiwen       # 案例2，输出 tangshi300.csv（320 条，约 2.5 分钟）
```

> 爬虫名必须和类里的 `name` 一致：`name = "shell"`。写成 `crawl shells`
> 会得到 `KeyError: 'Spider not found: shells'`，这是爬虫加载阶段的错误。

## 案例 1：贝壳网房源信息（shell）

- 入口 `https://wh.fang.ke.com/loupan/pg1/`（武汉新房）。
- XPath 定位列表：`//ul[contains(@class, "resblock-list-wrapper")]/li[contains(@class, "resblock-list")]`，
  每页 10 个 `li`，共 703 条、71 页（`div.page-box` 的 `data-total-count`）。
- 每个 `li` 内取三个字段：
  - 楼盘名称 `div.resblock-name/h2/a.name/text()`
  - 楼盘地址 `a.resblock-location//text()`（用 `getall()` 后 `" ".join(split())` 拼起来）
  - 房价 `div.resblock-price//text()`（均价 + 总价；无价格时为“价格待定”）
- 未登录时最多只能翻到第 3 页，第 4 页会 302 到 `clogin.ke.com` 登录页，
  所以 `MAX_PAGES = 3`，一次运行采集 30 条并写入 `houses.csv`。
- 翻页：`scrapy.Request(BASE_URL.format(page=page+1), callback=self.parse, meta={"page": page+1}, dont_filter=True)`。

## 案例 2：古诗文网《唐诗三百首》（gushiwen）

- 入口 `http://www.bspider.top/gushiwen/ts/`（教材配套镜像）。
- 目录页 `div.typecont` 里每条 `span/a[contains(@href,"shiwenv_")]` 是一首诗，
  去重后共 320 首，用 `response.follow()` 跟进详情页 `parse_detail`。
- 详情页：`h1` 标题，`p.source` 里的两个 `a` 分别是作者与朝代，
  `div.contson` 取第 1 个的 `string(.)` 作正文（并压缩空白）。
- 字段：`TangshiItem(title, author, dynasty, content)`，共 320 条，写入 `tangshi300.csv`。
- 日志显示 2 次 `TCPTimedOutError` 均被 Scrapy 的 RETRY 自动重试成功（response 200 共 321 次）。

## 数据文件

| 文件 | 条数 | 字段 |
|---|---|---|
| houses.csv | 30 | 楼盘名称、楼盘地址、房价 |
| tangshi300.csv | 320 | 标题、作者、朝代、正文 |

两个 CSV 均为 UTF-8-SIG（带 BOM），Excel 直接打开不乱码。

## 报告

实验报告见工作区根目录：
`大数据采集与处理实验报告-5-吴林轩-112404150218-软件1242.docx`（附 .doc 与 PDF 预览）。
