# Sistema de Controle de Ativos de TI
# Autor: Leonardo de Andrade Silva

ativos = [
    {"id": 1, "tipo": "Notebook", "status": "Em uso"},
    {"id": 2, "tipo": "Monitor", "status": "Disponível"},
    {"id": 3, "tipo": "Impressora", "status": "Manutenção"}
]

def listar_ativos():
    print("=== CONTROLE DE ATIVOS DE TI ===")

    for ativo in ativos:
        print(
            f"ID: {ativo['id']} | "
            f"Tipo: {ativo['tipo']} | "
            f"Status: {ativo['status']}"
        )

if __name__ == "__main__":
    listar_ativos()