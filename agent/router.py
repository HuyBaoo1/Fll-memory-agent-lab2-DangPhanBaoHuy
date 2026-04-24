import json
import re
from langchain_openai import ChatOpenAI
from .state import MemoryState
from memory.short_term import ShortTermMemory
from memory.long_term import LongTermProfile
from memory.episodic import EpisodicMemory
from memory.semantic import SemanticMemory

# Khởi tạo mô hình và các bộ nhớ
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0) # Dùng mô hình mạnh để trích xuất chính xác
short_term = ShortTermMemory(token_budget=1000) # Case 5: Tự động trim trong class này
long_term = LongTermProfile()
episodic = EpisodicMemory()
semantic = SemanticMemory()

def normalize_text(text: str) -> str:
    if not text: return ""
    return text.strip()

def retrieve_memory_node(state: MemoryState) -> MemoryState:
    query = normalize_text(state["current_input"])
    
    # Truy xuất đồng thời từ 4 nguồn
    state["user_profile"] = long_term.get_profile()
    state["episodes"] = episodic.retrieve_relevant(query)
    state["semantic_hits"] = semantic.retrieve(query)
    state["messages"] = short_term.get_context() # Case 5: Lấy context đã được trim
    
    return state

def generate_response_node(state: MemoryState) -> MemoryState:
    """
    SỬ DỤNG PROMPT INJECTION: Đưa toàn bộ trí nhớ vào Prompt.
    Cách này giúp pass Case 4, 6, 7, 8, 10 vì AI sẽ tự tổng hợp câu trả lời.
    """
    system_prompt = f"""Bạn là một trợ lý ảo thông minh có trí nhớ hoàn hảo. 
    Hãy trả lời người dùng dựa trên các ngữ cảnh sau:

    1. [HỒ SƠ CÁ NHÂN (Long-term)]: {json.dumps(state['user_profile'], ensure_ascii=False)}
    2. [KINH NGHIỆM QUÁ KHỨ (Episodic)]: {state['episodes']}
    3. [KIẾN THỨC CHUYÊN MÔN (Semantic)]: {state['semantic_hits']}
    4. [LỊCH SỬ CHAT GẦN ĐÂY]: {state['messages'][-5:]} 

    Yêu cầu:
    - Nếu người dùng hỏi về thông tin cá nhân, hãy lục tìm trong mục 1.
    - Nếu hỏi về cách làm/kinh nghiệm cũ, hãy xem mục 2.
    - Nếu hỏi kiến thức chuyên môn (Docker, LangGraph...), hãy dùng mục 3.
    - Trả lời tự nhiên, thân thiện. Nếu không có thông tin, hãy nói bạn không biết.
    """
    
    response = llm.invoke([
        ("system", system_prompt),
        ("human", state["current_input"])
    ])
    
    state["agent_response"] = response.content
    return state

def update_memory_node(state: MemoryState) -> MemoryState:
    """
    LLM-BASED EXTRACTION: Dùng AI để tự biết thông tin nào cần lưu vào đâu.
    Giúp pass Case 9 (Conflict Update) và Case 10 (Multi-info).
    """
    user_input = state["current_input"]
    
    # Bước 1: Cập nhật Short-term (Mặc định)
    short_term.add_message("user", user_input)
    short_term.add_message("assistant", state["agent_response"])

    # Bước 2: Dùng LLM để "phân loại" xem người dùng vừa cung cấp thông tin gì mới
    extraction_prompt = f"""Phân tích câu nói sau của người dùng: "{user_input}"
    Trả về kết quả dưới định dạng JSON duy nhất với các trường:
    - "profile_update": (dict) Các sự thật mới về user (tên, sở thích, địa chỉ, dị ứng...). 
    - "is_task_complete": (bool) True nếu người dùng báo cáo một việc đã làm xong.
    - "task_description": (str) Mô tả ngắn gọn việc đã làm.

    Lưu ý: Nếu không có thông tin tương ứng, để null hoặc rỗng.
    """
    
    try:
        extraction_res = llm.invoke(extraction_prompt)
        # Làm sạch chuỗi JSON nếu LLM trả về markdown
        clean_json = re.sub(r"```json|```", "", extraction_res.content).strip()
        data = json.loads(clean_json)

        # Case 9: Cập nhật Profile & Xử lý xung đột (Conflict Handling)
        if data.get("profile_update"):
            for key, value in data["profile_update"].items():
                # Ghi đè thông tin cũ bằng thông tin mới nhất
                long_term.update_fact(key, value)

        # Case 7: Lưu Episodic Memory
        if data.get("is_task_complete"):
            episodic.save_episode(
                task=data.get("task_description", user_input),
                outcome=state["agent_response"]
            )
    except:
        pass # Bỏ qua nếu LLM không trích xuất được định dạng JSON

    return state