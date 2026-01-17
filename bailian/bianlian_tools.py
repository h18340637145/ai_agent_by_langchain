from langchain_openai import ChatOpenAI
from pydantic import SecretStr
from langchain_core.prompts import PromptTemplate

llm = ChatOpenAI(
    model="qwen-max-latest",
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
    api_key=SecretStr("sk-26f1c32676ba49578929fc07e082d536"),
    streaming=True,
)
print(llm)

# resp = llm.invoke("use langchain_opeai ChatOpenAI")
# print(resp)

# # 流式返回
# resp = llm.stream("100 + 100 = ?")
#
# for chunk in resp:
#     print(chunk, end="")


# # 2. 使用prompttemplate
# prompt_template = PromptTemplate.from_template("今天{something}真不错啊")
# print(prompt_template)
# # 对template中的变量赋值。 使用format
# prompt = prompt_template.format(something="天气")
# print(prompt)

# # 最常用的ChatPromptTemplate≈
# from langchain_core.prompts import ChatPromptTemplate
#
# messages = [
#     ("system", "你是一个{role}专家,擅长解决{domain}"),
#     ("user", "{question}")
# ]
# chat_prompt = ChatPromptTemplate.from_messages(messages=messages)
# prompt = chat_prompt.format(
#     role="编程",
#     domain="C++",
#     question="std::stringstream 的用法是什么"
# )
# res = llm.invoke(prompt)
# print(res)

# 3. ChatMessagePromptTemplate   更长的对话,对ChatPromptTemplate的各个角色进行抽象，变量控制
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.prompts import ChatMessagePromptTemplate

system_prompt = ChatMessagePromptTemplate.from_template(
    template="你是一个{role}专家,擅长解决{domain}",
    role="system"
)

user_prompt = ChatMessagePromptTemplate.from_template(
    template="用户问题：{question}",
    role="human"
)

# system_prompt = ChatMessagePromptTemplate.from_template(
#     template="你是一个{role}领域的专家，在{domain}方面很擅长",
#     role="system"
# )
# print(system_prompt)
#
# user_prompt = ChatMessagePromptTemplate.from_template(
#     template="关于{question},你知道多少",
#     role="human"
# )
chat_prompt = ChatPromptTemplate.from_messages([
    system_prompt,
    user_prompt,
])
messages = chat_prompt.format_messages(
    role="编程",
    domain="C++",
    question="std::stringstream 的用法是什么",
)
print(messages)
# res = llm.invoke(prompt)
# print(res)



