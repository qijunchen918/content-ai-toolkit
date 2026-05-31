"""
文案改写模块
将素材改写成适合不同平台的风格
"""

from openai import OpenAI

class ContentRewriter:
    def __init__(self, config):
        self.config = config
        ai_config = config.get("ai", {})
        self.client = OpenAI(
            api_key=ai_config.get("api_key", ""),
            base_url=ai_config.get("base_url") or None
        )
        self.model = ai_config.get("model", "gpt-4o-mini")
        self.audience = config.get("audience", {})

    def rewrite(self, content, style="xiaolvshu"):
        """改写文案"""
        style_prompts = {
            "xiaolvshu": """
你是小绿书爆款文案写手。目标受众：25-40岁想改变但迷茫的上班族。

写作要求：
1. 标题20字以内，带情绪词（戳到/治好/救了/扎心）
2. 开头3行抓人（一个观点/一个问题/一个场景）
3. 口语化，像朋友聊天，不说教
4. 短句为主，一段最多3行
5. 适当emoji但不过度
6. 结尾给一个可执行的小行动（💡开头）
7. 最后一句总结金句
""",
            "gongzhonghao": """
你是公众号深度文章写手。

写作要求：
1. 标题引发好奇
2. 开头用故事或问题引入
3. 逻辑清晰，层层递进
4. 有深度思考但不说教
5. 适当用小标题分段
6. 结尾升华但不鸡汤
""",
            "video": """
你是短视频脚本写手。

写作要求：
1. 前3秒必须抓人（反常识/提问/冲突）
2. 口语化，像在跟朋友说话
3. 每句话不超过15个字
4. 有节奏感，有停顿
5. 结尾留悬念或引导互动
6. 总时长控制在60秒内
"""
        }

        prompt = f"""{style_prompts.get(style, style_prompts['xiaolvshu'])}

请根据以上要求，改写以下内容：

{content}
"""

        response = self.client.chat.completions.create(
            model=self.model,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7
        )

        return response.choices[0].message.content
