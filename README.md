# 📊 Dashboard de RH e People Analytics

## 🎯 Objetivo do Projeto
Este projeto desenvolve um dashboard completo de análise de Recursos Humanos usando Power BI, fornecendo insights estratégicos sobre:
- **Turnover e Retenção** de funcionários
- **Performance e Produtividade** das equipes
- **Diversidade e Inclusão** organizacional
- **Análise Salarial** e estrutura de cargos

## 🔍 Principais KPIs e Métricas

### 📈 **Turnover e Retenção**
- Taxa de Turnover mensal/anual
- Tempo médio de permanência na empresa
- Taxa de retenção por departamento
- Principais motivos de desligamento
- Previsão de turnover usando dados históricos

### ⭐ **Performance e Produtividade**
- Distribuição de avaliações de performance
- Evolução da performance ao longo do tempo
- Correlação entre performance e promoções
- Identificação de top performers
- Análise de metas atingidas vs. estabelecidas

### 🌍 **Diversidade e Inclusão**
- Distribuição por gênero, idade e etnia
- Equidade salarial entre grupos
- Representatividade em cargos de liderança
- Evolução da diversidade ao longo do tempo
- Gap salarial por diferentes segmentos

### 💰 **Análise Salarial**
- Faixas salariais por cargo e departamento
- Análise de competitividade salarial
- Evolução salarial dos funcionários
- Orçamento total de folha de pagamento
- ROI de investimentos em pessoas

## 🗂️ Estrutura do Projeto

```
projeto-de-analise/
├── 📁 dados/                    # Datasets simulados
│   ├── funcionarios.csv        # Dados principais dos funcionários
│   ├── cargos.csv              # Informações de cargos e níveis
│   ├── departamentos.csv       # Estrutura organizacional
│   ├── avaliacoes.csv          # Histórico de avaliações
│   └── movimentacoes.csv       # Admissões e demissões
├── 📁 scripts/                 # Scripts de geração de dados
│   ├── gerar_dados_rh.py       # Script principal de geração
│   └── requirements.txt        # Dependências Python
├── 📁 dashboards/              # Arquivos Power BI
│   └── rh_analytics.pbix       # Dashboard principal
├── 📁 documentacao/            # Documentação e insights
│   ├── kpis_definicoes.md      # Definições dos KPIs
│   ├── insights_descobertos.md # Principais descobertas
│   └── guia_uso.md            # Manual do usuário
└── README.md                   # Este arquivo
```

## 🎨 Páginas do Dashboard

### 1️⃣ **Página Inicial - Visão Geral**
- KPIs principais em cards
- Headcount atual e evolução
- Distribuição por departamentos
- Alertas e tendências importantes

### 2️⃣ **Turnover & Retenção**
- Gráficos de turnover por período
- Análise de sobrevivência dos funcionários
- Heatmap de turnover por departamento
- Previsões e tendências

### 3️⃣ **Performance & Produtividade**
- Distribuição de notas de performance
- Rankings de top performers
- Correlações performance vs. benefícios
- Evolução individual de funcionários

### 4️⃣ **Diversidade & Inclusão**
- Pirâmide etária da organização
- Representatividade por gênero e etnia
- Análise de gaps salariais
- Progresso das metas de D&I

### 5️⃣ **Análise Salarial**
- Boxplots de salários por cargo
- Análise de competitividade externa
- Evolução salarial histórica
- Orçamento e projeções

## 🛠️ Ferramentas Utilizadas

- **Power BI Desktop** - Desenvolvimento do dashboard
- **Python** - Geração de dados simulados
- **Pandas** - Manipulação de dados
- **Faker** - Geração de dados realísticos
- **DAX** - Medidas e cálculos avançados

## 🚀 Como Executar o Projeto

### Pré-requisitos
- Power BI Desktop instalado
- Python 3.8+ (para gerar os dados)
- Bibliotecas Python: pandas, faker, numpy, datetime

### Passo a Passo
1. **Clone ou baixe o projeto**
2. **Execute o script de geração de dados:**
   ```bash
   cd scripts
   pip install -r requirements.txt
   python gerar_dados_rh.py
   ```
3. **Abra o Power BI Desktop**
4. **Importe o arquivo `rh_analytics.pbix`**
5. **Atualize as conexões de dados** apontando para a pasta `dados/`
6. **Explore os dashboards!** 📊

## 📈 Principais Insights Esperados

### 🔍 **Descobertas Típicas:**
- Departamentos com maior rotatividade
- Perfil dos funcionários de alta performance
- Correlações entre salário e retenção
- Gaps de diversidade a serem endereçados
- Padrões sazonais de contratação/demissão

### 🎯 **Valor para o Negócio:**
- Redução de custos de recrutamento
- Melhoria no planejamento de carreira
- Estratégias baseadas em dados para retenção
- Compliance com metas de diversidade
- Otimização da estrutura salarial

## 📊 Medidas DAX Principais

```dax
// Taxa de Turnover
Taxa Turnover = 
DIVIDE(
    [Total Demissões],
    [Headcount Médio],
    0
) * 100

// Tempo Médio na Empresa
Tempo Médio Empresa = 
AVERAGEX(
    'Funcionarios',
    DATEDIFF('Funcionarios'[Data Admissão], TODAY(), DAY) / 365.25
)

// Gap Salarial por Gênero
Gap Salarial = 
VAR SalárioMasculino = CALCULATE(AVERAGE('Funcionarios'[Salário]), 'Funcionarios'[Gênero] = "Masculino")
VAR SalárioFeminino = CALCULATE(AVERAGE('Funcionarios'[Salário]), 'Funcionarios'[Gênero] = "Feminino")
RETURN DIVIDE(SalárioMasculino - SalárioFeminino, SalárioMasculino, 0) * 100
```

## 🎓 Aprendizados e Habilidades Desenvolvidas

- **Análise de People Analytics**
- **Modelagem de dados de RH**
- **Visualização de dados avançada**
- **Cálculos estatísticos em DAX**
- **Design de dashboards executivos**
- **Storytelling com dados**

## 📞 Próximos Passos

- [ ] Integração com dados reais de HRIS
- [ ] Implementação de Machine Learning para previsões
- [ ] Dashboard mobile para gestores
- [ ] Alertas automáticos via Power Automate
- [ ] Análise de sentimento de pesquisas internas

---

**Desenvolvido para demonstrar capacidades em People Analytics e Power BI** 🚀

*Última atualização: Setembro 2025*