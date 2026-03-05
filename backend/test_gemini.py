"""
测试Gemini API配置
"""
import os
from dotenv import load_dotenv
from google import genai

# 加载环境变量
load_dotenv()

def test_gemini():
    api_key = os.getenv("GEMINI_API_KEY")

    print("=" * 50)
    print("Gemini API 配置测试")
    print("=" * 50)

    if not api_key or api_key == "your_api_key_here":
        print("[X] 未配置Gemini API密钥")
        print("请在 .env 文件中配置 GEMINI_API_KEY")
        return False

    print(f"[OK] API密钥已配置: {api_key[:20]}...")

    try:
        client = genai.Client(api_key=api_key)
        print("[OK] Gemini客户端初始化成功")

        # 测试简单调用
        print("\n正在测试API调用...")
        response = client.models.generate_content(
            model='models/gemini-2.5-flash',
            contents='请用一句话介绍你自己'
        )

        print(f"[OK] API调用成功！")
        print(f"\nGemini回复: {response.text}")

        print("\n" + "=" * 50)
        print("[OK] 所有测试通过！AI扩写功能已就绪")
        print("使用模型: gemini-2.5-flash (免费)")
        print("=" * 50)
        return True

    except Exception as e:
        print(f"\n[X] API调用失败: {e}")
        print("\n可能的原因：")
        print("1. API密钥无效或已过期")
        print("2. 网络连接问题")
        print("3. API配额已用完")
        return False

if __name__ == "__main__":
    test_gemini()
