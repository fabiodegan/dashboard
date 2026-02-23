import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# Configuração da Página (Simulando Integração ERP)
st.set_page_config(page_title="Automotive Lean SCM Dashboard", layout="wide")

# Fundamentação Teórica: OEE e Lead Time conforme Slack et al. (2018)
st.title("🚗 Dashboard Executivo: SCM Metal-Mecânico & Lean")
st.markdown("""
*Monitoramento de Fluxo e Desperdícios conforme **Bowersox et al. (2014)** e **Womack & Jones (2004)**.*
""")

# Simulação de base de dados (Inspirado em datasets do Hugging Face: 'supply-chain-data')
@st.cache_data
def load_data():
    data = {
        'Local': ['Porto Santos', 'Fábrica (WIP)', 'Trânsito (Cegonha)', 'Concessionárias'],
        'Status_Estoque': [450, 120, 85, 310], # Unidades
        'Lead_Time_Dias': [12, 3, 5, 15],
        'Custo_Retido_M': [4.5, 1.2, 0.8, 3.1], # Milhões R$
        'Risco_KRI': [0.2, 0.1, 0.4, 0.15] # Probabilidade de atraso
    }
    return pd.DataFrame(data)

df = load_data()

# --- CAMADA DE KPIS (DIMENSÃO FINANCEIRA E CLIENTE) ---
col1, col2, col3, col4 = st.columns(4)
col1.metric("Ciclo de Caixa (Cash-to-Cash)", "42 dias", "-2 dias (Lean)")
col2.metric("OTIF Global", "94.2%", "1.5%")
col3.metric("Custo Total de Servir", "R$ 12.4M", "Risco de Alta (Portos)")
col4.metric("Sugestões Kaizen (Mês)", "128", "Ativo (Humano)")

st.divider()

# --- VISUALIZAÇÃO DE FLUXO (LEAN MANUFACTURING) ---
col_left, col_right = st.columns([2, 1])

with col_left:
    st.subheader("📦 Visibilidade de Estoque na Cadeia (Push vs Pull)")
    fig_estoque = px.bar(df, x='Local', y='Status_Estoque', color='Risco_KRI',
                         title="Volume por Elo da Cadeia vs. Risco de Atraso",
                         color_continuous_scale='RdYlGn_r')
    st.plotly_chart(fig_estoque, use_container_width=True)

with col_right:
    st.subheader("⚠️ KRIs: Alertas Preditivos (OKAI)")
    for index, row in df.iterrows():
        if row['Risco_KRI'] > 0.3:
            st.error(f"Alerta em {row['Local']}: Lead Time subiu para {row['Lead_Time_Dias']} dias.")
        else:
            st.success(f"{row['Local']}: Operação Normal.")

# --- DIMENSÃO FINANCEIRA E CUSTOS ---
st.subheader("💰 Capital Imobilizado por Elos Logísticos")
fig_pizza = px.pie(df, values='Custo_Retido_M', names='Local', hole=0.4,
                   title="Distribuição de Custos (Desperdício de Inventário Parado)")
st.plotly_chart(fig_pizza)

st.info("Nota Técnica: Este dashboard deve ser conectado via API ao seu Banco de Dados (SQL/ERP) para atualização em tempo real.")
