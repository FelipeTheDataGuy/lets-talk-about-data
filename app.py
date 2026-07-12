import streamlit as st
from utils import COMPANY_NAME, sidebar_user_field, load_data

st.set_page_config(
    page_title=f"{COMPANY_NAME} | Análise de Churn",
    page_icon="📡",
    layout="wide",
)

# Inicializa o nome do usuário na sessão, se ainda não existir
if "user_name" not in st.session_state:
    st.session_state["user_name"] = ""

sidebar_user_field()

# ------------------------------------------------------------------
# CABEÇALHO
# ------------------------------------------------------------------
st.title(f"📡 {COMPANY_NAME}")
st.subheader("Inteligência de Dados aplicada à Retenção de Clientes")

st.markdown(
    """
Bem-vindo(a) ao painel de análise de **Churn de Clientes** de uma empresa de
telecomunicações. Este projeto foi desenvolvido pela **Let's talk about
data**, uma empresa fictícia especializada em análise e visualização de
dados, criada para fins acadêmicos na disciplina de **DataViz com Python**.
"""
)

st.divider()

col1, col2 = st.columns([1.3, 1])

with col1:
    st.markdown("### 🏢 Sobre a *Let's talk about data*")
    st.markdown(
        """
A **Let's talk about data** é uma consultoria especializada em transformar
dados brutos em decisões estratégicas. Combinamos ciência de dados,
visualização e storytelling para ajudar empresas a entender o que realmente
importa dentro dos seus números.

**Nossa missão** é simples: nenhum dado deveria ficar parado numa planilha
sem contar uma história. Por isso, cada análise que entregamos vem
acompanhada de recomendações práticas, pensadas para o dia a dia do negócio.

**O que fazemos:**
- 📊 Dashboards interativos e relatórios executivos
- 🔍 Diagnóstico de churn e retenção de clientes
- 💡 Recomendações estratégicas orientadas por dados
- 📩 Automação de envio de insights para as áreas de negócio
"""
    )

with col2:
    st.markdown("### 🎯 Sobre este projeto")
    st.markdown(
        """
Este painel foi construído a partir de uma base de dados real de uma
operadora de telecomunicações, contendo informações de **mais de 7 mil
clientes**, incluindo:

- Dados demográficos e de localização
- Serviços contratados (internet, telefonia, streaming, etc.)
- Cobranças e formas de pagamento
- Indicadores de satisfação e de cancelamento (churn)

**Navegue pelas páginas na barra lateral** para explorar:
"""
    )
    st.page_link("pages/1_📊_Tabela.py", label="📊  Tabela de Dados", icon="📊")
    st.page_link("pages/2_📈_Graficos.py", label="📈  Gráficos", icon="📈")
    st.page_link("pages/3_📧_Envio_por_Email.py", label="📧  Envio por E-mail", icon="📧")
    st.page_link("pages/4_📥_Download_Relatorio.py", label="📥  Download do Relatório", icon="📥")

st.divider()

# ------------------------------------------------------------------
# NÚMEROS RÁPIDOS
# ------------------------------------------------------------------
df = load_data()
total = len(df)
churned = int(df["is_churn"].sum())
churn_rate = churned / total * 100
stayed = int((df["Customer Status"] == "Stayed").sum())
joined = int((df["Customer Status"] == "Joined").sum())

st.markdown("### 📌 Números do trimestre analisado")
m1, m2, m3, m4 = st.columns(4)
m1.metric("Total de clientes", f"{total:,}".replace(",", "."))
m2.metric("Clientes que cancelaram", f"{churned:,}".replace(",", "."), delta=f"{churn_rate:.1f}% de churn", delta_color="inverse")
m3.metric("Clientes que permaneceram", f"{stayed:,}".replace(",", "."))
m4.metric("Novos clientes (ingressaram)", f"{joined:,}".replace(",", "."))

st.caption(
    "Use o campo na barra lateral para informar seu nome — ele será usado para "
    "personalizar as próximas páginas do painel."
)
