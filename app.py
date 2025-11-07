import streamlit as st


def main():
    """App Streamlit mínimo para testar rapidamente."""
    st.title("App de Exemplo — Streamlit")
    st.write("Este é um app mínimo para testar o Streamlit no seu ambiente.")

    name = st.text_input("Seu nome", "")
    age = st.slider("Sua idade", 0, 120, 30)

    if st.button("Saudar"):
        st.success(f"Olá {name or 'usuário'}! Você tem {age} anos.")

    st.markdown("---")
    st.write("Para rodar esta aplicação localmente:")
    st.code("python -m streamlit run app.py")

#def calculate_average(numbers):
    # Start typing here and watch Copilot suggest the function body

if __name__ == "__main__":
    main()
