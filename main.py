#!/usr/bin/env python3
"""
AI Content Toolkit - AI内容创作工具包
面向中文内容创作者的全流程AI辅助工具
"""

import click
import yaml
from rich.console import Console
from rich.markdown import Markdown
from src.extractor import QuoteExtractor
from src.rewriter import ContentRewriter
from src.adapter import PlatformAdapter

console = Console()

def load_config():
    with open("config.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)

@click.group()
def cli():
    """AI Content Toolkit - AI内容创作工具包"""
    pass

@cli.command()
@click.option("--url", help="文章链接")
@click.option("--text", help="直接输入文本")
@click.option("--count", default=4, help="提取金句数量")
@click.option("--style", default="punchy", help="风格：punchy/gentle/witty")
def extract(url, text, count, style):
    """从文章中提取金句"""
    config = load_config()
    extractor = QuoteExtractor(config)

    if url:
        console.print(f"📥 正在抓取文章: {url}", style="bold blue")
        content = extractor.fetch_url(url)
    elif text:
        content = text
    else:
        console.print("❌ 请提供 --url 或 --text 参数", style="bold red")
        return

    console.print("🔍 正在提取金句...", style="bold blue")
    quotes = extractor.extract(content, count=count, style=style)

    console.print("\n📌 提取结果：", style="bold green")
    for i, quote in enumerate(quotes, 1):
        console.print(f"  {i}. {quote}")

@cli.command()
@click.option("--input", "input_file", help="输入文件路径")
@click.option("--text", help="直接输入文本")
@click.option("--style", default="xiaolvshu", help="目标风格：xiaolvshu/gongzhonghao/video")
def rewrite(input_file, text, style):
    """改写文案"""
    config = load_config()
    rewriter = ContentRewriter(config)

    if input_file:
        with open(input_file, "r", encoding="utf-8") as f:
            content = f.read()
    elif text:
        content = text
    else:
        console.print("❌ 请提供 --input 或 --text 参数", style="bold red")
        return

    console.print(f"✍️ 正在改写为{style}风格...", style="bold blue")
    result = rewriter.rewrite(content, style=style)

    console.print("\n📝 改写结果：", style="bold green")
    console.print(Markdown(result))

@cli.command()
@click.option("--input", "input_file", help="输入文件路径")
@click.option("--platforms", default="wechat,xiaohongshu", help="目标平台，逗号分隔")
def adapt(input_file, platforms):
    """多平台适配"""
    config = load_config()
    adapter = PlatformAdapter(config)

    with open(input_file, "r", encoding="utf-8") as f:
        content = f.read()

    platform_list = [p.strip() for p in platforms.split(",")]

    for platform in platform_list:
        console.print(f"\n📱 适配 {platform}:", style="bold blue")
        result = adapter.adapt(content, platform=platform)
        console.print(Markdown(result))
        console.print("---")

if __name__ == "__main__":
    cli()
