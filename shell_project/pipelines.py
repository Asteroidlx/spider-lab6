# -*- coding: utf-8 -*-
"""Item Pipeline：把爬虫采集到的 Item 保存到 CSV 文件。

每个爬虫在 custom_settings 里只启用自己对应的 Pipeline，
所以这里的方法是 Scrapy 2.20 推荐的不带 spider 参数的写法。
"""

import csv

from itemadapter import ItemAdapter


class ShellCsvPipeline:
    """案例 1：贝壳网房源 → houses.csv"""

    def open_spider(self):
        # utf-8-sig 带 BOM，用 Excel 打开不乱码
        self.file = open("houses.csv", "w", newline="", encoding="utf-8-sig")
        self.writer = csv.writer(self.file)
        self.writer.writerow(["楼盘名称", "楼盘地址", "房价"])

    def process_item(self, item):
        adapter = ItemAdapter(item)
        self.writer.writerow([
            adapter.get("house"),
            adapter.get("address"),
            adapter.get("price"),
        ])
        return item

    def close_spider(self):
        self.file.close()


class TangshiCsvPipeline:
    """案例 2：古诗文网唐诗三百首 → tangshi300.csv"""

    def open_spider(self):
        self.file = open("tangshi300.csv", "w", newline="", encoding="utf-8-sig")
        self.writer = csv.writer(self.file)
        self.writer.writerow(["标题", "作者", "朝代", "正文"])

    def process_item(self, item):
        adapter = ItemAdapter(item)
        self.writer.writerow([
            adapter.get("title"),
            adapter.get("author"),
            adapter.get("dynasty"),
            adapter.get("content"),
        ])
        return item

    def close_spider(self):
        self.file.close()
