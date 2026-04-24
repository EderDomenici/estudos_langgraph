from langgraph.constants import END
from src.core.llm import get_llm
from src.core.state import AgentState
from src.tools.api_interna import find_product, get_employee_info
from langgraph.types import interrupt, Command


llm = get_llm()

llm_tools = llm.bind_tools([find_product, get_employee_info])

def call_model(state: AgentState):
   
    messages = state["messages"]
    
    response = llm_tools.invoke(messages)

    return {
        "messages": [response],
        "actual_phase": "processamento_concluido"
    }

def request_approval(state: AgentState):
    response = interrupt("Aguardando aprovação humana...")
    if response not in ["s", "S", "sim", "approve"]:
        return Command(
            goto=END,
            update={
                "messages": [{"role": "assistant", "content": "Execução negada pelo usuário."}],
                "actual_phase": "negado"
            }
        )
    return {}
