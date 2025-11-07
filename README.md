# 👋 App Demonstração - Streamlit

Uma aplicação web simples construída com Streamlit para demonstrar as funcionalidades básicas da biblioteca.

## 🚀 Funcionalidades

A aplicação demonstra os seguintes componentes do Streamlit:

- **Título e Texto**: Uso de `st.title()` e `st.write()` para cabeçalhos e textos
- **Input de Texto**: Campo para digitar nome usando `st.text_input()`
- **Slider**: Seletor de idade com `st.slider()` (range de 0-120 anos)
- **Botão**: Botão de ação usando `st.button()`
- **Mensagem de Sucesso**: Feedback visual com `st.success()`

## 📸 Preview da Aplicação

Quando você executa a aplicação, você pode:
1. Digitar seu nome
2. Selecionar sua idade usando o slider
3. Clicar no botão "Saudar" para ver uma mensagem personalizada

## 🔧 Instalação

1. Clone o repositório:
```bash
git clone https://github.com/Jeffersondnasc/Python---streamlit.git
cd Python---streamlit
```

2. Crie e ative um ambiente virtual (recomendado):
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

3. Instale as dependências:
```powershell
pip install -r requirements.txt
```

## 🎯 Como Executar

No diretório do projeto, execute:

```powershell
python -m streamlit run app.py
```

O Streamlit abrirá automaticamente seu navegador padrão com a aplicação rodando.

## 🛠️ Tecnologias Utilizadas

- [Python](https://www.python.org/) - Linguagem de programação
- [Streamlit](https://streamlit.io/) - Framework para criar aplicações web

## 📝 Estrutura do Projeto

```
streamlit-demo/
├── app.py            # Aplicação principal
├── requirements.txt  # Dependências do projeto
└── README.md        # Este arquivo
```

## ✨ Por que Streamlit?

Streamlit é uma excelente escolha para:
- Criar dashboards interativos rapidamente
- Prototipar aplicações de dados
- Visualizar dados e análises
- Criar interfaces web sem conhecimento de front-end

## 👤 Autor

- Jefferson Nascimento

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.
