# 🔐 Password Generator

Aplicação desktop desenvolvida em Python para geração de senhas seguras e personalizáveis, com interface gráfica moderna e intuitiva.

O projeto permite configurar o comprimento e os tipos de caracteres utilizados na geração, avaliar a força das senhas e manter um histórico durante a sessão.

## ✨ Funcionalidades

- **Geração de senhas:** criação de senhas utilizando aleatoriedade criptograficamente segura.
- **Comprimento personalizável:** configuração entre 8 e 64 caracteres.
- **Categorias de caracteres:** escolha entre letras maiúsculas, minúsculas, números e símbolos.
- **Indicador de força:** avaliação baseada no comprimento, diversidade de caracteres e identificação de sequências previsíveis.
- **Cópia rápida:** permite copiar a senha para a área de transferência.
- **Histórico:** armazenamento das últimas 10 senhas geradas durante a sessão.
- **Interface gráfica:** tema escuro com detalhes em roxo e navegação intuitiva.

## 🛠️ Tecnologias utilizadas

- Python 3
- Tkinter: desenvolvimento da interface gráfica.
- ttk: componentes gráficos adicionais.
- secrets: geração de números e caracteres aleatórios com segurança criptográfica.
- string: conjuntos de caracteres utilizados na geração e avaliação das senhas.

Todas as tecnologias utilizadas pertencem à biblioteca padrão do Python. Não são necessárias dependências externas.

## 📁 Estrutura do projeto

```text
PasswordGenerator/
│
├── main.py
├── generator.py
├── interface.py
├── README.md
└── requirements.txt
```

### Responsabilidade dos arquivos

| Arquivo | Responsabilidade |
|---|---|
| `main.py` | Inicialização da aplicação. |
| `generator.py` | Geração de senhas e avaliação de força. |
| `interface.py` | Interface gráfica e interação com o usuário. |
| `README.md` | Documentação do projeto. |
| `requirements.txt` | Registro de dependências externas. |

## 🚀 Como executar

### 1. Pré-requisitos

- Python 3 instalado.
- Tkinter disponível na instalação do Python.

### 2. Clonar o repositório

```bash
git clone https://github.com/ArthurCoode/PasswordGenerator.git
```

### 3. Acessar a pasta

```bash
cd PasswordGenerator
```

### 4. Executar a aplicação

```bash
python main.py
```

## 🔒 Segurança

A geração de senhas utiliza o módulo `secrets`, recomendado pelo Python para aplicações que exigem aleatoriedade criptograficamente segura.

A aplicação também garante pelo menos um caractere de cada categoria selecionada pelo usuário.

O indicador de força utiliza critérios heurísticos de comprimento, diversidade e padrões sequenciais. Portanto, sua classificação é uma estimativa didática, não uma garantia matemática de segurança.

O histórico permanece apenas na memória durante a execução da aplicação, sem armazenamento permanente.

## 🎨 Interface

A aplicação utiliza um tema escuro com detalhes em roxo, priorizando simplicidade, organização e facilidade de utilização.

## 📚 Objetivo acadêmico

Este projeto foi desenvolvido como atividade acadêmica com o objetivo de aplicar conceitos de programação em Python, funções, estruturas condicionais, validação de dados, tratamento de exceções, bibliotecas padrão e desenvolvimento de interfaces gráficas.

---

**Desenvolvido por Arthur Vilasboas Marques.**
