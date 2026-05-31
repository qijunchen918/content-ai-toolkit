# 🛠️ AI Content Toolkit | AI内容创作工具包

[English](#english) | [中文](#中文)

---

## 中文

### 这是什么？

一个面向中文内容创作者的 AI 工具包，帮助自媒体博主高效完成内容制作全流程：

- 📝 **金句提取** — 从文章/视频中提炼有传播力的金句
- ✍️ **文案改写** — 将素材改写成适合不同平台的风格
- 📱 **多平台适配** — 小绿书、公众号、视频号一键适配
- 🔍 **素材搜集** — 从多个平台自动搜集优质素材

### 适用人群

- 小红书/小绿书博主
- 公众号运营者
- 短视频创作者
- 个人IP打造者

### 快速开始

```bash
# 克隆项目
git clone https://github.com/qijunchen918/ai-content-toolkit.git
cd ai-content-toolkit

# 安装依赖
pip install -r requirements.txt

# 配置 API Key
cp config.example.yaml config.yaml
# 编辑 config.yaml 填入你的 API Key

# 运行
python main.py --help
```

### 使用示例

```bash
# 从文章链接提取金句
python main.py extract --url "https://example.com/article" --count 4

# 改写文案（适合小绿书风格）
python main.py rewrite --input "素材.txt" --style xiaolvshu

# 生成多平台版本
python main.py adapt --input "文案.txt" --platforms wechat,xiaohongshu,video
```

### 项目结构

```
ai-content-toolkit/
├── main.py              # 主入口
├── config.example.yaml  # 配置模板
├── requirements.txt     # 依赖
├── src/
│   ├── extractor.py     # 金句提取模块
│   ├── rewriter.py      # 文案改写模块
│   ├── adapter.py       # 多平台适配模块
│   └── prompts/         # 提示词模板
│       ├── extract.md
│       ├── rewrite_xiaolvshu.md
│       └── rewrite_gongzhonghao.md
└── examples/
    └── demo.md
```

### 支持的AI模型

| 模型 | 支持状态 | 说明 |
|------|---------|------|
| OpenAI GPT-4 | ✅ | 推荐，效果最好 |
| DeepSeek | ✅ | 免费额度，性价比高 |
| Kimi | ✅ | 中文理解强 |
| MiMo | ✅ | 小米模型，免费额度 |
| Claude | ✅ | Anthropic模型 |

### License

MIT

---

## English

### What is this?

An AI-powered content creation toolkit for Chinese content creators. Automates the full workflow from material collection to multi-platform publishing.

### Features

- 📝 **Quote Extraction** — Extract viral quotes from articles/videos
- ✍️ **Content Rewriting** — Adapt content for different platform styles
- 📱 **Multi-Platform** — Auto-adapt for WeChat, Xiaohongshu, Video
- 🔍 **Material Search** — Auto-collect quality content from multiple sources

### Quick Start

```bash
git clone https://github.com/qijunchen918/ai-content-toolkit.git
cd ai-content-toolkit
pip install -r requirements.txt
cp config.example.yaml config.yaml
python main.py --help
```

### License

MIT
