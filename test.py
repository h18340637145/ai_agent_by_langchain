from sys import prefix
# from tkinter.scrolledtext import example

from langchain_core.prompts import ChatPromptTemplate, PromptTemplate
from langchain_core.prompts import ChatMessagePromptTemplate

system_template = ChatMessagePromptTemplate.from_template(
    template="你是一位{role}专家，擅长回答{domain}领域的问题。",
    role="system",
)

human_template = ChatMessagePromptTemplate.from_template(
    template="用户问题：{question}",
    role="human",
)

chat_prompt = ChatPromptTemplate.from_messages([
    system_template,
    human_template,
])

messages = chat_prompt.format_messages(
    role="技术",
    domain="Web开发",
    question="如何构建一个基于Vue的前端应用？"
)

print(messages)

"""
[
  ChatMessage(content='你是一位技术专家，擅长回答Web开发领域的问题。', additional_kwargs={}, response_metadata={}, role='system'),
  ChatMessage(content='用户问题：如何构建一个基于Vue的前端应用？', additional_kwargs={}, response_metadata={}, role='human')
]
"""

# 4. 例子模板
from langchain_core.prompts import FewShotPromptTemplate

example_template = "输入：{input}\n输出：{output}"
examples = [
    {"input":"将hello翻译为中文", "output":"你好"},
    {"input": "将goodbye翻译为中文", "output": "再见"},
]

few_shot_template = FewShotPromptTemplate(
    examples=examples,
    example_prompt = PromptTemplate.from_template(example_template),  # example 按照这个模板填写
    prefix="请将以下英文翻译为中文：",  # prompt的第一行
    suffix="输入：{text}\n输出：",   # 每个例子的格式 ，内容按照example中的每一项进行填充
    input_variables=["text"], # 真是提问时 输入的变量。上面都是模板和例子
)

# 请将以下英文翻译为中文:
# 输入：
# 输出：
#
# 输入：
# 输出：
#

# 格式化填充
formatted_template = few_shot_template.format(text="thank you")
print(formatted_template)

# llm.invoke(formatted_template)