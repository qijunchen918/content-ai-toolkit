"""
多平台适配模块
将内容自动适配到不同平台的格式和风格
"""

from openai import OpenAI

class PlatformAdapter:
    def __init__(self, config):
        self.config = config
        ai_config = config.get("ai", {})
        self.client = OpenAI(
            api_key=ai_config.get("api_key", ""),
            base_url=ai_config.get("base_url") or None
        )
        self.model = ai_config.get("model", "gpt-4o-mini")

    def adapt(self, content, platform="wechat"):
        """适配到指定平台"""
        platform_rules = {
            "wechat": """
微信公众号格式要求：
- 标题：18-22字，有吸引力
- 正文：1500-2500字
- 段落短小，每段3-4行
- 适当加粗重点
- 结尾引导关注/点赞
""",
            "xiaohongshu": """
小红书格式要求：
- 标题：带emoji，20字以内
- 正文：300-800字
- 多用emoji分段
- 口语化、亲切感
- 结尾引导收藏/关注
- 加上相关话题标签
""",
            "video": """
视频号脚本格式要求：
- 开头3秒钩子
- 每句话≤15字
- 总字数300字以内（约60秒）
- 有停顿标记（...）
- 结尾引导点赞/转发
"""
        }

        prompt = f"""请将以下内容适配到{platform}平台：

{platform_rules.get(platform, '')}

原始内容：
{content}

请输出适配后的完整内容："""

        response = self.client.chat.completions.create(
            model=self.model,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7
        )

        return response.choices[0].message.content
