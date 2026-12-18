# 📊 Dashboard Executivo de Análise de Vendas
> Aplicação interativa de Business Intelligence desenvolvida em Python para acompanhamento de KPIs comerciais, sazonalidade e performance regional.

🔗 **[Clique aqui para acessar o Dashboard Online](COLE_AQUI_O_LINK_DO_SEU_APP_NO_STREAMLIT)**

---

## 🎯 Objetivo do Projeto
Transformar dados brutos de vendas em indicadores visuais claros para apoiar gestores na tomada de decisão, permitindo identificar rapidamente os produtos mais rentáveis, regiões de maior demanda e tendências mensais de faturamento.

## ✨ Funcionalidades
* **KPIs Dinâmicos:** Cálculo automático de Faturamento Total, Ticket Médio, Volume de Itens e Total de Pedidos com formatação monetária brasileira (`R$`).
* **Filtros em Cascata:** Segmentação interativa por Período (Mês), Categoria e Produto.
* **Visualizações Interativas:** Gráficos de linha temporal, barras comparativas, ranking de top produtos e distribuição regional.
* **Tratamento de Estado Vazio:** Validação inteligente que alerta o usuário caso uma combinação de filtros não retorne registros.

## 🛠️ Tecnologias Utilizadas
* **Python 3**
* **Streamlit** (Interface Web e Deploy em Nuvem)
* **Pandas & NumPy** (Manipulação, agregação e estruturação de dados)
* **Plotly Express** (Gráficos interativos)

## 🚀 Como Executar Localmente
1. Clone este repositório:
   ```bash
   git clone https://github.com
   ```
2. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```
3. Inicie a aplicação:
   ```bash
   streamlit run app.py
   ```
