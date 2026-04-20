# 🧮 SVP EDU — Calculadora de Equações do 1º e 2º Grau

> Uma calculadora educacional desenvolvida em Python com CustomTkinter que resolve equações de 1º e 2º grau com apresentação de passo-a-passo, explicações teóricas integradas e exportação de resultados em TXT. Perfeita para estudantes, professores e aulas de matemática.

[![Python](https://img.shields.io/badge/python-3.7+-3776ab.svg?style=flat&logo=python&logoColor=white)](https://www.python.org/)
[![CustomTkinter](https://img.shields.io/badge/CustomTkinter-Latest-blue.svg)](https://github.com/TomSchimansky/CustomTkinter)
[![Math](https://img.shields.io/badge/Math-Native-green.svg)](https://docs.python.org/3/library/math.html)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Status](https://img.shields.io/badge/status-Educational-brightgreen.svg)]()
[![Students](https://img.shields.io/badge/Students-Welcome-success.svg)]()

<div align="center">

**[🚀 Instalação](#-instalação-e-execução) • [📖 Documentação](#-arquitetura-e-estrutura) • [🧮 1º Grau](#-equações-de-1º-grau) • [📐 2º Grau](#-equações-de-2º-grau) • [📚 Teoria](#-conceitos-matemáticos)**

</div>

---

## 🌟 Visão Geral

**SVP EDU** é uma calculadora matemática focada em **educação** que resolve equações polinomiais de forma didática. Além de calcular as raízes, mostra o **passo a passo** da resolução, oferece **explicações teóricas** e permite **exportar resultados** para estudar depois.

### ✨ Destaques Principais

- 📝 **Duas Abas**: 1º Grau e 2º Grau em interfaces separadas
- 📐 **Resolução Detalhada**: Mostra cada passo do cálculo
- 📚 **Teoria Integrada**: Janela com conceitos matemáticos
- 💾 **Exportação**: Salve resultados em TXT para revisão
- 🎯 **Interface Didática**: Design pensado para alunos
- ✅ **Validação Completa**: Verifica valores inválidos
- 📊 **Suporte a Bhaskara**: Fórmula completa para 2º grau
- 🎨 **Dark Mode**: Design moderno e agradável aos olhos
- ♻️ **Limpeza Fácil**: Limpe tudo com um botão
- 📱 **Responsiva**: Funciona em diferentes resoluções

---

## 🧮 Equações de 1º Grau

### 📝 Forma Geral

```
ax + b = 0

Onde:
a = coeficiente angular (diferente de 0)
b = termo independente
x = incógnita
```

### 📐 Resolução Passo a Passo

```
1. Equação: ax + b = 0
2. Isolar x: ax = -b
3. Dividir por a: x = -b/a
4. Resultado: x = valor calculado
```

### 🔢 Exemplos

#### Exemplo 1: Simples

```
Equação: 2x + 4 = 0

Solução:
1. 2x = -4
2. x = -4/2
3. x = -2

Interface:
Valor de a: 2
Valor de b: 4
Clique: [CALCULAR]
Resultado: x = -2.00
```

---

#### Exemplo 2: Decimal

```
Equação: 3x - 7.5 = 0

Solução:
1. 3x = 7.5
2. x = 7.5/3
3. x = 2.5

Interface:
Valor de a: 3
Valor de b: -7.5 (ou -7,5)
Clique: [CALCULAR]
Resultado: x = 2.50
```

---

#### Exemplo 3: Negativo

```
Equação: -2x + 8 = 0

Solução:
1. -2x = -8
2. x = -8/-2
3. x = 4

Interface:
Valor de a: -2
Valor de b: 8
Clique: [CALCULAR]
Resultado: x = 4.00
```

---

### ⚠️ Casos Especiais

#### ❌ Quando a = 0

```
Equação: 0x + 5 = 0

ERRO! 'a' não pode ser 0
└─ Não é equação do 1º grau
└─ Sistema não permite divisão por zero

Interface mostra: "Erro: 'a' não pode ser 0"
```

---

## 📐 Equações de 2º Grau

### 📝 Forma Geral

```
ax² + bx + c = 0

Onde:
a = coeficiente de x² (diferente de 0)
b = coeficiente de x
c = termo independente
x = incógnita
```

### 📐 Fórmula de Bhaskara

```
      -b ± √Δ
x = ─────────
        2a

Onde Δ (Delta/Discriminante) = b² - 4ac
```

---

### 🔢 Exemplos

#### Exemplo 1: Duas Raízes Reais (Δ > 0)

```
Equação: x² - 5x + 6 = 0

Identificar coeficientes:
a = 1, b = -5, c = 6

Calcular Delta:
Δ = b² - 4ac
Δ = (-5)² - 4(1)(6)
Δ = 25 - 24
Δ = 1

Calcular raízes:
x' = (-b + √Δ) / 2a = (5 + 1) / 2 = 3
x'' = (-b - √Δ) / 2a = (5 - 1) / 2 = 2

Interface:
Valor de a: 1
Valor de b: -5
Valor de c: 6
Clique: [CALCULAR RAÍZES]
Resultado:
Δ = 1.00
x' = 3.00
x'' = 2.00
```

---

#### Exemplo 2: Uma Raiz Real (Δ = 0)

```
Equação: x² - 4x + 4 = 0

Identificar:
a = 1, b = -4, c = 4

Delta:
Δ = (-4)² - 4(1)(4)
Δ = 16 - 16
Δ = 0 (raiz dupla)

Raízes:
x' = (4 + 0) / 2 = 2
x'' = (4 - 0) / 2 = 2

Interface:
Resultado:
Δ = 0.00
x' = 2.00
x'' = 2.00
```

---

#### Exemplo 3: Sem Raízes Reais (Δ < 0)

```
Equação: x² + 4 = 0

Identificar:
a = 1, b = 0, c = 4

Delta:
Δ = 0² - 4(1)(4)
Δ = -16 (negativo!)

Interpretação:
Δ < 0 → Sem raízes reais
(Raízes são números complexos)

Interface:
Resultado:
Δ = -16.00
Sem raízes reais!
(texto em vermelho)
```

---

### ⚠️ Casos Especiais

#### ❌ Quando a = 0

```
Equação: 0x² + 2x + 1 = 0

ERRO! 'a' não pode ser 0
└─ Não é equação do 2º grau
└─ Sistema não permite

Interface mostra: "Erro: 'a' não pode ser 0"
```

---

## 🛠️ Tecnologias Utilizadas

| Componente | Tecnologia | Versão | Propósito |
|-----------|-----------|--------|----------|
| **Linguagem** | Python | 3.7+ | Lógica e estrutura |
| **GUI** | CustomTkinter | Latest | Interface Dark Mode |
| **Math** | math (nativo) | Nativo | Raiz quadrada |
| **IO** | filedialog | Nativo | Salvar arquivos |

---

## 🏗️ Arquitetura e Estrutura

### 📊 Fluxo de Dados

```
┌──────────────────┐
│   Usuário        │
│   (Input)        │
└────────┬─────────┘
         │
┌────────▼──────────────┐
│  CalculadoraEdu       │
│  (Interface/View)     │
└────────┬──────────────┘
         │
    ┌────┴────────────────┐
    │                     │
┌───▼──────┐      ┌──────▼────┐
│ 1º Grau  │      │ 2º Grau   │
│ calc()   │      │ calc()    │
└───┬──────┘      └──────┬────┘
    │                    │
    └────────┬───────────┘
             │
    ┌────────▼──────────────┐
    │ Validar + Calcular   │
    │ math.sqrt()          │
    └────────┬──────────────┘
             │
    ┌────────▼──────────────┐
    │ Exibir Resultado     │
    │ Armazenar (export)   │
    └──────────────────────┘
```

### 🧩 Componentes Principais

```
estudo.py
│
└── 📦 CLASSE: CalculadoraEdu (CustomTkinter)
    │
    ├── INICIALIZAÇÃO
    │   ├── __init__()
    │   ├── setup_sidebar()
    │   ├── setup_primeiro_grau()
    │   └── setup_segundo_grau()
    │
    ├── SIDEBAR
    │   ├── Título "SVP EDU"
    │   ├── Botão "Ver Teoria"
    │   ├── Botão "Guardar Estudo"
    │   └── Botão "Limpar Tudo"
    │
    ├── TAB 1: 1º GRAU
    │   ├── Entry: a
    │   ├── Entry: b
    │   ├── Button: CALCULAR
    │   └── Label: Resultado
    │
    ├── TAB 2: 2º GRAU
    │   ├── Entry: a
    │   ├── Entry: b
    │   ├── Entry: c
    │   ├── Button: CALCULAR RAÍZES
    │   └── Label: Resultado
    │
    ├── CÁLCULOS
    │   ├── calc_primeiro_grau()
    │   │   └── x = -b/a
    │   │
    │   └── calc_segundo_grau()
    │       ├── Δ = b² - 4ac
    │       └── Se Δ ≥ 0: x = (-b ± √Δ) / 2a
    │
    ├── EXPORTAÇÃO
    │   ├── exportar_resultado()
    │   └── Salva em .txt
    │
    ├── UTILITÁRIOS
    │   ├── limpar_campos()
    │   └── mostrar_teoria()
    │
    └── EVENTOS
        ├── Button clicks
        ├── File dialogs
        └── Message boxes
```

---

## 📚 Documentação das Classes

### 1️⃣ `CalculadoraEdu` — Interface Principal

**Responsabilidade**: Gerenciar UI e coordenar cálculos

```python
class CalculadoraEdu(ctk.CTk):
    def __init__(self):
        # Inicializa interface com 2 abas
        # Cria sidebar com botões
        # Armazena último resultado para export
```

---

#### **Método: `calc_primeiro_grau()`**

```python
def calc_primeiro_grau(self):
    """Resolve ax + b = 0"""
    try:
        # 1. OBTER VALORES
        a = float(self.entry_a1.get().replace(",", "."))
        b = float(self.entry_b1.get().replace(",", "."))
        
        # 2. VALIDAR
        if a == 0:
            self.res_1.configure(
                text="Erro: 'a' não pode ser 0",
                text_color="#e74c3c"
            )
            return
        
        # 3. CALCULAR
        x = -b / a
        
        # 4. FORMATAR RESULTADO
        resultado = f"""EQUAÇÃO DO 1º GRAU
Entradas: a={a}, b={b}
Passo: x = -({b}) / {a}
Resultado: x = {x:.2f}"""
        
        # 5. ARMAZENAR (para export)
        self.ultimo_resultado = resultado
        
        # 6. EXIBIR
        self.res_1.configure(
            text=f"x = {x:.2f}",
            text_color="#2ecc71"
        )
    
    except:
        messagebox.showerror(
            "Erro",
            "Formato numérico inválido."
        )
```

**Fórmula**:
```
ax + b = 0
ax = -b
x = -b/a
```

---

#### **Método: `calc_segundo_grau()`**

```python
def calc_segundo_grau(self):
    """Resolve ax² + bx + c = 0 usando Bhaskara"""
    try:
        # 1. OBTER VALORES
        a = float(self.entry_a2.get().replace(",", "."))
        b = float(self.entry_b2.get().replace(",", "."))
        c = float(self.entry_c2.get().replace(",", "."))
        
        # 2. VALIDAR
        if a == 0:
            self.res_2.configure(
                text="Erro: 'a' não pode ser 0",
                text_color="#e74c3c"
            )
            return
        
        # 3. CALCULAR DELTA
        delta = (b**2) - (4 * a * c)
        
        # 4. FORMAR RESULTADO
        res_txt = f"""EQUAÇÃO DO 2º GRAU
Entradas: a={a}, b={b}, c={c}
Delta (Δ): {delta:.2f}
"""
        
        # 5. VERIFICAR DISCRIMINANTE
        if delta < 0:
            # Sem raízes reais
            res_txt += "Raízes: Não existem raízes reais para Δ negativo."
            self.res_2.configure(
                text=f"Δ = {delta:.2f}\nSem raízes reais.",
                text_color="#e74c3c"
            )
        else:
            # Calcular raízes
            x1 = (-b + math.sqrt(delta)) / (2 * a)
            x2 = (-b - math.sqrt(delta)) / (2 * a)
            
            res_txt += f"x' = {x1:.2f}\nx'' = {x2:.2f}"
            self.res_2.configure(
                text=f"Δ = {delta:.2f}\nx' = {x1:.2f}\nx'' = {x2:.2f}",
                text_color="#2ecc71"
            )
        
        # 6. ARMAZENAR (para export)
        self.ultimo_resultado = res_txt
    
    except:
        messagebox.showerror(
            "Erro",
            "Formato numérico inválido."
        )
```

**Fórmulas**:
```
Δ = b² - 4ac

Se Δ ≥ 0:
x' = (-b + √Δ) / 2a
x'' = (-b - √Δ) / 2a

Se Δ < 0:
Sem raízes reais
```

---

#### **Método: `exportar_resultado()`**

```python
def exportar_resultado(self):
    """Salva último resultado em arquivo TXT"""
    # 1. VERIFICAR SE HÁ RESULTADO
    if not self.ultimo_resultado:
        messagebox.showwarning(
            "Aviso",
            "Faça um cálculo primeiro antes de guardar!"
        )
        return
    
    # 2. ABRIR DIALOG DE SAVE
    caminho = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Arquivo de Texto", "*.txt")],
        title="Guardar Estudo"
    )
    
    # 3. ESCREVER ARQUIVO
    if caminho:
        try:
            with open(caminho, "w", encoding="utf-8") as f:
                f.write("SVP EDU - RELATÓRIO DE ESTUDO\n")
                f.write("-" * 30 + "\n")
                f.write(self.ultimo_resultado)
            
            messagebox.showinfo(
                "Sucesso",
                "Cálculo guardado com sucesso!"
            )
        
        except Exception as e:
            messagebox.showerror(
                "Erro",
                f"Falha ao guardar arquivo: {e}"
            )
```

**Arquivo Gerado**:
```
SVP EDU - RELATÓRIO DE ESTUDO
------------------------------
EQUAÇÃO DO 1º GRAU
Entradas: a=2, b=4
Passo: x = -(4) / 2
Resultado: x = -2.00
```

---

#### **Método: `mostrar_teoria()`**

```python
def mostrar_teoria(self):
    """Abre janela com explicações teóricas"""
    # 1. CRIAR JANELA
    teoria_win = ctk.CTkToplevel(self)
    teoria_win.title("Conceitos Matemáticos")
    teoria_win.geometry("450x350")
    teoria_win.attributes("-topmost", True)  # Fica acima
    
    # 2. ADICIONAR TEXTO
    texto = (
        "1º Grau (ax + b = 0):\n"
        "O objetivo é isolar o X. O termo 'b' muda de lado\n"
        "com o sinal oposto e o 'a' divide o resultado.\n\n"
        "2º Grau (ax² + bx + c = 0):\n"
        "Usamos Bhaskara. O determinante (Δ) decide se há\n"
        "soluções: se Δ < 0, a parábola não toca o eixo X."
    )
    
    ctk.CTkLabel(
        teoria_win,
        text=texto,
        font=("Roboto", 13),
        justify="left",
        padx=20,
        pady=20
    ).pack()
```

---

## 📊 Exemplos Práticos

### Cenário 1: 1º Grau Básico

```
ENTRADA:
a = 5
b = -15

PROCESSAMENTO:
1. Validar: a ≠ 0 ✓
2. Calcular: x = -(-15) / 5
3. Simplificar: x = 15 / 5
4. Resultado: x = 3

RESULTADO:
x = 3.00

ARQUIVO EXPORTADO:
SVP EDU - RELATÓRIO DE ESTUDO
------------------------------
EQUAÇÃO DO 1º GRAU
Entradas: a=5, b=-15
Passo: x = -(-15) / 5
Resultado: x = 3.00
```

---

### Cenário 2: 2º Grau com Duas Raízes

```
ENTRADA:
a = 1
b = -3
c = 2

PROCESSAMENTO:
1. Validar: a ≠ 0 ✓
2. Delta: Δ = (-3)² - 4(1)(2)
3. Cálculo: Δ = 9 - 8 = 1
4. Raízes:
   x' = (3 + 1) / 2 = 2
   x'' = (3 - 1) / 2 = 1

RESULTADO:
Δ = 1.00
x' = 2.00
x'' = 1.00 (verde)
```

---

### Cenário 3: 2º Grau sem Raízes

```
ENTRADA:
a = 1
b = 0
c = 5

PROCESSAMENTO:
1. Validar: a ≠ 0 ✓
2. Delta: Δ = 0² - 4(1)(5)
3. Cálculo: Δ = -20
4. Análise: Δ < 0 → Sem raízes reais

RESULTADO:
Δ = -20.00
Sem raízes reais! (vermelho)
```

---

## 📋 Instalação e Execução

### ✅ Pré-requisitos

- Python 3.7+
- pip

### 🔧 Passos

1. **Clone o repositório**:
```bash
git clone https://github.com/luisguigui/calculadora-de-equa-do-2-grau-e-1-grau.git
cd calculadora-de-equa-do-2-grau-e-1-grau
```

2. **Crie ambiente virtual**:
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate
```

3. **Instale dependências**:
```bash
pip install customtkinter
```

4. **Execute**:
```bash
python estudo.py
```

5. **Interface deve aparecer**:
   - Sidebar esquerda com botões
   - 2 abas (1º Grau e 2º Grau)
   - Comece resolvendo equações!

---

## 📄 requirements.txt

```
customtkinter>=5.0.0
```

---

## 🐛 Troubleshooting

### ❌ Problema: "ModuleNotFoundError: customtkinter"
**Solução**: `pip install customtkinter`

### ❌ Problema: "Erro: 'a' não pode ser 0"
**Causa**: Tentou usar a = 0  
**Solução**: Use um valor diferente de zero para 'a'

### ❌ Problema: "Formato numérico inválido"
**Causa**: Digitou letra ou caractere inválido  
**Solução**: Use apenas números, ponto (.) ou vírgula (,)

### ❌ Problema: Não consegue exportar
**Causa**: Não fez cálculo antes  
**Solução**: Faça um cálculo primeiro, depois exporte

### ❌ Problema: Vírgula não funciona
**Verificação**: Código converte "," para "." automaticamente  
**Se não funcionar**: Use ponto (.) ao invés de vírgula

---

## ⚙️ Configuração Avançada

### Modificar Cores

```python
# Verde (sucesso):
text_color="#2ecc71"  → "#00ff00" (seu verde)

# Vermelho (erro):
text_color="#e74c3c"  → "#ff0000" (seu vermelho)
```

### Modificar Tamanho da Janela

```python
self.geometry("850x550")  # Mude para seus valores
```

### Adicionar Mais Teoria

```python
texto = (
    "1º Grau (ax + b = 0):\n"
    "...\n\n"
    "2º Grau (ax² + bx + c = 0):\n"
    "...\n\n"
    "Suas novas informações aqui"
)
```

### Modificar Precisão Decimal

```python
# Padrão: 2 casas
f"x = {x:.2f}"

# Mudar para 4 casas:
f"x = {x:.4f}"

# Mudar para 0 casas (inteiro):
f"x = {x:.0f}"
```

---

## 📚 Conceitos Matemáticos

### Equação do 1º Grau

```
Definição: Polinômio de grau 1
Forma: ax + b = 0 (a ≠ 0)
Raízes: Uma única raiz real
Gráfico: Linha reta
```

### Equação do 2º Grau

```
Definição: Polinômio de grau 2
Forma: ax² + bx + c = 0 (a ≠ 0)
Raízes: Podem ser 0, 1 ou 2 raízes reais
Gráfico: Parábola
Discriminante: Δ = b² - 4ac
```

### Delta (Discriminante)

```
Δ > 0: Duas raízes reais distintas
Δ = 0: Uma raiz real (dupla)
Δ < 0: Sem raízes reais (complexas)
```

---

## 💡 Dicas de Uso

1. **Use ponto ou vírgula**: Sistema converte automaticamente
2. **Verifique 'a'**: Nunca pode ser zero
3. **Exporte sempre**: Guarde seus cálculos
4. **Ver teoria**: Clique em "Ver Teoria" quando tiver dúvida
5. **Limpar**: Use "Limpar Tudo" para novo exercício

---

## ✒️ Autor

**Luis Guilherme G.B.**

- 🐙 GitHub: [@luisguigui](https://github.com/luisguigui)
- 💼 Portfólio: Desenvolvedor Python Full-Stack
- 📧 Contato: Abra uma issue no repositório

---

## 📄 Licença

Este projeto está sob a licença **MIT**. Use livremente para fins educacionais!

---

## 🌟 Se gostou, considere dar uma ⭐!

```
   🧮 MATEMÁTICA FICA FÁCIL

   SVP EDU: Seu companheiro
   nos estudos de equações

   ⭐ Estudantes do Brasil! ⭐
```

---

**Última atualização**: 2026-04-20  
**Versão**: 1.0 — Educational Edition  
**Status**: ✅ Production Ready  
**Foco**: Educação, Clareza, Simplicidade
