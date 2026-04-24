from langgraph.prebuilt import tools_condition
from src.core.state import AgentState

def router(state: AgentState):
    """
    Decide o próximo passo do grafo.
    
    Olha para a última mensagem no State:
    - Se tem 'tool_calls', retorna 'tools' (nome do nó de ferramentas).
    - Se não tem, retorna 'END' (fim do fluxo).
    """
    return tools_condition(state)
