from agent.graph import build_graph

from dotenv import load_dotenv
from multi_mem_agent import agent

# Bắt buộc gọi hàm này ĐẦU TIÊN để đọc file .env và nạp API Key
load_dotenv()
from agent.graph import build_graph

def main():
    agent = build_graph()
    
    print("🤖 Multi-Memory Agent đã sẵn sàng. Gõ 'exit' để thoát.")
    
    while True:
        user_input = input("\nUser: ")
        if user_input.lower() == 'exit':
            break
            
        # Khởi tạo state ban đầu
        initial_state = {
            "messages": [],
            "user_profile": {},
            "episodes": [],
            "semantic_hits": [],
            "memory_budget": 1000,
            "current_input": user_input,
            "agent_response": ""
        }
        
        # Chạy LangGraph
        result = agent.invoke(initial_state)
        print(f"Agent: {result['agent_response']}")

if __name__ == "__main__":
    main()