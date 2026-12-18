# -*- coding: utf-8 -*-
"""案例2 古诗文网《唐诗三百首》爬取
运行：scrapy crawl gushiwen
输出：tangshi300.csv（标题、作者、朝代、正文）
"""

import scrapy

from shell_project.items import TangshiItem


class GushiwenSpider(scrapy.Spider):
    name = "gushiwen"
    allowed_domains = ["www.bspider.top"]
    start_urls = ["http://www.bspider.top/gushiwen/ts/"]

    # 本爬虫只启用保存唐诗数据的 Pipeline
    custom_settings = {
        "ITEM_PIPELINES": {"shell_project.pipelines.TangshiCsvPipeline": 310},
    }

    def parse(self, response):
        """解析目录页：div.typecont 里的 span/a 是一首诗，按小节（五言绝句…）顺序排列"""
        seen = set()
        links = response.xpath(
            '//div[contains(@class, "typecont")]//span/a[contains(@href, "shiwenv_")]'
        )
        self.logger.info("目录页共 %d 首诗", len(links))
        for a in links:
            title = (a.xpath('./text()').get() or "").strip()
            href = a.xpath('./@href').get()
            if not href or href in seen:
                continue
            seen.add(href)
            yield response.follow(
                href, callback=self.parse_detail, cb_kwargs={"list_title": title}
            )

    def parse_detail(self, response, list_title=""):
        """解析详情页：h1 标题、p.source 作者与朝代、div.contson 正文"""
        title = (response.xpath('//h1//text()').get() or list_title).strip()
        source = response.xpath('//p[contains(@class, "source")]')
        author = (source.xpath('.//a[1]/text()').get() or "").strip()
        dynasty = (source.xpath('.//a[2]/text()').get() or "").strip()
        content = response.xpath(
            '//div[contains(@class, "contson")][1]').xpath('string(.)').get() or ""
        content = " ".join(content.split())

        yield TangshiItem(
            title=title,
            author=author,
            dynasty=dynasty,
            content=content,
        )
