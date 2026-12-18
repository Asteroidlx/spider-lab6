# -*- coding: utf-8 -*-
"""案例1 贝壳网（武汉新房）房源信息爬取
运行：scrapy crawl shell
输出：houses.csv（楼盘名称、楼盘地址、房价）

说明：贝壳网未登录时第 4 页起会跳转登录页（clogin.ke.com），
      所以这里限制最多采集前 3 页，共 30 条房源。
"""

import math

import scrapy

from shell_project.items import ShellsItem

BASE_URL = "https://wh.fang.ke.com/loupan/pg{page}/"


class ShellSpider(scrapy.Spider):
    name = "shell"
    allowed_domains = ["wh.fang.ke.com", "wh.ke.com"]
    start_urls = ["https://wh.fang.ke.com/loupan/pg1/"]

    # 本爬虫只启用保存房源数据的 Pipeline
    custom_settings = {
        "ITEM_PIPELINES": {"shell_project.pipelines.ShellCsvPipeline": 300},
    }

    # 未登录时贝壳网最多只能翻到第 3 页（第 4 页会 302 到登录页）
    MAX_PAGES = 3

    def parse(self, response):
        """解析列表页：ul.resblock-list-wrapper 下每个 li.resblock-list 是一条房源"""
        page = response.meta.get("page", 1)
        items = response.xpath(
            '//ul[contains(@class, "resblock-list-wrapper")]/li[contains(@class, "resblock-list")]'
        )
        for li in items:
            # 楼盘名称：div.resblock-name 下 h2 里的 a.name 文本
            house = li.xpath(
                './/div[contains(@class, "resblock-name")]/h2/a[contains(@class, "name")]/text()'
            ).get()
            # 楼盘地址：a.resblock-location 的文本（含区/路/街道；内有 <i> 图标）
            addr_parts = li.xpath(
                './/a[contains(@class, "resblock-location")]//text()'
            ).getall()
            address = " ".join(" ".join(addr_parts).split())
            # 房价：div.resblock-price 内的全部文本（均价 + 总价）
            price_parts = li.xpath(
                './/div[contains(@class, "resblock-price")]//text()'
            ).getall()
            price = " ".join(" ".join(price_parts).split())

            yield ShellsItem(
                house=" ".join(house.split()) if house else "",
                address=address,
                price=price,
            )

        # 分页：page-box 的 data-total-count 是总条数（703），每页 10 条 → 共 71 页
        total = int(response.xpath(
            '//div[contains(@class, "page-box")]/@data-total-count').get() or 0)
        page_size = len(items) or 10
        total_pages = math.ceil(total / page_size)
        last_page = min(total_pages, self.MAX_PAGES)
        self.logger.info(
            "第 %d 页：本页 %d 条，总条数 %d，共 %d 页，本次最多采集 %d 页",
            page, len(items), total, total_pages, last_page,
        )
        if page < last_page:
            yield scrapy.Request(
                BASE_URL.format(page=page + 1),
                callback=self.parse,
                meta={"page": page + 1},
                dont_filter=True,
            )
