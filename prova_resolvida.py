# conda activate /home/ponche/projects/provasMilitar/.conda
from fpdf import FPDF

class GabaritoCompleto(FPDF):
    def header(self):
        self.set_font('Helvetica', 'B', 14)
        self.cell(0, 10, 'GABARITO DETALHADO - PROVA DE INGRESSO 6º ANO', 0, 1, 'C')
        self.set_font('Helvetica', '', 10)
        self.cell(0, 6, 'Todos os passos para resolver cada questão', 0, 1, 'C')
        self.line(10, 22, 200, 22)
        self.ln(8)

    def passo(self, numero, texto):
        self.set_font('Helvetica', 'B', 10)
        self.set_text_color(0, 0, 128)  # Azul escuro
        self.cell(0, 6, f'Passo {numero}:', 0, 1)
        self.set_text_color(0, 0, 0)  # Preto
        self.set_font('Helvetica', '', 10)
        self.multi_cell(0, 5, texto)
        self.ln(2)

    def resposta_final(self, texto):
        self.set_fill_color(200, 255, 200)  # Verde claro
        self.set_font('Helvetica', 'B', 11)
        self.cell(0, 8, f'RESPOSTA FINAL: {texto}', 0, 1, 'C', fill=True)
        self.ln(10)

    def questao_completa(self, num, enunciado, passos_lista, resposta):
        # Enunciado
        self.set_font('Helvetica', 'B', 11)
        self.cell(0, 6, f'QUESTÃO {num}', 0, 1)
        self.set_font('Helvetica', '', 10)
        self.multi_cell(0, 5, f'Enunciado: {enunciado}')
        self.ln(3)
        
        # Linha separadora sutil
        self.set_draw_color(180, 180, 180)
        self.line(10, self.get_y(), 200, self.get_y())
        self.ln(3)
        
        # Passos
        for i, passo_texto in enumerate(passos_lista, 1):
            self.passo(i, passo_texto)
        
        # Resposta
        self.resposta_final(resposta)

# Criar PDF
pdf = GabaritoCompleto()
pdf.set_auto_page_break(auto=True, margin=20)
pdf.add_page()

# QUESTÃO 1
pdf.questao_completa(
    "1",
    "Uma caixa contém 144 bombons. Se dividirmos igualmente entre 12 crianças, quantos bombons cada criança receberá?",
    [
        "Identificar a operação necessária: Trata-se de uma divisão, pois precisamos distribuir igualmente uma quantidade total.",
        "Separar os dados: Total de bombons = 144; Número de crianças = 12.",
        "Realizar a divisão: 144 ÷ 12. Podemos fazer assim: 12 × 10 = 120; 144 - 120 = 24; 24 ÷ 12 = 2; Logo, 10 + 2 = 12.",
        "Conferir: 12 bombons × 12 crianças = 144 bombons. Conta certa!"
    ],
    "Cada criança receberá 12 bombons."
)

# QUESTÃO 2
pdf.questao_completa(
    "2",
    "Dois ônibus passam por um ponto: um a cada 15 minutos e outro a cada 20 minutos. Se ambos passaram juntos às 8h00, que horas voltarão a passar juntos?",
    [
        "Problema de MMC (Mínimo Múltiplo Comum): Precisamos encontrar quando coincidirão novamente.",
        "Decompor os números: 15 = 3 × 5; 20 = 2 × 2 × 5 = 2² × 5.",
        "Calcular o MMC: Pegamos todos os fatores primos com maior expoente. MMC = 2² × 3 × 5 = 4 × 3 × 5 = 60 minutos.",
        "Converter: 60 minutos = 1 hora. Somar ao horário inicial: 8h00 + 1h = 9h00."
    ],
    "9 horas (ou 9h00)."
)

# QUESTÃO 3
pdf.questao_completa(
    "3",
    "João comeu 2/5 de um bolo e Maria comeu 1/5 do mesmo bolo. Que fração do bolo foi consumida pelos dois juntos?",
    [
        "Identificar a operação: Adição de frações, pois queremos saber o total consumido.",
        "Verificar os denominadores: Ambas têm denominador 5 (frações homogêneas), então mantemos o denominador.",
        "Somar os numeradores: 2 + 1 = 3. O denominador continua 5.",
        "Verificar se dá para simplificar: 3/5 já está na forma mais simples."
    ],
    "3/5 (três quintos do bolo)."
)

# QUESTÃO 4
pdf.questao_completa(
    "4",
    "Um terreno retangular mede 25 metros de comprimento e 12 metros de largura. Qual é a área desse terreno?",
    [
        "Recordar a fórmula da área do retângulo: Área = comprimento × largura (A = c × l).",
        "Identificar os valores: Comprimento = 25 m; Largura = 12 m.",
        "Multiplicar: 25 × 12. Podemos fazer: 25 × 10 = 250; 25 × 2 = 50; 250 + 50 = 300.",
        "Colocar a unidade: Como multiplicamos metro × metro, o resultado é metro quadrado (m²)."
    ],
    "300 m² (trezentos metros quadrados)."
)

# QUESTÃO 5
pdf.questao_completa(
    "5",
    "Quantas semanas existem aproximadamente em 365 dias?",
    [
        "Informação importante: 1 semana tem 7 dias.",
        "Operação: Dividir 365 por 7 para saber quantas semanas cabem.",
        "Fazer a divisão: 365 ÷ 7. 7 × 50 = 350; 365 - 350 = 15; 15 ÷ 7 = 2 (sobra 1). Total: 52.",
        "Verificar o resto: 52 semanas × 7 dias = 364 dias. Sobra 1 dia."
    ],
    "52 semanas e 1 dia (ou aproximadamente 52 semanas)."
)

# QUESTÃO 6
pdf.questao_completa(
    "6",
    "Se 3 lápis custam R$ 12,00, quanto custarão 5 lápis?",
    [
        "Método: Regra de três simples (diretamente proporcional).",
        "Primeiro achar o valor unitário: R$ 12,00 ÷ 3 = R$ 4,00 cada lápis.",
        "Multiplicar pelo número desejado: R$ 4,00 × 5 = R$ 20,00.",
        "Conferência: Se 1 custa 4, então 5 custam 20. E 3 custam 12 (3×4=12). Correto!"
    ],
    "R$ 20,00 (vinte reais)."
)

# QUESTÃO 7
pdf.questao_completa(
    "7",
    "Em uma corrida, um atleta percorreu 2,5 km na primeira semana e 1,75 km na segunda semana. Quantos quilômetros ele percorreu no total?",
    [
        "Operação: Adição com números decimais (quinhentos e cinquenta + um mil setecentos e cinquenta mil).",
        "Alinhar as vírgulas: Escrevemos 2,5 como 2,50 para ter mesmo número de casas decimais.",
        "Somar: 2,50 + 1,75. Centésimos: 50 + 75 = 125 (escrevemos 25 e 'vai' 1). Décimos: 5 + 7 + 1 = 13 (escrevemos 3 e 'vai' 1). Unidades: 2 + 1 + 1 = 4.",
        "Resultado: 4,25 km."
    ],
    "4,25 km (quatro quilômetros e duzentos e cinquenta metros)."
)

# QUESTÃO 8
pdf.questao_completa(
    "8",
    "Temos 60 garrafas de suco de laranja e 48 de suco de uva. Queremos colocar em caixas iguais, com o maior número possível de garrafas em cada uma, sem misturar os sabores. Quantas garrafas caberão em cada caixa?",
    [
        "Problema de MDC (Máximo Divisor Comum): Maior número que divide 60 e 48.",
        "Achar divisores de 60: 1, 2, 3, 4, 5, 6, 10, 12, 15, 20, 30, 60.",
        "Achar divisores de 48: 1, 2, 3, 4, 6, 8, 12, 16, 24, 48.",
        "Identificar o maior comum: Comparando as listas, o maior número que aparece nas duas é o 12."
    ],
    "12 garrafas em cada caixa."
)

# QUESTÃO 9
pdf.questao_completa(
    "9",
    "Qual é o próximo número da sequência: 2, 6, 12, 20, 30, ___?",
    [
        "Analisar a diferença entre os números: 6-2=4; 12-6=6; 20-12=8; 30-20=10.",
        "Identificar o padrão: As diferenças aumentam de 2 em 2 (4, 6, 8, 10...).",
        "Próxima diferença: Depois de 10 vem 12.",
        "Calcular: 30 + 12 = 42."
    ],
    "42."
)

# QUESTÃO 10
pdf.questao_completa(
    "10",
    "Um campo de futebol mede 5.000 metros de comprimento. Isso equivale a quantos quilômetros?",
    [
        "Relação entre unidades: 1 quilômetro (km) = 1.000 metros (m).",
        "Para converter metros em km, dividimos por 1.000 (ou 'tiramos' três zeros).",
        "Cálculo: 5.000 ÷ 1.000 = 5.",
        "Observação: 5.000 m = 5 km."
    ],
    "5 km (cinco quilômetros)."
)

# QUESTÃO 11
pdf.questao_completa(
    "11",
    "Em uma turma de 40 alunos, 25% são meninas. Quantas meninas há na turma?",
    [
        "Interpretar porcentagem: 25% significa 25 por cento, ou 25/100, que simplificando dá 1/4 (um quarto).",
        "Calcular um quarto de 40: Basta dividir 40 por 4.",
        "Operação: 40 ÷ 4 = 10.",
        "Alternativa: 25% de 40 = 0,25 × 40 = 10."
    ],
    "10 meninas."
)

# QUESTÃO 12
pdf.questao_completa(
    "12",
    "Pedro tinha R$ 850,00. Comprou um videogame por R$ 599,00 e uma mochila por R$ 129,00. Quanto dinheiro sobrou?",
    [
        "Passo 1: Calcular o gasto total somando as duas compras. 599 + 129 = 728.",
        "Passo 2: Subtrair do dinheiro inicial. 850 - 728 = ?",
        "Passo 3: Fazer a subtração: 850 - 700 = 150; 150 - 28 = 122.",
        "Conferência: 728 + 122 = 850. Correto!"
    ],
    "R$ 122,00 (cento e vinte e dois reais)."
)

pdf.output('gabarito_completo_6ano.pdf')
print("✓ PDF 'gabarito_completo_6ano.pdf' criado com sucesso!")
print("Formato: Todas as questões com passo a passo detalhado e resposta final destacada.")
