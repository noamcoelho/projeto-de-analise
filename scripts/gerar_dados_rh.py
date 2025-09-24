"""
Script para gerar dados simulados para o Dashboard de People Analytics
Gera dados por meio de random controlado
"""

import pandas as pd
import numpy as np
from faker import Faker
from datetime import datetime, timedelta
import random
import os

# Configurando seeds 
np.random.seed(42)
random.seed(42)
fake = Faker('pt_BR')
Faker.seed(42)

# configurando a quantidade de dados
NUM_FUNCIONARIOS = 500
NUM_DEPARTAMENTOS = 8
NUM_CARGOS = 25
ANOS_HISTORICO = 5

# Criar pasta de dados se não existir
dados_dir = os.path.join('..', 'dados')
if not os.path.exists(dados_dir):
    os.makedirs(dados_dir)

def gerar_departamentos():
    # Departamentos 
    departamentos = [
        {'id_departamento': 1, 'nome': 'Tecnologia', 'sigla': 'TI'},
        {'id_departamento': 2, 'nome': 'Recursos Humanos', 'sigla': 'RH'},
        {'id_departamento': 3, 'nome': 'Vendas', 'sigla': 'VND'},
        {'id_departamento': 4, 'nome': 'Marketing', 'sigla': 'MKT'},
        {'id_departamento': 5, 'nome': 'Financeiro', 'sigla': 'FIN'},
        {'id_departamento': 6, 'nome': 'Operações', 'sigla': 'OPS'},
        {'id_departamento': 7, 'nome': 'Jurídico', 'sigla': 'JUR'},
        {'id_departamento': 8, 'nome': 'Diretoria', 'sigla': 'DIR'}
    ]
    return pd.DataFrame(departamentos)

def gerar_cargos():
    # Cargos e níveis por departamento
    cargos = [
        # Tecnologia
        {'id_cargo': 1, 'nome': 'Desenvolvedor Jr', 'nivel': 'Júnior', 'id_departamento': 1, 'salario_base': 4500},
        {'id_cargo': 2, 'nome': 'Desenvolvedor Pleno', 'nivel': 'Pleno', 'id_departamento': 1, 'salario_base': 7000},
        {'id_cargo': 3, 'nome': 'Desenvolvedor Senior', 'nivel': 'Sênior', 'id_departamento': 1, 'salario_base': 12000},
        {'id_cargo': 4, 'nome': 'Tech Lead', 'nivel': 'Especialista', 'id_departamento': 1, 'salario_base': 15000},
        {'id_cargo': 5, 'nome': 'Gerente de TI', 'nivel': 'Gestão', 'id_departamento': 1, 'salario_base': 18000},
        
        # RH
        {'id_cargo': 6, 'nome': 'Analista de RH Jr', 'nivel': 'Júnior', 'id_departamento': 2, 'salario_base': 3500},
        {'id_cargo': 7, 'nome': 'Analista de RH Pleno', 'nivel': 'Pleno', 'id_departamento': 2, 'salario_base': 5500},
        {'id_cargo': 8, 'nome': 'Coordenador de RH', 'nivel': 'Coordenação', 'id_departamento': 2, 'salario_base': 8000},
        {'id_cargo': 9, 'nome': 'Gerente de RH', 'nivel': 'Gestão', 'id_departamento': 2, 'salario_base': 12000},
        
        # Vendas
        {'id_cargo': 10, 'nome': 'Vendedor Jr', 'nivel': 'Júnior', 'id_departamento': 3, 'salario_base': 3000},
        {'id_cargo': 11, 'nome': 'Vendedor Pleno', 'nivel': 'Pleno', 'id_departamento': 3, 'salario_base': 4500},
        {'id_cargo': 12, 'nome': 'Vendedor Senior', 'nivel': 'Sênior', 'id_departamento': 3, 'salario_base': 6500},
        {'id_cargo': 13, 'nome': 'Coordenador de Vendas', 'nivel': 'Coordenação', 'id_departamento': 3, 'salario_base': 9000},
        {'id_cargo': 14, 'nome': 'Gerente de Vendas', 'nivel': 'Gestão', 'id_departamento': 3, 'salario_base': 15000},
        
        # Marketing
        {'id_cargo': 15, 'nome': 'Analista de Marketing Jr', 'nivel': 'Júnior', 'id_departamento': 4, 'salario_base': 3800},
        {'id_cargo': 16, 'nome': 'Analista de Marketing Pleno', 'nivel': 'Pleno', 'id_departamento': 4, 'salario_base': 6000},
        {'id_cargo': 17, 'nome': 'Especialista em Marketing', 'nivel': 'Especialista', 'id_departamento': 4, 'salario_base': 9000},
        {'id_cargo': 18, 'nome': 'Gerente de Marketing', 'nivel': 'Gestão', 'id_departamento': 4, 'salario_base': 13000},
        
        # Financeiro
        {'id_cargo': 19, 'nome': 'Analista Financeiro Jr', 'nivel': 'Júnior', 'id_departamento': 5, 'salario_base': 4000},
        {'id_cargo': 20, 'nome': 'Analista Financeiro Pleno', 'nivel': 'Pleno', 'id_departamento': 5, 'salario_base': 6500},
        {'id_cargo': 21, 'nome': 'Controller', 'nivel': 'Especialista', 'id_departamento': 5, 'salario_base': 12000},
        {'id_cargo': 22, 'nome': 'Gerente Financeiro', 'nivel': 'Gestão', 'id_departamento': 5, 'salario_base': 16000},
        
        # Operações/Outros
        {'id_cargo': 23, 'nome': 'Analista de Operações', 'nivel': 'Pleno', 'id_departamento': 6, 'salario_base': 5000},
        {'id_cargo': 24, 'nome': 'Advogado', 'nivel': 'Especialista', 'id_departamento': 7, 'salario_base': 10000},
        {'id_cargo': 25, 'nome': 'Diretor', 'nivel': 'Diretoria', 'id_departamento': 8, 'salario_base': 25000}
    ]
    return pd.DataFrame(cargos)

def gerar_funcionarios(cargos_df):
    # Dados gerais dos funcionários 
    funcionarios = []
    
    for i in range(1, NUM_FUNCIONARIOS + 1):
        # Decidindo o cargo por meio do "id_cargo"
        cargo = np.random.choice(cargos_df['id_cargo'].values, p=get_distribuicao_cargos()) # o p se trata da probabilidade de cada cargo ser escolhido
        cargo_info = cargos_df[cargos_df['id_cargo'] == cargo].iloc[0]
        
        # Dados pessoais
        genero = np.random.choice(['Masculino', 'Feminino'], p=[0.55, 0.45])
        nome = fake.first_name_male() if genero == 'Masculino' else fake.first_name_female()
        sobrenome = fake.last_name()
        
        # Gerar idade baseada no nível do cargo
        idade = gerar_idade_por_nivel(cargo_info['nivel'])
        
        # Data de nascimento
        data_nascimento = datetime.now() - timedelta(days=idade * 365.25)
        
        # Data de admissão (últimos 5 anos)
        dias_admissao = np.random.exponential(365) % (ANOS_HISTORICO * 365)
        data_admissao = datetime.now() - timedelta(days=dias_admissao) # Timedelta esta para subtrair dias da data atual
        
        # Salário com variação de 20% do salário base
        salario = cargo_info['salario_base'] * np.random.uniform(0.8, 1.2)
        
        # Status (ativo/inativo)
        # 15% de chance de estar inativo (demitido)
        status = 'Ativo' if np.random.random() > 0.15 else 'Inativo'
        
        # Data de demissão (se inativo)
        data_demissao = None
        if status == 'Inativo':
            dias_demissao = np.random.randint(0, int(dias_admissao))
            data_demissao = data_admissao + timedelta(days=dias_demissao)
        
        # Etnia
        etnia = np.random.choice(['Branco', 'Pardo', 'Negro', 'Amarelo', 'Indígena'], 
                               p=[0.43, 0.46, 0.08, 0.02, 0.01])
        
        # Escolaridade baseada no cargo
        escolaridade = gerar_escolaridade_por_cargo(cargo_info['nivel'])
        
        funcionario = {
            'id_funcionario': i,
            'nome_completo': f"{nome} {sobrenome}",
            'nome': nome,
            'sobrenome': sobrenome,
            'genero': genero,
            'idade': idade,
            'data_nascimento': data_nascimento.date(),
            'etnia': etnia,
            'escolaridade': escolaridade,
            'data_admissao': data_admissao.date(),
            'data_demissao': data_demissao.date() if data_demissao else None,
            'status': status,
            'id_cargo': cargo,
            'salario': round(salario, 2),
            'email': f"{nome.lower()}.{sobrenome.lower()}@empresa.com",
            'telefone': fake.phone_number()
        }
        
        funcionarios.append(funcionario)
    
    return pd.DataFrame(funcionarios)

def get_distribuicao_cargos():
    """Define distribuição de cargos"""
    # Probabilidades para cada cargo (25 cargos total)
    probs = [
        # As probabilidades estão separadas por vírgula pois são elementos de uma lista
        # TI (5 cargos): 25% dos funcionários
        0.08, 0.07, 0.05, 0.03, 0.02, # as probabilidades estão separadas por vírgula pois são elementos de uma lista
        # RH (4 cargos): 8% dos funcionários  
        0.03, 0.02, 0.02, 0.01,
        # Vendas (5 cargos): 30% dos funcionários
        0.12, 0.10, 0.05, 0.02, 0.01,
        # Marketing (4 cargos): 12% dos funcionários
        0.04, 0.04, 0.03, 0.01,
        # Financeiro (4 cargos): 10% dos funcionários
        0.04, 0.03, 0.02, 0.01,
        # Operações: 12% dos funcionários
        0.12,
        # Jurídico: 2% dos funcionários
        0.02,
        # Diretoria: 1% dos funcionários
        0.01
    ]
    
    return np.array(probs) / sum(probs)  # Normalizar a distribuição das probabilidades

def gerar_idade_por_nivel(nivel):
    """Gera idade baseada no nível hierárquico"""
    if nivel == 'Júnior':
        return np.random.normal(25, 3)
    elif nivel == 'Pleno':
        return np.random.normal(30, 4)
    elif nivel == 'Sênior':
        return np.random.normal(35, 5)
    elif nivel == 'Especialista':
        return np.random.normal(38, 6)
    elif nivel == 'Coordenação':
        return np.random.normal(40, 5)
    elif nivel == 'Gestão':
        return np.random.normal(45, 6)
    elif nivel == 'Diretoria':
        return np.random.normal(50, 8)
    else:
        return np.random.normal(32, 8)

def gerar_escolaridade_por_cargo(nivel):
    """Gera escolaridade baseada no nível do cargo"""
    if nivel in ['Júnior', 'Pleno']:
        return np.random.choice(['Ensino Médio', 'Superior Incompleto', 'Superior Completo'], 
                              p=[0.2, 0.3, 0.5])
    elif nivel in ['Sênior', 'Especialista']:
        return np.random.choice(['Superior Completo', 'Pós-graduação'], p=[0.3, 0.7])
    else:  # Coordenação, Gestão, Diretoria
        return np.random.choice(['Superior Completo', 'Pós-graduação', 'Mestrado', 'Doutorado'], 
                              p=[0.2, 0.5, 0.25, 0.05])

def gerar_avaliacoes(funcionarios_df):
    """Gera histórico de avaliações de performance"""
    # A avaliação é útil para funcionários ativos e inativos
    avaliacoes = []

    for _, funcionario in funcionarios_df.iterrows(): # o _ é usado para ignorar o índice
        # Número de avaliações baseado no tempo na empresa
        data_admissao = pd.to_datetime(funcionario['data_admissao'])
        data_fim = pd.to_datetime(funcionario['data_demissao']) if funcionario['data_demissao'] else datetime.now()

        # Avaliações semestrais
        num_avaliacoes = int((data_fim - data_admissao).days / 180)
        
        for i in range(min(num_avaliacoes, 10)):  # Máximo 10 avaliações por pessoa
            data_avaliacao = data_admissao + timedelta(days=(i + 1) * 180)
            
            # Score de performance (1-5) com distribuição realística
            # Maioria entre 3-4, poucos 5 e poucos 1-2
            score = np.random.choice([1, 2, 3, 4, 5], p=[0.05, 0.10, 0.35, 0.40, 0.10])
            
            # Comentários baseados no score
            comentarios = {
                1: "Abaixo das expectativas. Necessita desenvolvimento.",
                2: "Atende parcialmente as expectativas.",
                3: "Atende as expectativas do cargo.",
                4: "Supera as expectativas. Bom desempenho.",
                5: "Excepcional. Performance acima da média."
            }
            
            avaliacao = {
                'id_avaliacao': len(avaliacoes) + 1, # len(avaliacoes) + 1 para garantir um ID único
                'id_funcionario': funcionario['id_funcionario'],
                'data_avaliacao': data_avaliacao.date(),
                'score_performance': score,
                'comentario': comentarios[score],
                'periodo': f"{data_avaliacao.year}-{(data_avaliacao.month-1)//6 + 1}º Sem"
            }
            
            avaliacoes.append(avaliacao)
    
    return pd.DataFrame(avaliacoes)

def gerar_movimentacoes(funcionarios_df):
    """Gera histórico de admissões e demissões"""
    movimentacoes = []
    
    for _, funcionario in funcionarios_df.iterrows():
        # Admissão
        movimentacao_admissao = {
            'id_movimentacao': len(movimentacoes) + 1,
            'id_funcionario': funcionario['id_funcionario'],
            'tipo_movimentacao': 'Admissão',
            'data_movimentacao': funcionario['data_admissao'],
            'motivo': 'Contratação',
            'observacoes': 'Novo funcionário'
        }
        movimentacoes.append(movimentacao_admissao)
        
        # Demissão (se aplicável)
        if funcionario['status'] == 'Inativo' and funcionario['data_demissao']:
            motivos_demissao = [
                'Pedido de demissão',
                'Demissão sem justa causa', 
                'Demissão por justa causa',
                'Término de contrato',
                'Aposentadoria',
                'Fim do período de experiência'
            ]
            
            # Distribuição de motivos
            motivo = np.random.choice(motivos_demissao, 
                                    p=[0.40, 0.25, 0.05, 0.15, 0.05, 0.10]) # 40% pedido, 25% sem justa causa por exemplo
            
            movimentacao_demissao = {
                'id_movimentacao': len(movimentacoes) + 1, # len(movimentacoes) + 1 para garantir um ID único
                'id_funcionario': funcionario['id_funcionario'],
                'tipo_movimentacao': 'Demissão',
                'data_movimentacao': funcionario['data_demissao'],
                'motivo': motivo,
                'observacoes': f'Desligamento - {motivo}'
            }
            movimentacoes.append(movimentacao_demissao)
    
    return pd.DataFrame(movimentacoes)

def main():
    """Função principal que gera todos os datasets"""
    print(" Gerando dados de RH...")
    
    # Gerar datasets
    print(" Gerando departamentos...")
    df_departamentos = gerar_departamentos()
    
    print(" Gerando cargos...")
    df_cargos = gerar_cargos()
    
    print(" Gerando funcionários...")
    df_funcionarios = gerar_funcionarios(df_cargos)
    
    print(" Gerando avaliações...")
    df_avaliacoes = gerar_avaliacoes(df_funcionarios)
    
    print(" Gerando movimentações...")
    df_movimentacoes = gerar_movimentacoes(df_funcionarios)
    
    # Salvar arquivos CSV
    print("\n Salvando arquivos...")
    
    df_departamentos.to_csv(os.path.join(dados_dir, 'departamentos.csv'), index=False, encoding='utf-8')
    print("✅ departamentos.csv")
    
    df_cargos.to_csv(os.path.join(dados_dir, 'cargos.csv'), index=False, encoding='utf-8')
    print("✅ cargos.csv")
    
    df_funcionarios.to_csv(os.path.join(dados_dir, 'funcionarios.csv'), index=False, encoding='utf-8')
    print("✅ funcionarios.csv")
    
    df_avaliacoes.to_csv(os.path.join(dados_dir, 'avaliacoes.csv'), index=False, encoding='utf-8')
    print("✅ avaliacoes.csv")
    
    df_movimentacoes.to_csv(os.path.join(dados_dir, 'movimentacoes.csv'), index=False, encoding='utf-8')
    print("✅ movimentacoes.csv")
    
    # Estatísticas resumidas
    print(f"\n Estatísticas dos dados gerados:")
    print(f"    Funcionários: {len(df_funcionarios)}")
    print(f"    Departamentos: {len(df_departamentos)}")
    print(f"    Cargos: {len(df_cargos)}")
    print(f"    Avaliações: {len(df_avaliacoes)}")
    print(f"    Movimentações: {len(df_movimentacoes)}")
    print(f"    Funcionários ativos: {len(df_funcionarios[df_funcionarios['status'] == 'Ativo'])}")
    print(f"    Ex-funcionários: {len(df_funcionarios[df_funcionarios['status'] == 'Inativo'])}")
    
    print(f"\n Dados gerados com sucesso na pasta '{dados_dir}'!")
    
if __name__ == "__main__":
    main()