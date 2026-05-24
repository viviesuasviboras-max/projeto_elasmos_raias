
import streamlit as st

# configuração da página
st.set_page_config(
    page_title="Conservação de Elasmobrânquios",
    page_icon="🦈",
    layout="wide"
)

# título principal
st.title("🦈 Sistema de Educação Ambiental sobre Elasmobrânquios")

# descrição
st.markdown("""
### Plataforma tecnológica aplicada à conservação marinha

Este sistema foi desenvolvido para auxiliar na:

- identificação de espécies de tubarões e raias
- educação ambiental marinha
- conscientização ecológica
- avaliação do aprendizado
- geração de estatísticas ambientais
""")

st.divider()

# menu lateral
st.sidebar.title("Menu do sistema")

opcao = st.sidebar.radio(
    "Escolha um módulo:",
    [
        "Início",
        "Identificação de espécies",
        "Educação ambiental",
        "Quiz",
        "Estatísticas"
    ]
)

# tela inicial
if opcao == "Início":

    st.subheader("Bem-vindo ao sistema")

    st.write("""
    Este projeto busca promover a educação ambiental
    voltada à conservação de tubarões e raias
    (elasmobrânquios), utilizando tecnologia
    como ferramenta de ensino.
    """)

    st.success("Sistema iniciado com sucesso!")


elif opcao == "Identificação de espécies":
    st.header("🔎 Identificação de espécies")
    st.write("Módulo em desenvolvimento.")

elif opcao == "Educação ambiental":
    st.header("🌍 Educação ambiental")

    st.markdown("""
## Conservação de elasmobrânquios

Elasmobrânquios são peixes cartilaginosos que incluem tubarões e raias.

Esses organismos possuem grande importância ecológica por participarem do equilíbrio das cadeias alimentares.

---

## Principais ameaças

- pesca excessiva
- captura incidental
- degradação de habitats
- poluição marinha
- comércio de "cação"

---

## O problema do termo "cação"

No Brasil, o termo "cação" é utilizado comercialmente para diferentes espécies de tubarões e raias.

Isso pode dificultar o reconhecimento das espécies e reduzir a percepção pública sobre conservação.

---

## Importância da educação ambiental

A educação ambiental contribui para:

- reconhecimento das espécies
- conscientização ambiental
- aproximação entre ciência e comunidades
- conservação marinha
""")

    st.info("Baseado em materiais técnicos sobre conservação de elasmobrânquios.")

    st.divider()

    st.subheader("📚 Fontes utilizadas")

    st.markdown("""
- ICMBio — PAN Tubarões
- IUCN
- Literatura científica sobre conservação marinha
- Estudos sobre comercialização de 'cação'
""")

    st.success("Conteúdo em atualização contínua.")

# elif opcao == "Quiz":
#     st.header("📝 Quiz de aprendizagem")
#     st.write("Módulo em desenvolvimento.")
elif opcao == "Quiz":
    st.header("📝 Quiz de aprendizagem")

    st.write("Responda às perguntas abaixo:")

    pergunta1 = st.radio(
        "1. Tubarões e raias pertencem ao grupo dos:",
        [
            "Mamíferos marinhos",
            "Peixes cartilaginosos",
            "Crustáceos",
            "Moluscos"
        ]
    )

    pergunta2 = st.radio(
        "2. O termo 'cação' pode se referir comercialmente a:",
        [
            "Apenas uma espécie de peixe",
            "Carne de tubarões e raias",
            "Somente peixes de água doce",
            "Aves marinhas"
        ]
    )

    pergunta3 = st.radio(
        "3. Uma das principais ameaças aos elasmobrânquios é:",
        [
            "Pesca excessiva",
            "Excesso de alimento",
            "Baixa salinidade natural",
            "Ausência de predadores"
        ]
    )

    if st.button("Ver resultado"):
        pontos = 0

        if pergunta1 == "Peixes cartilaginosos":
            pontos += 1

        if pergunta2 == "Carne de tubarões e raias":
            pontos += 1

        if pergunta3 == "Pesca excessiva":
            pontos += 1

        st.subheader("Resultado")

        st.write(f"Você acertou {pontos} de 3 perguntas.")
        st.session_state["ultimo_resultado"] = pontos

        if pontos == 3:
            st.success("Excelente! Você compreendeu bem o conteúdo.")
        elif pontos == 2:
            st.info("Bom resultado! Revise alguns pontos.")
        else:
            st.warning("Recomenda-se revisar o conteúdo de educação ambiental.")

# elif opcao == "Estatísticas":
#     st.header("📊 Estatísticas e gráficos")
#     st.write("Módulo em desenvolvimento.")
elif opcao == "Estatísticas":
    st.header("📊 Estatísticas e gráficos")

    st.write("Este módulo apresenta o desempenho do usuário no quiz.")

    if "ultimo_resultado" in st.session_state:
        pontos = st.session_state["ultimo_resultado"]

        st.metric(
            label="Última pontuação no quiz",
            value=f"{pontos}/3"
        )

        porcentagem = (pontos / 3) * 100

        st.progress(porcentagem / 100)

        st.write(f"Aproveitamento: {porcentagem:.1f}%")

        if pontos == 3:
            st.success("Desempenho excelente.")
        elif pontos == 2:
            st.info("Bom desempenho.")
        else:
            st.warning("É recomendado revisar o conteúdo educativo.")
    else:
        st.warning("Nenhum resultado disponível. Faça o quiz primeiro.")