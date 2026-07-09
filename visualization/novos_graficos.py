#!/usr/bin/env python3
# -*- coding: utf-8 -*-
""" Python scripts for...

"""

import os
import sys
import glob
import yaml
import argparse
import pickle
import pprint
from pathlib import Path

import numpy as np

import matplotlib as mpl
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

# 1. Configuração estrita para o padrão IEEE e LaTeX
mpl.use("pgf")  # Backend vetorial
mpl.rcParams.update(
    {
        "pgf.texsystem": "pdflatex",
        "font.family": "sans-serif",  # IEEE exige fontes sem serifa em figuras
        "text.usetex": True,  # Processamento real via LaTeX
        "pgf.rcfonts": False,
        "axes.formatter.use_mathtext": True,
        "pgf.preamble": "\n".join([
         r"\usepackage[utf8x]{inputenc}",
         r"\usepackage[T1]{fontenc}",
         r"\usepackage{tgheros}",
    ]),
    }
)

#plt.style.use('default')
#plt.style.use('classic')
#plt.style.use('ggplot')
#plt.style.use('seaborn')
#plt.style.use('Solarize_Light2')
#plt.style.use('bmh')
#plt.style.use('tex')


# Dados climáticos de exemplo
dados_exemplo = """time;temp;umid;pres;alti;pluv;category
2005-01-01;23.38;72.92;915.99;843.18;5.80;Aviso_chuva
2005-01-02;24.15;70.10;916.20;843.15;2.10;Normal
2005-01-03;22.80;85.50;914.50;843.20;15.40;Alerta_tempestade
2005-01-04;25.00;65.00;917.00;843.10;0.00;Normal
2005-01-05;23.90;78.30;915.10;843.12;8.20;Aviso_chuva
2005-01-06;21.10;90.20;913.40;843.25;22.10;Alerta_tempestade
2005-01-07;26.40;55.00;918.10;843.05;0.00;Normal
2005-01-08;24.80;68.90;916.00;843.11;1.50;Normal"""

#df = pd.read_csv(io.StringIO(dados_exemplo), sep=";", parse_dates=["time"])


if len(sys.argv) < 2:
  sys.exit("Error: Please provide a filename. Usage: python3 script.py <filename>")

fin = sys.argv[1]
file_path = Path(fin)

# Check if path does not exist or is not a regular file
if not file_path.is_file():
  sys.exit(f"Error: '{fin}' is not a valid file.")

name_out = fin.split("/")[2]

# 1. Carrega o arquivo CSV
df = pd.read_csv(fin, sep=";", parse_dates=["time"])

df["category"] = df["category"].str.replace("_", " ")


# 2. DIMENSÕES IEEE: Largura exata de 1 coluna da IEEE = 3.5 polegadas
# Altura proporcional (proporção áurea de ~0.75 para manter boa visibilidade)
largura_ieee = 3.5
altura_ieee = 2.8

#largura_ieee = 7.0
#altura_ieee = 5.6

#largura_ieee = 10.50
#altura_ieee = 8.40


fig, ax = plt.subplots(figsize=(largura_ieee, altura_ieee))

# --- GRÁFICO 2: DENSIDADE NUMÉRICA 2D (KDE PLOT) ---


# --- SOLUÇÃO DEFINITIVA DO ERRO ---
# Esta propriedade força o Matplotlib a converter todos os elementos visuais internos
# gerados pelo Seaborn (linhas, contornos, degradê e pontos) em uma imagem rasterizada compacta.
ax.set_rasterization_zorder(1)

# Desenhamos o KDE Plot com zorder inferior para ser englobado na rasterização
sns.kdeplot(
  data=df,
  x="temp",
  y="umid",
  fill=True,
  thresh=0.01,
  cmap="Blues",
  alpha=0.95,
  ax=ax,
  zorder=0
)

tamanhos_customizados = {
"x":              1,
"Aviso chuva":    2,
"Aviso amarelo":  3,
"Aviso laranja":  6,
"Aviso vermelho": 8,
}

cores_customizadas = {
"x":              "#969696",
"Aviso chuva":    "#21918C",
"Aviso amarelo":  "#FFE57F",
"Aviso laranja":  "#FFA726",
"Aviso vermelho": "#E53935"
}

# Desenhamos o Scatter Plot também dentro do limite de rasterização
sns.scatterplot(
  data=df,
  x="temp",
  y="umid",
  hue="category",
  #palette="Set1",
  palette=cores_customizadas,
  #s=3,
  size="category",
  sizes=tamanhos_customizados,
  edgecolor="black",
  linewidth=0.2,
  ax=ax,
  zorder=0,
  legend=False,
)

# Tamanho padrão da fonte IEEE para figuras
tamanho_fonte = 9

ax.set_title(r"\textbf{Analise de densidade}", fontsize=tamanho_fonte , pad=8)
ax.set_xlabel(r"Temperature ($^\circ$C)", fontsize=tamanho_fonte)
ax.set_ylabel(r"Relative Humidity (\%)", fontsize=tamanho_fonte)

# Garante que os números dos eixos usem strings textuais limpas (evita bugs do LaTeX)
ax.xaxis.set_major_formatter(mpl.ticker.FormatStrFormatter("%g"))
ax.yaxis.set_major_formatter(mpl.ticker.FormatStrFormatter("%g"))
ax.tick_params(axis="both", labelsize=tamanho_fonte - 1)

ax.grid(True, linestyle="--", alpha=0.3)

plt.tight_layout()

# 3. Salvando as saídas
img = "./" + name_out + "_densidade-2d.png"
plt.savefig(img, format='png', dpi=300, bbox_inches="tight")

img = "./" + name_out + "_densidade-2d.pgf"
plt.savefig(img, format='pgf', dpi=300, bbox_inches="tight")

print("GRAFICO DENSIDADE")
#========================================================

# --- GRÁFICO 3: RADAR / ESTRELA (MÉDIAS POR CATEGORIA) ---
# O gráfico de radar precisa de coordenadas polares especiais
fig = plt.subplots(figsize=(largura_ieee, altura_ieee))
ax_radar = plt.subplot(1, 1, 1, polar=True)

#fig, ax_radar = plt.subplots(figsize=(largura_ieee, altura_ieee))


# Normalizando os dados para a mesma escala (0 a 1) para o radar fazer sentido
df_norm = df.copy()
for col in ["temp", "umid", "pluv"]:
    df_norm[col] = (df[col] - df[col].min()) / (df[col].max() - df[col].min())

# Agrupando a média por categoria
agrupado = df_norm.groupby("category")[["temp", "umid", "pluv"]].mean()

variaveis = list(agrupado.columns)
num_vars = len(variaveis)

# Calcula os ângulos de cada linha do radar
angulos = np.linspace(0, 1.8 * np.pi, num_vars, endpoint=False).tolist()
angulos += angulos[:1]  # Fecha o círculo do radar

# Plota a assinatura climática de cada categoria
cores_customizadas = {
"x":              "#969696",
"Aviso chuva":    "#21918C",
"Aviso amarelo":  "#FFE57F",
"Aviso laranja":  "#FFA726",
"Aviso vermelho": "#E53935"
}

cores = {"Aviso vermelho": "red", "Aviso laranja": "orange", "Aviso amarelo": "yellow", "Aviso chuva": "#21918C", "x": "#969696"}
for cat in agrupado.index:
    valores = agrupado.loc[cat].tolist()
    valores += valores[:1]  # Fecha o círculo do radar
    ax_radar.plot(angulos, valores, label=cat, color=cores.get(cat, "blue"))
    ax_radar.fill(angulos, valores, color=cores.get(cat, "blue"), alpha=0.2)

# Ajustes das legendas do radar
ax_radar.set_xticks(angulos[:-1])
ax_radar.set_xticklabels(variaveis)
plt.title("Assinatura Climática por Alerta", pad=8)
plt.legend(loc="lower center", bbox_transform=fig[0].transFigure, bbox_to_anchor=(0.85, 0.05))

plt.tight_layout()

# 3. Salvando as saídas
img = "./" + name_out + "_radar.png"
plt.savefig(img, format='png', dpi=300, bbox_inches="tight")

img = "./" + name_out + "_radar.pgf"
plt.savefig(img, format='pgf', dpi=300, bbox_inches="tight")

print("RADAR / ESTRELA (MÉDIAS POR CATEGORIA)")

#========================================================

# 2. Converter a coluna 'time' para o formato de data (datetime)

df_hist_mes = df.copy()

df_hist_mes['time'] = pd.to_datetime(df_hist_mes['time'])

# 3. Extrair o número do mês (1 a 12) para uma nova coluna
df_hist_mes['mes'] = df_hist_mes['time'].dt.month

# 4. Agrupar os dados por mês e somar o volume de chuva (pluv)
chuva_por_mes = df_hist_mes.groupby('mes')['pluv'].sum()/20

# 5. Criar uma lista de nomes dos meses para deixar o gráfico legível
nomes_meses = ['Jan', 'Fev', 'Mar', 'Abr', 'Mai', 'Jun', 'Jul', 'Ago', 'Set', 'Out', 'Nov', 'Dez']
# Garante que apenas os meses presentes nos dados apareçam no eixo X
meses_presentes = [nomes_meses[m - 1] for m in chuva_por_mes.index]

# 6. Plotar o gráfico de barras (comportamento visual de histograma por categoria)
plt.figure(figsize=(largura_ieee, altura_ieee))

plt.bar(meses_presentes, chuva_por_mes.values, color='skyblue', edgecolor='black')

# 7. Configurações visuais do gráfico
plt.title('Média de Precipitação mensal', fontsize=10, fontweight='bold')
plt.xlabel('Meses do Ano', fontsize=7)
plt.ylabel('Precipitação Média (mm)', fontsize=7)
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.xticks(rotation=45)
plt.locator_params(axis='y', nbins=9)
plt.tick_params(axis='both', labelsize=7)

# 8. Salvando as saídas
plt.tight_layout()

# 3. Salvando as saídas
img = "./" + name_out + "_histo_mes.png"
plt.savefig(img, format='png', dpi=300, bbox_inches="tight")

img = "./" + name_out + "_histo_mes.pgf"
plt.savefig(img, format='pgf', dpi=300, bbox_inches="tight")

print("GRAFICO Histograma mes")
#========================================================

df_hist_dia = df.copy()

# 2. Converter a coluna 'time' para datetime
df_hist_dia['time'] = pd.to_datetime(df_hist_dia['time'])

# 3. Extrair o Mês e o Dia separadamente
df_hist_dia['mes'] = df_hist_dia['time'].dt.month
df_hist_dia['dia'] = df_hist_dia['time'].dt.day


# 4. Agrupar por [mês, dia] e calcular a média da chuva (pluv) e da temperatura (temp)
chuva_temp_diaria = df_hist_dia.groupby(['mes', 'dia'])[['pluv', 'temp']].mean().reset_index()

# 5. Criar uma string de formatação "DD/MM" para o eixo X
chuva_temp_diaria['data_formatada'] = chuva_temp_diaria['dia'].astype(str).str.zfill(2) + '/' + chuva_temp_diaria['mes'].astype(str).str.zfill(2)

# 6. Configurar o gráfico principal (Eixo Y da Esquerda - Chuva)
fig, ax1 = plt.subplots(figsize=(largura_ieee, altura_ieee))

ax1.set_rasterization_zorder(1)
ax1.xaxis.set_major_formatter(mpl.ticker.FormatStrFormatter("%g"))
ax1.yaxis.set_major_formatter(mpl.ticker.FormatStrFormatter("%g"))
ax1.tick_params(axis="both", labelsize=tamanho_fonte - 1)

# Plotar as barras ultra-finas de chuva
ax1.bar(chuva_temp_diaria['data_formatada'], chuva_temp_diaria['pluv'], color='dodgerblue', width=0.5, edgecolor='none', label=r"Chuva (mm)")

# Filtrar e plotar os pontos vermelhos para chuvas > 12mm
dias_criticos = chuva_temp_diaria[chuva_temp_diaria['pluv'] > 12]
ax1.scatter(dias_criticos['data_formatada'], dias_criticos['pluv'], color='red', s=1, zorder=1, label=r"Chuva > 12mm")

# Configurações do Eixo X e do primeiro Eixo Y
ax1.set_xlabel(r"Dia", fontsize=tamanho_fonte)
ax1.set_ylabel(r"Precipitação Média (mm)", fontsize=7, color='dodgerblue')
ax1.tick_params(axis='y', labelcolor='dodgerblue', labelsize=7)
ax1.tick_params(axis='x', rotation=45, labelsize=7)
ax1.xaxis.set_major_locator(plt.MaxNLocator(12))
ax1.locator_params(axis='y', nbins=9)
ax1.grid(axis='y', linestyle='--', alpha=0.5)

# --- NOVA ALTERAÇÃO: EIXO Y SECUNDÁRIO (Eixo da Direita - Temperatura) ---
ax2 = ax1.twinx()
ax2.set_rasterization_zorder(1)

# Plotar a linha de temperatura média diária (cor laranja/coral para contrastar)
ax2.plot(chuva_temp_diaria['data_formatada'], chuva_temp_diaria['temp'], color='coral', linewidth=0.3, label=r"Temp. Média ($^\circ$C)")

# Configurações do segundo Eixo Y
ax2.set_ylabel(r"Temperatura Média ($^\circ$C)", fontsize=7, color='coral')
ax2.tick_params(axis='y', labelcolor='coral', labelsize=7)
ax2.locator_params(axis='y', nbins=10) # Quantidade de divisões para a temperatura
# ------------------------------------------------------------------------

# Título e legenda unificada
plt.title(r"Média Diária de Chuva e Temperatura anual", fontsize=9, fontweight='bold')

# Junta as legendas de ambos os eixos em uma única caixa
#linhas1, labels1 = ax1.get_legend_handles_labels()
#linhas2, labels2 = ax2.get_legend_handles_labels()
#ax1.legend(linhas1 + linhas1, labels1 + labels2, loc='upper right')


# 8. Salvando as saídas
plt.tight_layout()

# 3. Salvando as saídas
img = "./" + name_out + "_histo_dia.png"
plt.savefig(img, format='png', dpi=300, bbox_inches="tight")

img = "./" + name_out + "_histo_dia.pgf"
plt.savefig(img, format='pgf', dpi=300, bbox_inches="tight")

print("GRAFICO Histograma dia")


sys.exit(0)
