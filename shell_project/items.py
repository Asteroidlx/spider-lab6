# -*- coding: utf-8 -*-
"""Item 定义：用结构化字段封装爬取到的数据。

案例 1 贝壳网楼盘 → ShellsItem（house 楼盘名称 / address 楼盘地址 / price 房价）
案例 2 古诗文网唐诗 → TangshiItem（title 标题 / author 作者 / dynasty 朝代 / content 正文）
"""

from dataclasses import dataclass


@dataclass
class ShellsItem:
    """贝壳网房源信息（对应实验要求里的 ShellsItem: house、address、price）"""

    house: str = ""      # 楼盘名称
    address: str = ""    # 楼盘地址
    price: str = ""      # 房价


@dataclass
class TangshiItem:
    """古诗文网《唐诗三百首》中的一首诗"""

    title: str = ""      # 诗题
    author: str = ""     # 作者
    dynasty: str = ""    # 朝代
    content: str = ""    # 正文
