from flask import Flask, render_template, request, jsonify,redirect, send_from_directory
import os
import time
from cozepy import Coze, TokenAuth, Message, ChatStatus, MessageContentType, ChatEventType
from cozepy import COZE_CN_BASE_URL
import logging
import re

# 获取项目根目录
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

app = Flask(__name__)

# 配置日志
logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)



@app.route('/')
def index():
    return render_template('index.html')


@app.route('/api/chat', methods=['POST'])
def chat():
    try:
        data = request.get_json()
        question = data.get('question', '').strip()
        logger.debug(f"收到问题: {question}")

        if not question:
            return jsonify({'error': '问题不能为空'}), 400

        # 创建聊天会话
        chat = coze.chat.create(
            bot_id=BOT_ID,
            user_id=USER_ID,
            additional_messages=[
                Message.build_user_question_text(question)
            ],
        )
        logger.debug(f"创建聊天会话: {chat}")

        # 等待回答完成
        start = int(time.time())
        timeout = 60
        while chat.status == ChatStatus.IN_PROGRESS:
            if int(time.time()) - start > timeout:
                coze.chat.cancel(conversation_id=chat.conversation_id, chat_id=chat.id)
                return jsonify({'error': '请求超时'}), 408
            time.sleep(1)
            chat = coze.chat.retrieve(conversation_id=chat.conversation_id, chat_id=chat.id)
            logger.debug(f"聊天状态: {chat.status}")

        # 检查聊天状态
        if chat.status != ChatStatus.COMPLETED:
            return jsonify({'error': f'聊天未完成，状态: {chat.status}'}), 500

        # 获取消息列表
        messages = coze.chat.messages.list(conversation_id=chat.conversation_id, chat_id=chat.id)
        logger.debug(f"获取到 {len(messages)} 条消息")

        # 提取助教的回答 - 过滤掉系统消息
        assistant_responses = []
        for message in messages:
            if message.role == 'assistant' and message.content:
                # 处理不同的消息内容格式
                if isinstance(message.content, list):
                    # 内容为列表格式
                    for content in message.content:
                        if isinstance(content, dict):
                            # 字典格式的内容
                            if content.get('type') == MessageContentType.TEXT:
                                text_content = content.get('content', '')
                                # 过滤掉系统消息
                                if not text_content.strip().startswith('{') and not text_content.strip().endswith('}'):
                                    assistant_responses.append(text_content)
                        elif not isinstance(content, str) and hasattr(content, 'type') and getattr(content, 'type', None) == MessageContentType.TEXT:
                            # 对象格式的内容
                            text_content = getattr(content, 'content', '')
                            if isinstance(text_content, str) and not text_content.strip().startswith('{') and not text_content.strip().endswith('}'):
                                assistant_responses.append(text_content)
                elif isinstance(message.content, str):
                    # 内容为简单字符串
                    text_content = message.content
                    if not text_content.strip().startswith('{') and not text_content.strip().endswith('}'):
                        assistant_responses.append(text_content)
                elif isinstance(message.content, dict):
                    # 内容为字典格式
                    if message.content.get('type') == MessageContentType.TEXT:
                        text_content = message.content.get('content', '')
                        if not text_content.strip().startswith('{') and not text_content.strip().endswith('}'):
                            assistant_responses.append(text_content)

        # 组合所有文本回复
        answer = "\n".join(assistant_responses) if assistant_responses else "未获取到有效回答"
        logger.debug(f"初始生成的回答: {answer}")

        # 进一步清理回答 - 移除JSON格式的系统消息
        cleaned_answer = re.sub(r'\{.*?\}', '', answer, flags=re.DOTALL)
        # 移除多余的空行
        cleaned_answer = re.sub(r'\n\s*\n', '\n\n', cleaned_answer).strip()

        # 移除"答案数据来源"部分
        # 使用正则表达式匹配并移除从"答案数据来源"开始到末尾的所有内容
        cleaned_answer = re.sub(r'答案数据来源：.*$', '', cleaned_answer, flags=re.MULTILINE)
        # 或者更精确地匹配你提供的格式
        cleaned_answer = re.sub(r'答案数据来源：《.+?》$', '', cleaned_answer, flags=re.MULTILINE)

        # 移除末尾的空行
        cleaned_answer = cleaned_answer.strip()

        logger.debug(f"清理后的回答: {cleaned_answer}")

        if cleaned_answer == "":
            # 记录调试信息
            logger.warning(f"清理后未获取到有效回答，原始回答: {answer}")
            return jsonify({'error': '机器人返回了空结果'}), 500

        return jsonify({
            'success': True,
            'answer': cleaned_answer,
            'question': question
        })

    except Exception as e:
        logger.exception("处理请求时发生错误")
        return jsonify({'error': f'服务器错误: {str(e)}'}), 500


@app.route('/ai-companion')
def ai_companion():
    return render_template('ai_companion.html')

# 添加这个新路由来处理虚拟仿真页面
@app.route('/虚拟仿真.html')
def virtual_simulation():
    return render_template('虚拟仿真.html')

# 添加课程资源页面的路由
@app.route('/课程资源.html')
def course_resources():
    return render_template('课程资源.html')

# 新增学术研究页面的路由
@app.route('/学术研究.html')
def academic_research():
    return render_template('学术研究.html')

# 新增大学生竞赛页面的路由
@app.route('/大学生竞赛.html')
def student_competition():
    return render_template('大学生竞赛.html')

# @app.route('/科研管理系统')
# def research_management():
#     # 重定向到实际URL
#     return redirect("http://219.216.225.29/business/login.jsp",code=302)

# 在app.py中添加以下路由
@app.route('/全国高校商业精英挑战赛.html')
def business_elite_challenge():
    return render_template('全国高校商业精英挑战赛.html')

@app.route('/全国大学生红色旅游创意策划大赛.html')
def red_tourism_competition():
    return render_template('全国大学生红色旅游创意策划大赛.html')

@app.route('/中国大学生计算机设计大赛.html')
def computer_design_competition():
    return render_template('中国大学生计算机设计大赛.html')

@app.route('/全国大学生人力资源管理综合能力竞赛.html')
def hr_competition():
    return render_template('全国大学生人力资源管理综合能力竞赛.html')

@app.route('/全国大学生电子商务 “三创” 挑战赛.html')  # 注意文件名中去掉了引号
def ecommerce_competition():
    return render_template('全国大学生电子商务 “三创” 挑战赛.html')

@app.route('/挑战杯.html')
def tiaozhanbei():
    return render_template('挑战杯.html')

@app.route('/全国大学生乡村振兴创意大赛.html')
def rural_revitalization_competition():
    return render_template('全国大学生乡村振兴创意大赛.html')

@app.route('/全国大学生市场调查与分析大赛.html')
def market_research_competition():
    return render_template('全国大学生市场调查与分析大赛.html')





# 视频文件路由
@app.route('/python之歌.mp4')
def python_song():
    return send_from_directory(BASE_DIR, 'python之歌.mp4')

@app.route('/古韵新析：三国文学的数智化解读.mp4')
def three_kingdoms_video():
    return send_from_directory(BASE_DIR, '古韵新析：三国文学的数智化解读.mp4')

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)

