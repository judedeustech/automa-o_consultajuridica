# ⚖️ Consulta Jurídica Automatizada

Automação de consultas jurídicas em tribunais estaduais utilizando **Selenium** e **Python**. O sistema acessa um portal de pesquisa jurídica, preenche formulários automaticamente e verifica o status de processos a partir de uma planilha Excel.

---

## 📁 Estrutura do Projeto

```
├── ConsultaJuridica.py       # Consulta manual de um único processo
├── ConsultaJuridica2.py      # Consulta em lote via planilha Excel
├── index.html                # Portal de entrada com seleção de estado
├── pesquisa_estadual.html    # Formulário de pesquisa por estado
├── Processos.xlsx            # Planilha de entrada com os processos
└── Processos_Atualizado.xlsx # Planilha de saída após as consultas
```

---

## ⚙️ Funcionalidades

- Abre automaticamente o portal jurídico no navegador
- Seleciona o estado (DF, RJ ou SP) via menu dropdown
- Preenche os campos: **nome da parte**, **advogado** e **número do processo**
- Aguarda o resultado e interpreta o alerta de resposta
- **Modo em lote:** lê múltiplos processos de uma planilha e consulta um a um
- Gera uma planilha atualizada ao final das consultas

---

## 🗂️ Exemplo da Planilha de Entrada (`Processos.xlsx`)

| Nome   | Advogado      | Processo | Cidade          | Status |
|--------|---------------|----------|-----------------|--------|
| Lira   | Alon Lawyer   | PC6592   | Distrito Federal|        |
| João   | Lawyer Alon   | EB3792   | Rio de Janeiro  |        |
| Amanda | Amanda mesmo  | MM1043   | Rio de Janeiro  |        |
| Carol  | Amanda        | PC5197   | São Paulo       |        |

---

## 🛠️ Tecnologias utilizadas

| Tecnologia | Descrição |
|---|---|
| **Python 3** | Linguagem principal |
| **Selenium** | Automação do navegador |
| **WebDriver Manager** | Gerencia o ChromeDriver automaticamente |
| **Pandas** | Leitura e escrita da planilha de processos |
| **HTML + CSS + JS** | Portal de pesquisa jurídica local |
| **Google Chrome** | Navegador utilizado na automação |

---

## 📦 Instalação

1. Clone o repositório:
```bash
git clone https://github.com/seu-usuario/seu-repositorio.git
cd seu-repositorio
```

2. Instale as dependências:
```bash
pip install selenium webdriver-manager pandas openpyxl
```

3. Execute a consulta manual (um processo):
```bash
python ConsultaJuridica.py
```

4. Execute a consulta em lote (via planilha):
```bash
python ConsultaJuridica2.py
```

> **Requisito:** Google Chrome instalado na máquina. O arquivo `Processos.xlsx` deve estar na mesma pasta do script.

---

## 📋 Fluxo de execução

```
Abre index.html → Seleciona estado → Preenche formulário → Pesquisa → Lê alerta → Próximo processo
```

Ao final, os resultados são salvos em `Processos_Atualizado.xlsx`.
