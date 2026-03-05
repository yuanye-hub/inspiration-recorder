"""
列出可用的Gemini模型
"""
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

print("可用的Gemini模型：")
print("=" * 50)

try:
    models = client.models.list()
    for model in models:
        print(f"- {model.name}")
        if hasattr(model, 'supported_generation_methods'):
            print(f"  支持的方法: {model.supported_generation_methods}")
except Exception as e:
    print(f"错误: {e}")
