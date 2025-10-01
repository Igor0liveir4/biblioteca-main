import sqlite3
import streamlit as st

#Função para conectar no banco
def conectar_banco():
    return sqlite3.connect('biblioteca.db')

#Criando tabelas no banco de dados
def criar_tabela():
    conexao = conectar_banco()
    cursor = conexao.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS clientes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        titulo TEXT NOT NULL,
        autor TEXT NOT NULL,
        ano INTEGER,
        disponivel TEXT
    )               
    """)
    conexao.commit()
    conexao.close()

#Inserindo livro no banco de dados
def cadastrar_livro(titulo, autor, ano):
    conexao = conectar_banco()
    cursor = conexao.cursor()
    cursor.execute("""
    INSERT INTO clientes (titulo, autor, ano, disponivel)
    VALUES (?, ?, ?, ?)
    """, (titulo, autor, ano, "Sim"))
    conexao.commit()
    conexao.close()

#Listagem dos livros
def listar_livros():
    conexao =conectar_banco()
    cursor = conexao.cursor()
    cursor.execute("SELECT * FROM clientes")
    livros = cursor.fetchall()
    conexao.close()
    return livros
    
#Atualizar se estiver disponivel 
def atualizar_disponibilidade(id_livro, novo_status):
    conexao = conectar_banco()
    cursor = conexao.cursor()
    cursor.execute("""
    UPDATE clientes SET disponivel = ?
    WHERE id = ?
    """, (novo_status, id_livro))
    conexao.commit()
    conexao.close()

#Remover livro cadastrado
def remover_livro(id_livro):
    conexao = conectar_banco()
    cursor = conexao.cursor()
    cursor.execute('DELETE FROM clientes WHERE id = ?', (id_livro))
    conexao.commit()
    conexao.close()

#Interface com streamlit
st.set_page_config(page_title="Biblioteca", layout="centered")
st.title('📚 Sistema de Biblioteca')
criar_tabela()

#Menu Lateral
menu = st.sidebar.selectbox('Menu', ['Cadastrar Livro', 'Listar livros', 'Atualizar Disponibilidade', 'Remover Livro'])

#Cadastro
if menu == 'Cadastrar livro':
    st.subheader("📥 Cadastrar novo livro")
    with st.form("form_cadastro"):
        titulo = st.text_input('Título do livro')
        autor = st.text_input('Autor')
        ano = st.number_input('Ano de lançamento', min_value=0, step=1)
        submitted = st.form_submit_button('Cadastrar')
        if submitted:
            if titulo and autor:
                cadastrar_livro(titulo, autor, int(ano))
                st.success('✅ Livro cadastrado com sucesso!')
            else:
                st.warning('Preencha todos os campos.')

#Listagem dos livros
elif menu== 'Listar Livro':
    st.subheader('📖 Lista de livros cadastrados')
    livros = listar_livros()
    if livros:
        for livro in livros:
            st.write(f'**ID:** {livro[0]} | **Título:** {livro[1]} | **Autor:** {livro[2]} | **Ano:** {livro[3]} | **Disponível:** {livro[4]}')
        else:
            st.info('Nenhum livro cadastrado.')

#Atualizar a disponibilidade
elif menu == 'Atualiza Disponibilidade':
    st.subheader('🔄 Atualizar disponibilidade')
    livros = listar_livros()
    if livros:
        ids = [str(livro[0]) for livro in livros]
        id_escolhido = st.selectbox('Escolha o ID do livro', ids)
        novo_status = st.selectbox('Disponível?' ['Sim', 'Não'])
        if st.button('atualizar'):
            atualizar_disponibilidade(int(id_escolhido), novo_status)
            st.success('✅ Disponibilidade atualizada com sucesso!')
        else:
            st.info('Nenhum livro para atualizar.')

#Remoção de livros
elif menu == 'Remover Livro':
    st.subheader('🗑️ Remover livro')
    livros = listar_livros()
    if livros:
        ids = [str(livro[0]) for livro in livros]
        id_remover = st.selectbox('Escolha o ID do livro para remover', ids)
        if st.button('Remover'):
            remover_livro(int(id_remover))
            st.success('✅ Livro removido com sucesso!')
    else:
        st.info('Nenhum livro para remover.')