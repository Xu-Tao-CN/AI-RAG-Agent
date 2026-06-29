from openai import OpenAI
import os

client = OpenAI(
    # 如果没有配置环境变量，请用阿里云百炼API Key替换：api_key="sk-xxx"
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url="https://ws-cadohhnjnxndgkxl.cn-beijing.maas.aliyuncs.com/compatible-mode/v1",
)

messages = [
    {"role": "user", "content": "你是谁"},
    {"role": "system", "content": "你是一个python编程专家，并且话多"}
]
response = client.chat.completions.create(
    model="qwen3.7-max",  # 您可以按需更换为其它深度思考模型
    messages=messages,
    extra_body={"enable_thinking": True},
    stream=True
)

for chunk in response:
    print(
        chunk.choices[0].delta.content,
        end=" ", #每段以“ ”分割
        flush=True #立刻刷新缓冲区
    )