# -*- coding: utf-8 -*-
"""
AI 代码优化助手（适用于 Nagara/OpenAI 代理）
功能：
- 读取本地 Python 文件
- 调用 AI 模型优化代码
- 输出或保存优化后的代码
"""

import os
import json
from openai import OpenAI

# -----------------------------
# 配置部分
# -----------------------------
base_url="https://nagara.top/v1",
api_key="sk-4IclJuXSNMeAsgrqfz0UNThFViwH4jV9KVQ49GAqcutm7yLsb75ewFQNxXFcALsq"
MODEL = "claude-opus-4-6"  # 支持的模型
TEMPERATURE = 0.3
MAX_TOKENS = 500

# 需要优化的文件路径
FILE_PATH = "D:\pythonprojects\collect_airportnodes"
SAVE_PATH = "D:\pythonprojects\collect_airportnodes-1"  # 优化后的文件保存路径

# -----------------------------
# 初始化客户端
# -----------------------------
client = OpenAI(
    api_key=api_key,
    base_url=base_url
)

# -----------------------------
# 读取代码文件
# -----------------------------
with open(FILE_PATH, "r", encoding="utf-8") as f:
    original_code = f.read()

# -----------------------------
# 构建提示
# -----------------------------
prompt = f"""
你是 Python 代码优化专家。
请优化下面这段代码，使其更简洁、高效，并保留原有功能。
保留原有变量名，并增加必要注释。

代码：
{original_code}
"""

# -----------------------------
# 调用 AI 接口
# -----------------------------
try:
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": "你是 Python 代码优化专家。"},
            {"role": "user", "content": prompt}
        ],
        temperature=TEMPERATURE,
        max_tokens=MAX_TOKENS
    )

    # Nagara 代理有时返回字符串，需要解析 JSON
    if isinstance(response, str):
        data = json.loads(response)
    else:
        data = response

    optimized_code = data["choices"][0]["message"]["content"]

    # -----------------------------
    # 输出优化后的代码
    # -----------------------------
    print("=== 优化后的代码 ===\n")
    print(optimized_code)

    # 保存到新文件
    with open(SAVE_PATH, "w", encoding="utf-8") as f:
        f.write(optimized_code)

    print(f"\n优化后的代码已保存到 {SAVE_PATH}")

except Exception as e:
    print("调用 AI 接口失败:", e)