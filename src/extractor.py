"""
金句提取模块
从文章/视频文本中提取有传播力的金句
"""

import requests
from bs4 import BeautifulSoup
from openai import OpenAI

class QuoteExtractor:
    def __init__(self, config):
        self.config = config
        ai_config = config.get("ai", {})
        self.client = OpenAI(
            api_key=ai_config.get("api_key", ""),
            base_url=ai_config.get("base_url") or None
        )
        self.model = ai_config.get("model", "gpt-4o-mini")

    def fetch_url(self, url):
        """抓取网页内容"""
        headers = {"User-Agent": "Mozilla/5.0"}
        resp = requests.get(url, headers=headers, timeout=30)
        soup = BeautifulSoup(resp.text, "html.parser")

        # 移除script和style
        for tag in soup(["script", "style"]):
            tag.decompose()

        return soup.get_text(separator="\n", strip=True)

    def extract(self, content, count=4, style="punchy"):
        """提取金句"""
        style_map = {
            "punchy": "有冲击力的、戳中痛点的",
            "gentle": "温和的、治愈系的",
            "witty": "机智的、有幽默感的"
        }

        prompt = f"""请从以下内容中提取{count}个最有传播力的金句。

要求：
1. 每句控制在25字以内
2. 风格：{style_map.get(style, style)}
3. 让读者产生"说的就是我"的共鸣
4. 用反差、对比、反问制造情绪冲击
5. 不要照搬原文，要改写成更精炼的表达

原文内容：
{content}

请直接输出{count}个金句，每行一个，不要编号："""

        response = self.client.chat.completions.create(
            model=self.model,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.8
        )

        quotes = response.choices[0].message.content.strip().split("\n")
        return [q.strip() for q in quotes if q.strip()][:count]
