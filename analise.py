import pandas as pd
import matplotlib.pyplot as plt

# ================================
# PASSO 1: Carregar os dados
# ================================
tabela = pd.read_csv("vendas.csv")

print("=== PRIMEIROS DADOS ===")
print(tabela.head())
print("\n=== INFORMAÇÕES DA BASE ===")
print(tabela.info())

# ================================
# PASSO 2: Criar coluna de faturamento
# ================================
tabela["faturamento"] = tabela["quantidade"] * tabela["preco_unitario"]

print("\n=== FATURAMENTO TOTAL ===")
print(f"R$ {tabela['faturamento'].sum():,.2f}")

# ================================
# PASSO 3: Faturamento por produto
# ================================
faturamento_produto = tabela.groupby("produto")["faturamento"].sum().sort_values(ascending=False)

print("\n=== FATURAMENTO POR PRODUTO ===")
print(faturamento_produto)

# ================================
# PASSO 4: Faturamento por vendedor
# ================================
faturamento_vendedor = tabela.groupby("vendedor")["faturamento"].sum().sort_values(ascending=False)

print("\n=== FATURAMENTO POR VENDEDOR ===")
print(faturamento_vendedor)

# ================================
# PASSO 5: Gráficos
# ================================

# Gráfico 1: Faturamento por produto
plt.figure(figsize=(10, 5))
faturamento_produto.plot(kind="bar", color="steelblue")
plt.title("Faturamento por Produto")
plt.xlabel("Produto")
plt.ylabel("Faturamento (R$)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("grafico_produtos.png")
plt.show()

# Gráfico 2: Faturamento por vendedor
plt.figure(figsize=(8, 5))
faturamento_vendedor.plot(kind="bar", color="darkorange")
plt.title("Faturamento por Vendedor")
plt.xlabel("Vendedor")
plt.ylabel("Faturamento (R$)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("grafico_vendedores.png")
plt.show()
# ================================
# PASSO 6: Faturamento por mês
# ================================
tabela["data"] = pd.to_datetime(tabela["data"])
tabela["mes"] = tabela["data"].dt.month_name()

faturamento_mes = tabela.groupby("mes")["faturamento"].sum()

# Ordenar os meses corretamente
ordem_meses = ["January", "February", "March", "April"]
faturamento_mes = faturamento_mes.reindex(ordem_meses)

print("\n=== FATURAMENTO POR MÊS ===")
print(faturamento_mes)

plt.figure(figsize=(8, 5))
faturamento_mes.plot(kind="bar", color="green")
plt.title("Faturamento por Mês")
plt.xlabel("Mês")
plt.ylabel("Faturamento (R$)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("grafico_meses.png")
plt.show()

# ================================
# PASSO 7: Faturamento por região
# ================================
faturamento_regiao = tabela.groupby("regiao")["faturamento"].sum().sort_values(ascending=False)

print("\n=== FATURAMENTO POR REGIÃO ===")
print(faturamento_regiao)

plt.figure(figsize=(8, 5))
faturamento_regiao.plot(kind="pie", autopct="%1.1f%%")
plt.title("Faturamento por Região")
plt.ylabel("")
plt.tight_layout()
plt.savefig("grafico_regioes.png")
plt.show()
print("\n✅ Análise concluída! Gráficos salvos na pasta.")