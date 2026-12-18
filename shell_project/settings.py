# -*- coding: utf-8 -*-
# Scrapy settings for shell_project project（实验5 Scrapy 框架实践）

BOT_NAME = "shell_project"

SPIDER_MODULES = ["shell_project.spiders"]
NEWSPIDER_MODULE = "shell_project.spiders"

ADDONS = {}

# 教学实验直接采集页面，不读 robots.txt
ROBOTSTXT_OBEY = False

# 并发与限速：对目标站礼貌抓取
CONCURRENT_REQUESTS = 8
CONCURRENT_REQUESTS_PER_DOMAIN = 4
DOWNLOAD_DELAY = 0.25
RANDOMIZE_DOWNLOAD_DELAY = True

# 用浏览器 User-Agent 模拟正常访问
USER_AGENT = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
              "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")

# 默认请求头
DEFAULT_REQUEST_HEADERS = {
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "zh-CN,zh;q=0.9",
}

# 请求失败重试
RETRY_ENABLED = True
RETRY_TIMES = 3

# 关闭 Telnet 控制台
TELNETCONSOLE_ENABLED = False

# Item Pipeline：把采集到的 Item 写入 CSV 文件
ITEM_PIPELINES = {
    "shell_project.pipelines.ShellCsvPipeline": 300,
    "shell_project.pipelines.TangshiCsvPipeline": 310,
}

# 编码与日志
FEED_EXPORT_ENCODING = "utf-8"
LOG_LEVEL = "INFO"

# Scrapy 2.20 默认设置（保留模板项）
DOWNLOADER_MIDDLEWARE_RESPONSE_EXCEPTIONS = True
FEED_MODE = "create"
