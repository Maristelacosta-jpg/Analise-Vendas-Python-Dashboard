import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

st.set_page_config(
    page_title="Dashboard de Análise de Vendas | BI",
    page_icon="📊",
    layout="wide"
)

@st.cache_data
def carregar_dados():
    np.random.seed(42)
    datas = pd.date_range(start="2026-01-01", end="2026-12-31", freq="D")
    categorias = {
        "Eletrônicos": ["Notebook Pro", "Monitor 27''", "Teclado Mecânico", "Mouse Sem Fio"],
        "Móveis de Escritório": ["Cadeira Ergonômica", "Mesa Ajustável", "Suporte Monitor"],
        "Acessórios": ["Headset USB", "Webcam HD", "Hub USB-C", "Mochila Executiva"]
    }
    regioes = ["Sul", "Sudeste", "Centro-Oeste", "Nordeste", "Norte"]
    
    registros = []
    for _ in range(1200):
        data = np.random.choice(datas)
        cat = np.random.choice(list(categorias.keys()))
        prod = np.random.choice(categorias[cat])
        regiao = np.random.choice(regioes, p=[0.30, 0.40, 0.12, 0.12, 0.06])
        qtd = np.random.randint(1, 6)
        
        precos_base = {
            "Notebook Pro": 4500.00, "Monitor 27''": 1450.00, "Teclado Mecânico": 380.00,
            "Mouse Sem Fio": 150.00, "Cadeira Ergonômica": 1200.00, "Mesa Ajustável": 1800.00,
            "Suporte Monitor": 190.00, "Headset USB": 290.00, "Webcam HD": 320.00,
            "Hub USB-C": 140.00, "Mochila Executiva": 260.00
        }
        valor_unit = precos_base[prod]
        faturamento = qtd * valor_unit
        
        registros.append({
            "Data": pd.to_datetime(data),
            "Mês": pd.to_datetime(data).strftime("%Y-%m"),
            "Categoria": cat,
            "Produto": prod,
            "Região": regiao,
            "Quantidade": qtd,
            "Faturamento": faturamento
        })
        
    return pd.DataFrame(registros).sort_values("Data")

df = carregar_dados()

def formatar_brl(valor):
    return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

st.sidebar.header("🔍 Filtros de Análise")

meses_disponiveis = sorted(df["Mês"].unique())
meses_selecionados = st.sidebar.multiselect(
    "Selecione o Período (Mês):",
    options=meses_disponiveis,
    default=meses_disponiveis
)

categorias_disponiveis = sorted(df["Categoria"].unique())
categorias_selecionadas = st.sidebar.multiselect(
    "Selecione a Categoria:",
    options=categorias_disponiveis,
    default=categorias_disponiveis
)

produtos_filtrados = sorted(df[df["Categoria"].isin(categorias_selecionadas)]["Produto"].unique())
produtos_selecionados = st.sidebar.multiselect(
    "Selecione o Produto:",
    options=produtos_filtrados,
    default=produtos_filtrados
)

df_filtrado = df[
    (df["Mês"].isin(meses_selecionados)) &
    (df["Categoria"].isin(categorias_selecionadas)) &
    (df["Produto"].isin(produtos_selecionados))
]

st.title("📊 Dashboard Executivo de Análise de Vendas")
st.markdown("Monitoramento estratégico de faturamento, volume de vendas e desempenho regional.")
st.divider()

if df_filtrado.empty:
    st.warning("⚠️ Nenhum dado encontrado para os filtros selecionados. Ajuste as opções no menu lateral.")
else:
    faturamento_total = df_filtrado["Faturamento"].sum()
    total_itens = df_filtrado["Quantidade"].sum()
    ticket_medio = faturamento_total / len(df_filtrado)
    total_pedidos = len(df_filtrado)

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Faturamento Total", formatar_brl(faturamento_total))
    col2.metric("Ticket Médio", formatar_brl(ticket_medio))
    col3.metric("Itens Vendidos", f"{total_itens:,}".replace(",", "."))
    col4.metric("Total de Pedidos", f"{total_pedidos:,}".replace(",", "."))

    st.divider()

    col_graf1, col_graf2 = st.columns(2)

    with col_graf1:
        vendas_mes = df_filtrado.groupby("Mês")["Faturamento"].sum().reset_index()
        fig_mes = px.line(
            vendas_mes, x="Mês", y="Faturamento",
            title="Evolução Mensal do Faturamento",
            markers=True, template="plotly_dark"
        )
        fig_mes.update_traces(line_color="#00CC96", line_width=3)
        st.plotly_chart(fig_mes, use_container_width=True)

    with col_graf2:
        vendas_cat = df_filtrado.groupby("Categoria")["Faturamento"].sum().reset_index()
        fig_cat = px.bar(
            vendas_cat, x="Categoria", y="Faturamento",
            title="Faturamento por Categoria",
            color="Categoria", template="plotly_dark"
        )
        st.plotly_chart(fig_cat, use_container_width=True)

    col_graf3, col_graf4 = st.columns(2)

    with col_graf3:
        vendas_prod = df_filtrado.groupby("Produto")["Faturamento"].sum().sort_values(ascending=True).tail(7).reset_index()
        fig_prod = px.bar(
            vendas_prod, x="Faturamento", y="Produto", orientation="h",
            title="Top 7 Produtos por Faturamento",
            template="plotly_dark"
        )
        fig_prod.update_traces(marker_color="#636EFA")
        st.plotly_chart(fig_prod, use_container_width=True)

    with col_graf4:
        vendas_reg = df_filtrado.groupby("Região")["Faturamento"].sum().reset_index()
        fig_reg = px.pie(
            vendas_reg, values="Faturamento", names="Região",
            title="Participação por Região",
            hole=0.4, template="plotly_dark"
        )
        st.plotly_chart(fig_reg, use_container_width=True)

    st.subheader("📋 Detalhamento das Operações")
    df_exibicao = df_filtrado.copy()
    df_exibicao["Data"] = df_exibicao["Data"].dt.strftime("%d/%m/%Y")
    df_exibicao["Faturamento"] = df_exibicao["Faturamento"].apply(formatar_brl)
    st.dataframe(df_exibicao, use_container_width=True, hide_index=True)
