# Sistema de Gestão da Merenda Escolar

## 🔐 Sistema de Login

O sistema agora possui autenticação com dois tipos de usuários:

### Credenciais de Acesso

#### 👩‍⚕️ **Nutricionista**
- **Email:** nutricionista@escola.com
- **Senha:** 12345678
- **Funcionalidades:**
  - Cadastrar escolas
  - Registrar quantidade de alunos
  - Calcular distribuição automática de alimentos
  - Visualizar distribuição por escola

#### 📦 **Estoquista**
- **Email:** estoquista@escola.com
- **Senha:** 12345678
- **Funcionalidades:**
  - Adicionar alimentos ao estoque
  - Remover alimentos do estoque
  - Visualizar quantidade atual de alimentos

---

## ✨ Funcionalidades por Perfil

### Nutricionista
1. **Cadastro de Escolas**
   - Nome da escola
   - Localização
   - Modalidade (Educação Infantil, Ensino Fundamental, EJA)
   - Quantidade de alunos

2. **Cálculo de Distribuição**
   - Calcula automaticamente a quantidade necessária:
     - Arroz: 2 kg por aluno
     - Feijão: 1 kg por aluno
     - Leite: 1 unidade por aluno

3. **Visualizar Distribuição**
   - Ver tabela com necessidade por escola
   - Total geral necessário
   - Comparação com estoque disponível

### Estoquista
1. **Adicionar Alimentos**
   - Selecionar produto (Arroz, Feijão ou Leite)
   - Informar quantidade
   - Registro automático no banco de dados

2. **Remover Alimentos**
   - Registrar saída de alimentos
   - Quantidade máxima não pode ser negativa
   - Histórico automático

3. **Visualizar Estoque**
   - Quantidade atual de cada produto
   - Dashboard do sistema

---

## 🛠️ Tecnologias Utilizadas

- **Python 3.x**
- **Flask** - Framework web
- **SQLite3** - Banco de dados
- **Werkzeug** - Criptografia de senhas

---

## 🚀 Como Executar

1. Certifique-se de ter as dependências instaladas:
```bash
pip install flask werkzeug
```

2. Execute a aplicação:
```bash
python sistema_merenda_escolar_flask_python.py
```

3. Abra o navegador em: `http://localhost:5000`

4. Faça login com uma das credenciais acima

---

## 📊 Estrutura do Banco de Dados

### Tabela: usuarios
- `id` - ID único
- `email` - Email do usuário
- `senha` - Senha criptografada
- `tipo` - Tipo de usuário (nutricionista/estoquista)
- `criado_em` - Data de criação

### Tabela: escolas
- `id` - ID único
- `nome` - Nome da escola
- `localizacao` - Localização
- `modalidade` - Tipo de modalidade
- `quantidade_alunos` - Quantidade de alunos

### Tabela: estoque
- `id` - ID único
- `produto` - Nome do produto
- `quantidade` - Quantidade em kg

---

## 🔒 Segurança

- As senhas são criptografadas usando o algoritmo PBKDF2 (via werkzeug)
- Cada usuário só vê opções de menu de sua funcionalidade
- Acesso a rotas restritas é protegido por autenticação
- Uso de sessões seguras do Flask

---

## 📝 Notas Importantes

- Os usuários padrão são criados automaticamente na primeira execução
- O banco de dados (merenda.db) é criado automaticamente
- Não é necessário criar usuários manualmente
- As quantidades são em quilogramas (kg), exceto Leite que é em unidades

---

## 🐛 Suporte

Para reportar bugs ou sugerir melhorias, entre em contato com a administração do sistema.
