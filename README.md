🎓 SVP EDU - Calculadora Educacional com Exportação 
 
**SVP EDU** é uma ferramenta interativa de auxílio ao estudo de álgebra, desenvolvida em Python. Diferente de calculadoras comuns, esta aplicação foi desenhada para o ambiente educativo, permitindo não apenas resolver equações de 1º e 2º grau, mas também visualizar a teoria por trás dos cálculos e exportar os passos da resolução para arquivos de texto. 
 
--- 
 
## 🚀 Funcionalidades Principais 
 
- **Resolução de Equações do 1º Grau:** Calcula o valor de $x$ para equações do tipo $ax + b = 0$, detalhando a inversão de sinais e divisão. 
- **Resolução de Equações do 2º Grau:** Utiliza a fórmula de Bhaskara para encontrar o Discriminante ($\Delta$) e as raízes ($x'$ e $x''$), com tratamento para raízes inexistentes no conjunto dos Reais. 
- **Exportação de Relatórios (.txt):** Gera um arquivo de texto com o passo a passo do cálculo realizado, ideal para revisões ou entrega de trabalhos. 
- **Módulo Teórico Integrado:** Janela pop-up com conceitos matemáticos rápidos para consulta direta na interface. 
- **Interface Moderna (Dark Mode):** Construída com `CustomTkinter`, oferecendo uma experiência de usuário (UX) fluida e visualmente atraente. 
 
## 🛠️ Tecnologias Utilizadas 
 
- **Python 3.x** 
- **CustomTkinter:** UI moderna com widgets customizados. 
- **Math Module:** Operações de radiciação e precisão aritmética. 
- **Tkinter (messagebox/filedialog):** Gestão de diálogos do sistema operativo. 
 
## 🎮 Como Utilizar 
 
### Instalação 
Certifique-se de que possui o Python instalado e instale a biblioteca de interface: 
```bash 
pip install customtkinter 
 

Execução 

Basta rodar o script principal: 

Bash 

python svp_edu.py 
 

Guia de Uso 

Escolha o Grau: Selecione a aba correspondente à equação que deseja resolver. 

Introduza os Coeficientes: Digite os valores de $a$, $b$ (e $c$ se necessário). O sistema aceita vírgulas e pontos. 

Calcular: O resultado aparecerá instantaneamente com destaque visual. 

Guardar Estudo: Clique em "Guardar Estudo" para salvar um relatório .txt da resolução no seu computador. 

🗂️ Estrutura do Código 

class CalculadoraEdu: Classe mestre que gere o estado da aplicação e o layout em grid. 

setup_sidebar: Painel de navegação e utilitários (Exportar/Limpar/Teoria). 

tabview: Organização do conteúdo principal em abas independentes. 

exportar_resultado: Lógica de manipulação de ficheiros para persistência de dados. 

 

✒️ Autor 

Luis Guilherme G.B. 

 

Este projeto integra conhecimentos de Lógica de Programação, Matemática Básica e Interface Homem-Máquina (IHM). 
