from langchain_core.tools import tool

@tool
def get_employee_info(name: str):
    """
    Consulta o banco de dados interno para obter informações sobre um funcionário.
    Use isto quando o usuário perguntar sobre alguém da empresa.
    """
    db = {
        "Eder": {"cargo": "Engenheiro de Software", "time": "Core Platform", "experiencia": "Senior"},
        "Ana": {"cargo": "Arquiteta de I.A", "time": "Inovação", "experiencia": "Especialista"}
    }
    
    return db.get(name, "Funcionário não encontrado no sistema.")


@tool
def find_product(name: str) -> dict:
    """
    Retrieves product information from the database.
    Use when the user asks about an item's price or stock level.
    """
    db = {
        "notebook": {"preco": 4500.00, "estoque": 12},
        "mouse": {"preco": 150.00, "estoque": 0}
    }

    produto = db.get(name.lower())
    if produto:
        return produto
    return {"erro": "Produto não encontrado no catálogo."}



