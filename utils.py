"""
Módulo utilitário compartilhado por todas as páginas do app
'Let's talk about data - Análise de Churn'
"""
import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st
import io
import os

# ------------------------------------------------------------------
# CONFIGURAÇÕES GERAIS
# ------------------------------------------------------------------
COMPANY_NAME = "Let's talk about data"
DATA_PATH = os.path.join(os.path.dirname(__file__), "data", "telco.csv")

COLOR_PRIMARY = "#5B2C86"   # roxo - cor principal da marca
COLOR_SECONDARY = "#F2994A"  # laranja - cor de destaque
COLOR_GRID = "#E0E0E0"


# ------------------------------------------------------------------
# CARREGAMENTO DE DADOS
# ------------------------------------------------------------------
@st.cache_data
def load_data():
    df = pd.read_csv(DATA_PATH)
    df["is_churn"] = df["Churn Label"].eq("Yes")
    return df


# ------------------------------------------------------------------
# SAUDAÇÃO PADRÃO (usada no topo de cada página, exceto a Home)
# ------------------------------------------------------------------
def show_greeting():
    name = st.session_state.get("user_name", "").strip()
    if name:
        st.markdown(f"### 👋 Olá, **{name}**! Seja bem-vindo(a) de volta.")
    else:
        st.info(
            "💡 Dica: preencha seu nome na barra lateral para uma experiência personalizada."
        )
    st.divider()


# ------------------------------------------------------------------
# CAMPO DE NOME NA SIDEBAR (chamado em todas as páginas)
# ------------------------------------------------------------------
def sidebar_user_field():
    st.sidebar.markdown("---")
    st.sidebar.subheader("👤 Identificação")
    name = st.sidebar.text_input(
        "Seu nome",
        value=st.session_state.get("user_name", ""),
        placeholder="Digite seu nome",
        key="user_name_input",
    )
    st.session_state["user_name"] = name
    st.sidebar.markdown("---")
    st.sidebar.caption(f"© 2026 {COMPANY_NAME}")


# ------------------------------------------------------------------
# ESTILO PADRÃO PARA OS GRÁFICOS (barras verticais)
# ------------------------------------------------------------------
def _style_ax(ax, title, ylabel):
    ax.set_title(title, fontsize=13, fontweight="bold", color="#333333", pad=12)
    ax.set_ylabel(ylabel, fontsize=10)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis="y", color=COLOR_GRID, linestyle="--", linewidth=0.7)
    ax.set_axisbelow(True)
    plt.setp(ax.get_xticklabels(), rotation=0, ha="center", fontsize=9)


def _bar_labels(ax, bars, fmt="{:.0f}"):
    for b in bars:
        h = b.get_height()
        ax.annotate(
            fmt.format(h),
            xy=(b.get_x() + b.get_width() / 2, h),
            xytext=(0, 4),
            textcoords="offset points",
            ha="center",
            fontsize=9,
            fontweight="bold",
        )


# ------------------------------------------------------------------
# DEFINIÇÃO DOS GRÁFICOS DISPONÍVEIS
# Cada função recebe o df e retorna (fig, título, descrição curta)
# ------------------------------------------------------------------
def chart_status_geral(df):
    counts = df["Customer Status"].value_counts()
    order = ["Stayed", "Churned", "Joined"]
    counts = counts.reindex(order).fillna(0)
    labels_pt = {"Stayed": "Permaneceram", "Churned": "Cancelaram", "Joined": "Ingressaram"}

    fig, ax = plt.subplots(figsize=(7, 4.5))
    bars = ax.bar(
        [labels_pt[i] for i in counts.index],
        counts.values,
        color=[COLOR_PRIMARY, "#C0392B", COLOR_SECONDARY],
        width=0.55,
    )
    _bar_labels(ax, bars)
    _style_ax(ax, "Status Geral dos Clientes", "Quantidade de clientes")
    fig.tight_layout()
    return fig, "Status Geral dos Clientes", (
        "Distribuição dos clientes entre os que permaneceram, cancelaram ou "
        "ingressaram na empresa no trimestre analisado."
    )


def chart_motivo_cancelamento(df):
    churned = df[df["is_churn"]]
    counts = churned["Churn Category"].value_counts().sort_values(ascending=False)
    labels_pt = {
        "Competitor": "Concorrência",
        "Attitude": "Atitude/Atendimento",
        "Dissatisfaction": "Insatisfação",
        "Price": "Preço",
        "Other": "Outro",
    }
    labels = [labels_pt.get(i, i) for i in counts.index]

    fig, ax = plt.subplots(figsize=(7, 4.5))
    bars = ax.bar(labels, counts.values, color=COLOR_PRIMARY, width=0.55)
    _bar_labels(ax, bars)
    _style_ax(ax, "Motivos de Cancelamento (Categoria)", "Quantidade de clientes")
    fig.tight_layout()
    return fig, "Motivos de Cancelamento", (
        "Principais categorias de motivo declaradas pelos clientes que cancelaram o serviço."
    )


def chart_churn_por_contrato(df):
    rate = (df.groupby("Contract")["is_churn"].mean() * 100).reindex(
        ["Month-to-Month", "One Year", "Two Year"]
    )
    labels_pt = ["Mês a Mês", "Um Ano", "Dois Anos"]

    fig, ax = plt.subplots(figsize=(7, 4.5))
    bars = ax.bar(labels_pt, rate.values, color=COLOR_SECONDARY, width=0.55)
    _bar_labels(ax, bars, fmt="{:.1f}%")
    _style_ax(ax, "Taxa de Cancelamento por Tipo de Contrato", "Taxa de churn (%)")
    fig.tight_layout()
    return fig, "Churn por Tipo de Contrato", (
        "Percentual de clientes que cancelaram, agrupado por tipo de contrato."
    )


def chart_churn_por_internet(df):
    sub = df[df["Internet Type"].notna()]
    rate = (sub.groupby("Internet Type")["is_churn"].mean() * 100).sort_values(ascending=False)
    labels_pt = {"Fiber Optic": "Fibra Óptica", "DSL": "DSL", "Cable": "Cabo"}
    labels = [labels_pt.get(i, i) for i in rate.index]

    fig, ax = plt.subplots(figsize=(7, 4.5))
    bars = ax.bar(labels, rate.values, color=COLOR_PRIMARY, width=0.55)
    _bar_labels(ax, bars, fmt="{:.1f}%")
    _style_ax(ax, "Taxa de Cancelamento por Tipo de Internet", "Taxa de churn (%)")
    fig.tight_layout()
    return fig, "Churn por Tipo de Internet", (
        "Percentual de clientes que cancelaram, agrupado por tipo de serviço de internet."
    )


def chart_churn_por_pagamento(df):
    rate = (df.groupby("Payment Method")["is_churn"].mean() * 100).sort_values(ascending=False)
    labels_pt = {
        "Mailed Check": "Cheque Enviado",
        "Bank Withdrawal": "Saque Bancário",
        "Credit Card": "Cartão de Crédito",
    }
    labels = [labels_pt.get(i, i) for i in rate.index]

    fig, ax = plt.subplots(figsize=(7, 4.5))
    bars = ax.bar(labels, rate.values, color=COLOR_SECONDARY, width=0.55)
    _bar_labels(ax, bars, fmt="{:.1f}%")
    _style_ax(ax, "Taxa de Cancelamento por Forma de Pagamento", "Taxa de churn (%)")
    fig.tight_layout()
    return fig, "Churn por Forma de Pagamento", (
        "Percentual de clientes que cancelaram, agrupado pela forma de pagamento utilizada."
    )


def chart_tempo_permanencia(df):
    avg = df.groupby("Churn Label")["Tenure in Months"].mean().reindex(["No", "Yes"])
    labels_pt = ["Permaneceram", "Cancelaram"]

    fig, ax = plt.subplots(figsize=(7, 4.5))
    bars = ax.bar(labels_pt, avg.values, color=[COLOR_PRIMARY, "#C0392B"], width=0.45)
    _bar_labels(ax, bars, fmt="{:.1f}")
    _style_ax(ax, "Tempo Médio de Permanência (meses)", "Meses")
    fig.tight_layout()
    return fig, "Tempo Médio de Permanência", (
        "Comparação do tempo médio de permanência (em meses) entre clientes que "
        "cancelaram e os que permaneceram."
    )


def chart_satisfacao(df):
    avg = df.groupby("Churn Label")["Satisfaction Score"].mean().reindex(["No", "Yes"])
    labels_pt = ["Permaneceram", "Cancelaram"]

    fig, ax = plt.subplots(figsize=(7, 4.5))
    bars = ax.bar(labels_pt, avg.values, color=[COLOR_PRIMARY, "#C0392B"], width=0.45)
    _bar_labels(ax, bars, fmt="{:.2f}")
    _style_ax(ax, "Nota Média de Satisfação (1 a 5)", "Nota média")
    ax.set_ylim(0, 5)
    fig.tight_layout()
    return fig, "Satisfação Média", (
        "Comparação da nota média de satisfação entre clientes que cancelaram e os que permaneceram."
    )


CHART_REGISTRY = {
    "Status Geral dos Clientes": chart_status_geral,
    "Motivos de Cancelamento": chart_motivo_cancelamento,
    "Churn por Tipo de Contrato": chart_churn_por_contrato,
    "Churn por Tipo de Internet": chart_churn_por_internet,
    "Churn por Forma de Pagamento": chart_churn_por_pagamento,
    "Tempo Médio de Permanência": chart_tempo_permanencia,
    "Satisfação Média": chart_satisfacao,
}


def fig_to_png_bytes(fig):
    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=150, bbox_inches="tight")
    buf.seek(0)
    return buf.getvalue()


# ------------------------------------------------------------------
# RELATÓRIO ESCRITO (ANÁLISE GERAL) — usado no e-mail e no download .txt
# ------------------------------------------------------------------
def build_written_report(df):
    total = len(df)
    churned = int(df["is_churn"].sum())
    churn_rate = churned / total * 100
    stayed = int((df["Customer Status"] == "Stayed").sum())
    joined = int((df["Customer Status"] == "Joined").sum())

    cat_counts = df[df["is_churn"]]["Churn Category"].value_counts()
    top_cat = cat_counts.index[0]
    top_cat_pct = cat_counts.iloc[0] / churned * 100

    reason_counts = df[df["is_churn"]]["Churn Reason"].value_counts()
    top_reason = reason_counts.index[0]

    rate_contract = df.groupby("Contract")["is_churn"].mean() * 100
    rate_fiber = df[df["Internet Type"] == "Fiber Optic"]["is_churn"].mean() * 100
    rate_dsl = df[df["Internet Type"] == "DSL"]["is_churn"].mean() * 100

    tenure_churn = df.groupby("Churn Label")["Tenure in Months"].mean()
    charge_churn = df.groupby("Churn Label")["Monthly Charge"].mean()
    satisfaction_churn = df.groupby("Churn Label")["Satisfaction Score"].mean()

    revenue_lost = df[df["is_churn"]]["Total Charges"].sum()

    cat_labels_pt = {
        "Competitor": "Concorrência",
        "Attitude": "Atitude/Atendimento",
        "Dissatisfaction": "Insatisfação",
        "Price": "Preço",
        "Other": "Outro",
    }

    report = f"""
{COMPANY_NAME.upper()}
RELATÓRIO DE ANÁLISE DE CHURN — VISÃO GERAL E RECOMENDAÇÕES
=============================================================

1. PANORAMA GERAL
-----------------
Do total de {total:,} clientes analisados no trimestre, {churned:,} cancelaram o
serviço ({churn_rate:.1f}% de taxa de churn), {stayed:,} permaneceram ativos e
{joined:,} ingressaram na base. Uma taxa de churn acima de 25% é considerada
elevada para o setor de telecomunicações e indica a necessidade de ações de
retenção mais assertivas.

2. PRINCIPAIS MOTIVOS DE CANCELAMENTO
--------------------------------------
A categoria mais citada como motivo de cancelamento foi "{cat_labels_pt.get(top_cat, top_cat)}",
respondendo por {top_cat_pct:.1f}% dos casos. Entre os motivos específicos mais
recorrentes está "{top_reason}". De forma geral, a concorrência (ofertas e
dispositivos melhores) e questões de atendimento/atitude do suporte aparecem
como as causas mais frequentes, à frente de preço e insatisfação com o produto.

3. FATORES DE RISCO IDENTIFICADOS
-----------------------------------
- Tipo de contrato: clientes com contrato Mês a Mês cancelam a uma taxa de
  {rate_contract.get('Month-to-Month', 0):.1f}%, muito superior à de contratos de Um Ano
  ({rate_contract.get('One Year', 0):.1f}%) e Dois Anos ({rate_contract.get('Two Year', 0):.1f}%).
  O contrato mensal é, isoladamente, o maior preditor de cancelamento.
- Tipo de internet: clientes com Fibra Óptica apresentam taxa de churn de
  {rate_fiber:.1f}%, mais que o dobro da taxa observada em clientes DSL ({rate_dsl:.1f}%),
  sugerindo problemas de qualidade, preço ou concorrência nesse segmento.
- Tempo de permanência: clientes que cancelam têm, em média, {tenure_churn.get('Yes', 0):.1f}
  meses de casa, contra {tenure_churn.get('No', 0):.1f} meses dos que permanecem — o
  período inicial do relacionamento é o mais crítico para a retenção.
- Ticket médio: clientes que cancelam pagam em média R$ {charge_churn.get('Yes', 0):.2f}
  por mês, valor superior aos R$ {charge_churn.get('No', 0):.2f} pagos pelos que
  permanecem, reforçando a sensibilidade a preço em planos mais caros.
- Satisfação: a nota média de satisfação dos clientes que cancelam é de
  {satisfaction_churn.get('Yes', 0):.2f} (em uma escala de 1 a 5), muito abaixo da
  nota {satisfaction_churn.get('No', 0):.2f} atribuída pelos clientes que permanecem —
  um forte indício de que a insatisfação já é perceptível antes do cancelamento
  efetivo, o que abre espaço para ações preventivas.

4. IMPACTO FINANCEIRO
-----------------------
Os clientes que cancelaram no trimestre representam R$ {revenue_lost:,.2f} em
cobranças acumuladas, receita que deixa de se repetir nos próximos ciclos caso
esses clientes não sejam recuperados.

5. RECOMENDAÇÕES BASEADAS EM DADOS
--------------------------------------
a) Migração de contratos: criar incentivos comerciais (descontos progressivos,
   benefícios exclusivos) para migrar clientes de planos Mês a Mês para
   contratos de Um ou Dois Anos, já que esse é o fator com maior poder de
   redução de churn.

b) Monitoramento nos primeiros meses: implementar um programa de
   acompanhamento ativo (onboarding, check-ins e ofertas de boas-vindas) nos
   primeiros 3 a 6 meses de contrato, período em que o risco de cancelamento
   é mais alto.

c) Revisão da experiência de Fibra Óptica: investigar reclamações técnicas e
   comerciais específicas do serviço de Fibra Óptica, dado seu churn
   desproporcional em relação às demais tecnologias.

d) Ação sobre a concorrência: estruturar ofertas competitivas (dados extras,
   dispositivos, pacotes de streaming) direcionadas aos clientes com maior
   propensão a migrar para concorrentes, com base no Churn Score.

e) Treinamento de atendimento: como "atitude do atendimento" é um motivo
   recorrente, reforçar treinamentos de suporte e qualidade no atendimento
   pode reduzir cancelamentos evitáveis a baixo custo.

f) Pesquisa de satisfação contínua: usar a nota de satisfação como alerta
   antecipado de churn, contatando proativamente clientes com notas baixas
   antes que o cancelamento ocorra.

Este relatório foi gerado automaticamente com base nos dados do trimestre
analisado e tem caráter consultivo para apoiar decisões estratégicas de
retenção de clientes.
""".strip()
    return report
