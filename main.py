from dotenv import load_dotenv
load_dotenv()

from src.agent.graph import graph
from langchain_core.messages import HumanMessage
from langgraph.types import Command

def testar_agente(pergunta: str):
    config = {"configurable": {"thread_id": "entrevista-1"}}
    input_inicial = {
        "messages": [HumanMessage(content=pergunta)],
        "actual_phase": "iniciando_conversa"
    }

    print(f"Iniciando chamada para o Agente...\n")

    try:
        graph.invoke(input_inicial, config=config)

        snapshot = graph.get_state(config)
        if snapshot.next:
            resposta = input("O agente quer executar uma ferramenta. Aprovar? (s/n): ")
            resultado_final = graph.invoke(Command(resume=resposta), config=config)
        else:
            resultado_final = graph.get_state(config).values

        ultima_mensagem = resultado_final["messages"][-1]
        print(f"USUÁRIO: {pergunta}")
        print(f"AGENTE: {ultima_mensagem.content}")
        print(f"\nFase final do State: {resultado_final['actual_phase']}")

    except Exception as e:
        print(f"Erro ao invocar o agente: {e}")

if __name__ == "__main__":
    testar_agente("Qual é o preço do produto 'notebook'?")
