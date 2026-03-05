"""
测试Claude API配置
"""
import os
from dotenv import load_dotenv
from anthropic import Anthropic

# 加载环境变量
load_dotenv()

def test_api():
    api_key = os.getenv("ANTHROPIC_API_KEY")

    print("=" * 50)
    print("Claude API 配置测试")
    print("=" * 50)

    if not api_key or api_key == "your_api_key_here":
        print("[X] 未配置API密钥")
        print("请在 .env 文件中配置 ANTHROPIC_API_KEY")
        return False

    print(f"[OK] API密钥已配置: {api_key[:20]}...")

    try:
        client = Anthropic(api_key=api_key)
        print("[OK] Anthropic客户端初始化成功")

        # 测试简单调用
        print("\n正在测试API调用...")
        # 尝试不同的模型名称（包括第三方网关可能使用的名称）
        models_to_try = [
            "claude-3-5-sonnet-20241022",
            "claude-3-sonnet-20240229",
            "claude-3-opus-20240229",
            "claude-3-haiku-20240307",
            "claude-2.1",
            "claude",
            "claude-v1",
            "anthropic/claude-3-sonnet",
            "gpt-4"  # 有些网关支持多个模型
        ]

        message = None
        working_model = None
        for model in models_to_try:
            try:
                print(f"尝试模型: {model}")
                message = client.messages.create(
                    model=model,
                    max_tokens=100,
                    messages=[
                        {"role": "user", "content": "请用一句话介绍你自己"}
                    ]
                )
                working_model = model
                print(f"[OK] 模型 {model} 可用！")
                break
            except Exception as model_error:
                error_msg = str(model_error)[:150]
                print(f"模型 {model} 不可用: {error_msg}")
                continue

        if not message:
            raise Exception("所有模型都不可用。这可能是第三方API网关，请联系API提供商获取正确的模型名称。")

        response = message.content[0].text
        print(f"[OK] API调用成功！")
        print(f"\nClaude回复: {response}")
        print(f"\n可用的模型名称: {working_model}")

        print("\n" + "=" * 50)
        print("[OK] 所有测试通过！AI扩写功能已就绪")
        print(f"请在代码中使用模型: {working_model}")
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
    test_api()
