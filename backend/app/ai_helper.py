"""
AI辅助功能模块
提供智能标签生成、内容分析等功能
"""
import re
import os
from typing import List, Set, Optional
from anthropic import Anthropic
from google import genai

class AIHelper:
    """AI辅助工具类"""

    # 预定义的关键词库
    KEYWORDS = {
        "background": ["世界观", "背景", "设定", "历史", "文化", "社会"],
        "character": ["人物", "角色", "性格", "外貌", "特征", "身份"],
        "quote": ["名言", "金句", "台词", "语录", "格言"],
        "plot": ["情节", "剧情", "故事", "发展", "转折", "冲突"],
        "scene": ["场景", "环境", "地点", "氛围", "描写"],
        "dialogue": ["对话", "交流", "谈话", "问答"],
    }

    @staticmethod
    def _get_anthropic_client() -> Optional[Anthropic]:
        """获取Anthropic客户端"""
        api_key = os.getenv("ANTHROPIC_API_KEY")
        if api_key and api_key != "your_api_key_here":
            try:
                return Anthropic(api_key=api_key)
            except Exception as e:
                print(f"初始化Anthropic客户端失败: {e}")
                return None
        return None

    @staticmethod
    def _get_gemini_client():
        """获取Gemini客户端"""
        api_key = os.getenv("GEMINI_API_KEY")
        if api_key and api_key != "your_api_key_here":
            try:
                return genai.Client(api_key=api_key)
            except Exception as e:
                print(f"初始化Gemini客户端失败: {e}")
                return None
        return None

    @staticmethod
    def extract_keywords(text: str, max_keywords: int = 5) -> List[str]:
        """从文本中提取关键词"""
        # 简单的关键词提取：找出高频词汇
        words = re.findall(r'[\u4e00-\u9fa5]+', text)
        word_freq = {}
        for word in words:
            if len(word) >= 2:
                word_freq[word] = word_freq.get(word, 0) + 1

        sorted_words = sorted(word_freq.items(), key=lambda x: x[1], reverse=True)
        return [word for word, _ in sorted_words[:max_keywords]]

    @staticmethod
    def suggest_type(title: str, content: str) -> str:
        """根据标题和内容建议灵感类型"""
        text = title + " " + content

        type_scores = {}
        for type_name, keywords in AIHelper.KEYWORDS.items():
            score = sum(1 for keyword in keywords if keyword in text)
            type_scores[type_name] = score

        suggested_type = max(type_scores.items(), key=lambda x: x[1])
        return suggested_type[0] if suggested_type[1] > 0 else "other"

    @staticmethod
    def auto_generate_tags(title: str, content: str, inspiration_type: str) -> str:
        """自动生成标签"""
        keywords = AIHelper.extract_keywords(title + " " + content)

        type_keywords = AIHelper.KEYWORDS.get(inspiration_type, [])
        matched_keywords = [kw for kw in type_keywords if kw in title or kw in content]

        all_tags = list(set(keywords + matched_keywords))
        return ", ".join(all_tags[:5])

    @staticmethod
    def expand_content(title: str, content: str, inspiration_type: str) -> str:
        """AI扩写内容 - 智能扩写"""

        # 提取关键词用于扩写
        keywords = AIHelper.extract_keywords(content, max_keywords=10)

        # 根据不同类型生成更智能的扩写
        if inspiration_type == "character":
            expanded = f"# {title}\n\n"
            expanded += f"## 原始灵感\n{content}\n\n"
            expanded += f"## 角色详细设定\n\n"

            expanded += f"### 1. 基本信息\n"
            expanded += f"**核心设定**：{content}\n\n"
            expanded += f"**关键特质**：{', '.join(keywords[:5]) if keywords else '待补充'}\n\n"

            expanded += f"### 2. 外貌特征\n"
            expanded += f"- 整体印象：（根据角色性格描述外貌风格）\n"
            expanded += f"- 标志性特征：（最让人印象深刻的外貌特点）\n"
            expanded += f"- 穿着风格：（日常着装偏好）\n\n"

            expanded += f"### 3. 性格特点\n"
            expanded += f"- 主要性格：{content.split('，')[0] if '，' in content else content}\n"
            expanded += f"- 优点：（性格中的闪光点）\n"
            expanded += f"- 缺点：（性格中的不足）\n"
            expanded += f"- 特殊癖好：（独特的习惯或爱好）\n\n"

            expanded += f"### 4. 背景故事\n"
            expanded += f"- 出身背景：（家庭、成长环境）\n"
            expanded += f"- 重要经历：（塑造性格的关键事件）\n"
            expanded += f"- 转折点：（人生的重要转变）\n\n"

            expanded += f"### 5. 能力与特长\n"
            expanded += f"- 核心能力：（最擅长的技能）\n"
            expanded += f"- 隐藏天赋：（尚未完全展现的潜力）\n"
            expanded += f"- 成长空间：（未来可能的发展方向）\n\n"

            expanded += f"### 6. 人际关系\n"
            expanded += f"- 重要关系：（与其他角色的联系）\n"
            expanded += f"- 社交风格：（如何与他人相处）\n"
            expanded += f"- 情感状态：（当前的情感处境）\n\n"

        elif inspiration_type == "plot":
            expanded = f"# {title}\n\n"
            expanded += f"## 原始灵感\n{content}\n\n"
            expanded += f"## 情节详细展开\n\n"

            expanded += f"### 1. 故事起因\n"
            expanded += f"**核心事件**：{content}\n\n"
            expanded += f"- 时间地点：（故事发生的时空背景）\n"
            expanded += f"- 初始状态：（事件发生前的情况）\n"
            expanded += f"- 触发因素：（导致事件发生的原因）\n\n"

            expanded += f"### 2. 情节发展\n"
            expanded += f"- 第一阶段：（事件开始后的初步反应）\n"
            expanded += f"- 第二阶段：（矛盾逐渐升级）\n"
            expanded += f"- 第三阶段：（情况变得复杂）\n\n"

            expanded += f"### 3. 冲突高潮\n"
            expanded += f"- 核心冲突：（最激烈的矛盾点）\n"
            expanded += f"- 关键选择：（主角面临的重要决定）\n"
            expanded += f"- 紧张时刻：（最扣人心弦的场景）\n\n"

            expanded += f"### 4. 意外转折\n"
            expanded += f"- 转折点：（出乎意料的变化）\n"
            expanded += f"- 新的发现：（揭示的真相或秘密）\n"
            expanded += f"- 局势逆转：（形势的重大改变）\n\n"

            expanded += f"### 5. 结局走向\n"
            expanded += f"- 问题解决：（冲突如何化解）\n"
            expanded += f"- 角色成长：（主角的变化）\n"
            expanded += f"- 后续影响：（事件的长远影响）\n\n"

        elif inspiration_type == "background":
            expanded = f"# {title}\n\n"
            expanded += f"## 原始灵感\n{content}\n\n"
            expanded += f"## 世界观详细设定\n\n"

            expanded += f"### 1. 世界概况\n"
            expanded += f"**核心设定**：{content}\n\n"
            expanded += f"**世界特色**：{', '.join(keywords[:5]) if keywords else '待补充'}\n\n"

            expanded += f"### 2. 历史渊源\n"
            expanded += f"- 世界起源：（这个世界如何诞生）\n"
            expanded += f"- 重要纪元：（历史上的关键时期）\n"
            expanded += f"- 传说故事：（流传的神话或传说）\n\n"

            expanded += f"### 3. 地理环境\n"
            expanded += f"- 地形地貌：（主要的地理特征）\n"
            expanded += f"- 气候特点：（天气和季节变化）\n"
            expanded += f"- 重要地点：（关键的城市或区域）\n\n"

            expanded += f"### 4. 社会结构\n"
            expanded += f"- 政治体系：（权力如何运作）\n"
            expanded += f"- 阶层划分：（社会等级和分层）\n"
            expanded += f"- 经济模式：（资源和贸易体系）\n\n"

            expanded += f"### 5. 文化特色\n"
            expanded += f"- 信仰体系：（宗教或精神信仰）\n"
            expanded += f"- 风俗习惯：（独特的文化传统）\n"
            expanded += f"- 艺术形式：（音乐、绘画、文学等）\n\n"

            expanded += f"### 6. 特殊规则\n"
            expanded += f"- 魔法/科技：（特殊的力量体系）\n"
            expanded += f"- 禁忌规则：（不可触犯的规矩）\n"
            expanded += f"- 独特现象：（这个世界特有的现象）\n\n"

        elif inspiration_type == "scene":
            expanded = f"# {title}\n\n"
            expanded += f"## 原始灵感\n{content}\n\n"
            expanded += f"## 场景详细描写\n\n"

            expanded += f"### 1. 视觉描写\n"
            expanded += f"**整体印象**：{content}\n\n"
            expanded += f"- 远景：（从远处看到的景象）\n"
            expanded += f"- 中景：（主要的视觉焦点）\n"
            expanded += f"- 近景：（细节和特写）\n"
            expanded += f"- 光影效果：（光线和阴影的变化）\n\n"

            expanded += f"### 2. 听觉描写\n"
            expanded += f"- 主要声音：（最突出的声响）\n"
            expanded += f"- 背景音：（环境中的其他声音）\n"
            expanded += f"- 声音节奏：（声音的强弱变化）\n\n"

            expanded += f"### 3. 其他感官\n"
            expanded += f"- 气味：（空气中的味道）\n"
            expanded += f"- 触感：（温度、湿度、质感）\n"
            expanded += f"- 味觉：（如果相关）\n\n"

            expanded += f"### 4. 氛围营造\n"
            expanded += f"- 整体氛围：（场景给人的感觉）\n"
            expanded += f"- 情绪基调：（欢快/悲伤/紧张等）\n"
            expanded += f"- 象征意义：（场景的深层含义）\n\n"

            expanded += f"### 5. 动态元素\n"
            expanded += f"- 人物活动：（场景中的人物动作）\n"
            expanded += f"- 环境变化：（场景的动态变化）\n"
            expanded += f"- 时间推移：（随时间的变化）\n\n"

        elif inspiration_type == "quote":
            expanded = f"# {title}\n\n"
            expanded += f"## 原句\n> {content}\n\n"
            expanded += f"## 金句解析\n\n"

            expanded += f"### 1. 字面含义\n"
            expanded += f"这句话直接表达的意思是：（解释字面意思）\n\n"

            expanded += f"### 2. 深层含义\n"
            expanded += f"- 核心思想：（这句话想传达的核心理念）\n"
            expanded += f"- 哲学意义：（蕴含的人生哲理）\n"
            expanded += f"- 情感色彩：（表达的情感态度）\n\n"

            expanded += f"### 3. 使用场景\n"
            expanded += f"- 适用情境：（什么时候可以用这句话）\n"
            expanded += f"- 说话对象：（适合对谁说）\n"
            expanded += f"- 表达效果：（能产生什么影响）\n\n"

            expanded += f"### 4. 相关延伸\n"
            expanded += f"- 类似名言：（意思相近的其他名句）\n"
            expanded += f"- 反面观点：（不同的看法）\n"
            expanded += f"- 实践应用：（如何在生活中应用）\n\n"

        elif inspiration_type == "dialogue":
            expanded = f"# {title}\n\n"
            expanded += f"## 原始对话\n{content}\n\n"
            expanded += f"## 对话详细分析\n\n"

            expanded += f"### 1. 对话背景\n"
            expanded += f"- 场景设定：（对话发生的地点和时间）\n"
            expanded += f"- 对话双方：（说话的人物及其关系）\n"
            expanded += f"- 前情提要：（对话前发生了什么）\n\n"

            expanded += f"### 2. 对话内容\n"
            expanded += f"**原对话**：{content}\n\n"
            expanded += f"- 表面意思：（字面上在说什么）\n"
            expanded += f"- 真实意图：（实际想表达什么）\n\n"

            expanded += f"### 3. 情绪变化\n"
            expanded += f"- 开始情绪：（对话开始时的情绪）\n"
            expanded += f"- 情绪转折：（情绪如何变化）\n"
            expanded += f"- 结束情绪：（对话结束时的情绪）\n\n"

            expanded += f"### 4. 潜台词\n"
            expanded += f"- 未说出的话：（话里有话的部分）\n"
            expanded += f"- 暗示信息：（暗示了什么）\n"
            expanded += f"- 双方心理：（各自的内心想法）\n\n"

            expanded += f"### 5. 对话影响\n"
            expanded += f"- 关系变化：（对话后关系如何改变）\n"
            expanded += f"- 后续发展：（引发了什么后续事件）\n"
            expanded += f"- 伏笔铺垫：（为后文埋下的伏笔）\n\n"

        else:  # other 或其他类型
            expanded = f"# {title}\n\n"
            expanded += f"## 原始灵感\n{content}\n\n"
            expanded += f"## 详细展开\n\n"

            expanded += f"### 1. 核心内容\n"
            expanded += f"**主要想法**：{content}\n\n"
            expanded += f"**关键词**：{', '.join(keywords[:5]) if keywords else '待补充'}\n\n"

            expanded += f"### 2. 详细描述\n"
            expanded += f"- 具体内容：（详细说明这个想法）\n"
            expanded += f"- 重要细节：（需要注意的细节）\n"
            expanded += f"- 特色亮点：（最吸引人的地方）\n\n"

            expanded += f"### 3. 相关要素\n"
            expanded += f"- 关联元素：（与之相关的其他内容）\n"
            expanded += f"- 必要条件：（实现需要什么）\n"
            expanded += f"- 可能障碍：（可能遇到的问题）\n\n"

            expanded += f"### 4. 深入分析\n"
            expanded += f"- 优势分析：（这个想法的优点）\n"
            expanded += f"- 风险评估：（可能的风险）\n"
            expanded += f"- 改进方向：（如何优化）\n\n"

            expanded += f"### 5. 实施建议\n"
            expanded += f"- 第一步：（首先要做什么）\n"
            expanded += f"- 关键步骤：（重要的执行步骤）\n"
            expanded += f"- 预期效果：（期望达到的效果）\n\n"

        expanded += "---\n"
        expanded += "*💡 提示：以上是AI生成的扩写框架，请根据你的实际创意填充和修改每个部分的内容。*\n"
        expanded += "*建议：保留有用的部分，删除不需要的部分，添加你自己的独特想法。*"

        return expanded

    @staticmethod
    def expand_content_with_ai(title: str, content: str, inspiration_type: str) -> str:
        """使用AI进行智能扩写（优先使用Gemini，回退到Claude，最后使用模板）"""

        # 优先尝试Gemini API
        gemini_model = AIHelper._get_gemini_client()
        if gemini_model:
            try:
                result = AIHelper._expand_with_gemini(gemini_model, title, content, inspiration_type)
                if result:
                    return result
            except Exception as e:
                print(f"Gemini API调用失败: {e}")

        # 回退到Claude API
        claude_client = AIHelper._get_anthropic_client()
        if claude_client:
            try:
                result = AIHelper._expand_with_claude(claude_client, title, content, inspiration_type)
                if result:
                    return result
            except Exception as e:
                print(f"Claude API调用失败: {e}")

        # 最后使用模板模式
        return AIHelper.expand_content(title, content, inspiration_type)

    @staticmethod
    def _expand_with_gemini(client, title: str, content: str, inspiration_type: str) -> str:
        """使用Gemini API进行扩写"""
        type_prompts = {
            "character": "你是一个专业的角色设定专家。请根据用户提供的简短角色描述，扩写成详细的角色设定，包括：外貌特征、性格特点、背景故事、能力特长、人际关系等方面。要求内容丰富、有创意、符合逻辑。",
            "plot": "你是一个专业的剧情策划专家。请根据用户提供的简短情节灵感，扩写成完整的故事大纲，包括：故事起因、情节发展、冲突高潮、意外转折、结局走向等。要求情节紧凑、有吸引力、富有戏剧性。",
            "background": "你是一个专业的世界观设定专家。请根据用户提供的简短世界观描述，扩写成详细的世界观设定，包括：历史渊源、地理环境、社会结构、文化特色、特殊规则等。要求设定完整、有深度、富有想象力。",
            "scene": "你是一个专业的场景描写专家。请根据用户提供的简短场景描述，扩写成生动的场景描写，包括：视觉、听觉、其他感官、氛围营造、动态元素等。要求描写细腻、有画面感、富有感染力。",
            "quote": "你是一个专业的文案创作专家。请根据用户提供的金句，进行深入解析和扩展，包括：字面含义、深层含义、使用场景、相关延伸等。要求分析透彻、有启发性。",
            "dialogue": "你是一个专业的对话设计专家。请根据用户提供的简短对话，扩写成完整的对话场景，包括：对话背景、情绪变化、潜台词、对话影响等。要求对话自然、有张力、富有层次。",
            "other": "你是一个专业的创意扩写专家。请根据用户提供的灵感，进行详细的扩写和分析，包括：核心内容、详细描述、相关要素、深入分析、实施建议等。要求内容充实、有价值。"
        }

        system_prompt = type_prompts.get(inspiration_type, type_prompts["other"])

        user_prompt = f"""{system_prompt}

请帮我扩写以下灵感：

标题：{title}
内容：{content}
类型：{inspiration_type}

要求：
1. 保持原始灵感的核心思想
2. 扩写内容要详细、具体、有创意
3. 使用Markdown格式，结构清晰
4. 每个部分都要有实质性的内容，不要只是提示性的文字
5. 内容要完整，可以直接使用
6. 字数在800-1500字之间

请直接输出扩写后的完整内容，不要有任何前缀说明。"""

        response = client.models.generate_content(
            model='models/gemini-2.5-flash',
            contents=user_prompt
        )
        expanded_content = response.text

        # 添加提示信息
        result = f"{expanded_content}\n\n---\n"
        result += "*✨ 此内容由Gemini AI生成，请根据需要进行修改和完善。*"

        return result

    @staticmethod
    def _expand_with_claude(client: Anthropic, title: str, content: str, inspiration_type: str) -> str:
        """使用Claude API进行扩写"""

        # 根据类型定制提示词
        type_prompts = {
            "character": "你是一个专业的角色设定专家。请根据用户提供的简短角色描述，扩写成详细的角色设定，包括：外貌特征、性格特点、背景故事、能力特长、人际关系等方面。要求内容丰富、有创意、符合逻辑。",
            "plot": "你是一个专业的剧情策划专家。请根据用户提供的简短情节灵感，扩写成完整的故事大纲，包括：故事起因、情节发展、冲突高潮、意外转折、结局走向等。要求情节紧凑、有吸引力、富有戏剧性。",
            "background": "你是一个专业的世界观设定专家。请根据用户提供的简短世界观描述，扩写成详细的世界观设定，包括：历史渊源、地理环境、社会结构、文化特色、特殊规则等。要求设定完整、有深度、富有想象力。",
            "scene": "你是一个专业的场景描写专家。请根据用户提供的简短场景描述，扩写成生动的场景描写，包括：视觉、听觉、其他感官、氛围营造、动态元素等。要求描写细腻、有画面感、富有感染力。",
            "quote": "你是一个专业的文案创作专家。请根据用户提供的金句，进行深入解析和扩展，包括：字面含义、深层含义、使用场景、相关延伸等。要求分析透彻、有启发性。",
            "dialogue": "你是一个专业的对话设计专家。请根据用户提供的简短对话，扩写成完整的对话场景，包括：对话背景、情绪变化、潜台词、对话影响等。要求对话自然、有张力、富有层次。",
            "other": "你是一个专业的创意扩写专家。请根据用户提供的灵感，进行详细的扩写和分析，包括：核心内容、详细描述、相关要素、深入分析、实施建议等。要求内容充实、有价值。"
        }

        system_prompt = type_prompts.get(inspiration_type, type_prompts["other"])

        user_prompt = f"""请帮我扩写以下灵感：

标题：{title}
内容：{content}
类型：{inspiration_type}

要求：
1. 保持原始灵感的核心思想
2. 扩写内容要详细、具体、有创意
3. 使用Markdown格式，结构清晰
4. 每个部分都要有实质性的内容，不要只是提示性的文字
5. 内容要完整，可以直接使用
6. 字数在800-1500字之间

请直接输出扩写后的完整内容，不要有任何前缀说明。"""

        try:
            message = client.messages.create(
                model="claude-3-5-sonnet-20241022",
                max_tokens=2000,
                temperature=0.7,
                system=system_prompt,
                messages=[
                    {"role": "user", "content": user_prompt}
                ]
            )

            expanded_content = message.content[0].text

            # 添加提示信息
            result = f"{expanded_content}\n\n---\n"
            result += "*✨ 此内容由Claude AI生成，请根据需要进行修改和完善。*"

            return result

        except Exception as e:
            print(f"Claude API调用失败: {e}")
            # 如果API调用失败，回退到模板模式
            return AIHelper.expand_content(title, content, inspiration_type)
