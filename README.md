# 📡 Let's talk about data — Análise de Churn de Clientes

Projeto final da disciplina **DataViz com Python** (Pós-graduação em Gestão
Estratégica de Dados). Painel multipágina em Streamlit para análise de churn
de clientes de uma operadora de telecomunicações.

## Estrutura do projeto

```
lets-talk-about-data/
├── app.py                              # Página inicial (Home)
├── utils.py                            # Funções compartilhadas (dados, gráficos, relatório)
├── data/
│   └── telco.csv                       # Base de dados
├── pages/
│   ├── 1_📊_Tabela.py                   # Tabelas estáticas
│   ├── 2_📈_Graficos.py                 # Gráficos de barras verticais
│   ├── 3_📧_Envio_por_Email.py          # Envio de gráfico ou relatório por e-mail
│   └── 4_📥_Download_Relatorio.py       # Download do relatório em .txt
├── .streamlit/
│   └── secrets.toml.example            # Modelo de configuração de e-mail
├── requirements.txt
└── README.md
```

## Como rodar localmente

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Configurando o envio de e-mail

A página de envio de e-mail usa `smtplib` com as credenciais do remetente
guardadas em **Streamlit Secrets** (nunca no código).

1. Copie `.streamlit/secrets.toml.example` para `.streamlit/secrets.toml`.
2. Preencha `sender_address` e `sender_password`.
   - Se usar Gmail, gere uma **Senha de App** em
     https://myaccount.google.com/apppasswords (não use a senha normal da conta).
3. O arquivo `secrets.toml` real **não deve** ser enviado ao GitHub (já está
   no `.gitignore`).

No **Streamlit Community Cloud**, em vez do arquivo, cadastre os mesmos
valores em: `App > Settings > Secrets`.

## Deploy no Streamlit Community Cloud

1. Suba este projeto para um repositório **público** no GitHub.
2. Acesse https://share.streamlit.io e conecte o repositório.
3. Defina `app.py` como arquivo principal.
4. Em **Advanced settings > Secrets**, cole o conteúdo do seu
   `secrets.toml` preenchido.
5. Configure o nome do app para que a URL final seja
   `felipe-carvalho.streamlit.app` (em **Settings > General > App URL**,
   caso o subdomínio esteja disponível para sua conta).
6. Clique em **Deploy**.

## Sobre os dados

O dataset (`data/telco.csv`) contém informações de clientes de uma operadora
de telecomunicações, incluindo dados demográficos, serviços contratados,
cobranças e indicadores de satisfação e cancelamento (churn), usados como
base para todas as tabelas, gráficos e para o relatório escrito gerado
automaticamente pelo painel.
