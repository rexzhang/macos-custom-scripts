import subprocess
import sys
import json


def get_clipboard() -> str:
    return subprocess.check_output("pbpaste", shell=True).decode("utf-8")


def set_clipboard(text: str) -> None:
    process = subprocess.Popen(["pbcopy"], stdin=subprocess.PIPE)
    process.communicate(input=text.encode("utf-8"))


def process_action(cmd: str, content: str) -> str:
    if cmd == "json":
        # 格式化 JSON
        try:
            parsed = json.loads(content)
            formatted = json.dumps(parsed, indent=4, ensure_ascii=False)
            set_clipboard(formatted)
            return "✅ JSON 已格式化并存入剪贴板"
        except:
            return "❌ 错误：剪贴板内容不是有效的 JSON"

    elif cmd == "md":
        # 将简单的列表文本转为 Markdown 任务列表
        lines = content.split("\n")
        md_lines = [f"- [ ] {line}" if line.strip() else "" for line in lines]
        set_clipboard("\n".join(md_lines))
        return "✅ 已转换为 Markdown 任务列表"

    elif cmd == "len":
        # 统计字符数
        return f"📊 统计：{len(content)} 个字符 / {len(content.split())} 个单词"

    return f"⚠️ 未知命令。支持：json, md, len, 当前命令为{cmd}"


def return_multi_line_text() -> None:
    results = [
        {"title": "第一条信息", "subtitle": "这里是摘要 A", "value": "ID_001"},
        {"title": "第二条信息", "subtitle": "这里是摘要 B", "value": "ID_002"},
    ]
    print(json.dumps(results))


def multi_parts_text() -> str:
    return "第一部分|第二部分|第三部分"


def generate_report() -> str:
    # 使用 Markdown 语法构建多行文本
    report = [
        "# 📊 任务处理报告",
        "---",
        "### 1. 基础信息",
        "- **状态**: ✅ 已完成",
        "- **耗时**: 1.2s",
        "",
        "### 2. 详细数据",
        "| 项目 | 原始值 | 结果 |",
        "| :--- | :--- | :--- |",
        "| 文本长度 | 120 | 240 |",
        "| 压缩比 | 100% | 50% |",
        "",
        "> 注：此数据由 Python 引擎实时生成。",
    ]
    return "\n".join(report)


if __name__ == "__main__":
    # 获取 Spotlight 传来的动作指令 (argv[1])
    action = sys.argv[1].lower() if len(sys.argv) > 1 else ""

    # 获取剪贴板当前内容
    current_clip = get_clipboard()

    if not current_clip.strip():
        print("Empty Clipboard: 剪贴板为空")
    else:
        # 执行逻辑并输出给 Spotlight 显示
        # print(process_action(action, current_clip))
        return_multi_line_text()
        # print(multi_parts_text())
        # print(generate_report())
