from flask import Flask, render_template, request, redirect, session
from functools import wraps
from database import Database


class MerendaSchoolApp:
    def __init__(self, database=None):
        self.database = database or Database()
        self.app = Flask(__name__, static_folder='static', template_folder='templates')
        self.app.secret_key = 'sua_chave_secreta_aqui_12345'
        self._register_routes()

    def _login_required(self, user_type=None):
        """Decorator para exigir login"""
        def decorator(f):
            @wraps(f)
            def decorated_function(*args, **kwargs):
                if 'usuario_id' not in session:
                    return redirect('/login')
                
                if user_type and session.get('usuario_tipo') != user_type:
                    return redirect('/acesso_negado')
                
                return f(*args, **kwargs)
            return decorated_function
        return decorator

    def _register_routes(self):
        @self.app.route('/')
        def index_route():
            if 'usuario_id' in session:
                return self.home()
            return redirect('/login')

        @self.app.route('/login', methods=['GET', 'POST'])
        def login_route():
            return self.login()

        @self.app.route('/logout')
        def logout_route():
            return self.logout()

        @self.app.route('/acesso_negado')
        def acesso_negado():
            return render_template('acesso_negado.html')

        @self.app.route('/cadastrar_escola', methods=['POST'])
        @self._login_required('nutricionista')
        def cadastrar_escola_route():
            return self.cadastrar_escola()

        @self.app.route('/distribuicao', methods=['GET', 'POST'])
        @self._login_required('nutricionista')
        def distribuicao_route():
            return self.distribuicao()

        @self.app.route('/atualizar_estoque', methods=['POST'])
        @self._login_required('estoquista')
        def atualizar_estoque_route():
            return self.atualizar_estoque()

        @self.app.route('/remover_alimento', methods=['POST'])
        @self._login_required('estoquista')
        def remover_alimento_route():
            return self.remover_alimento()

    def login(self):
        if request.method == 'POST':
            email = request.form.get('email')
            senha = request.form.get('senha')
            
            usuario = self.database.autenticar_usuario(email, senha)
            if usuario:
                session['usuario_id'] = usuario['id']
                session['usuario_email'] = usuario['email']
                session['usuario_tipo'] = usuario['tipo']
                return redirect('/')
            else:
                return render_template('login.html', erro='Email ou senha inválidos')
        
        return render_template('login.html')

    def logout(self):
        session.clear()
        return redirect('/login')

    def home(self):
        escolas = self.database.list_escolas()
        estoque = self.database.list_estoque()
        num_escolas = self.database.count_escolas()
        total_alunos = self.database.total_alunos()
        modalidades = self.database.modalidades_por_escola()
        usuario_tipo = session.get('usuario_tipo')
        usuario_email = session.get('usuario_email')

        return render_template(
            'home.html',
            escolas=escolas,
            estoque=estoque,
            num_escolas=num_escolas,
            total_alunos=total_alunos,
            modalidades=modalidades,
            usuario_tipo=usuario_tipo,
            usuario_email=usuario_email
        )

    def cadastrar_escola(self):
        nome = request.form.get('nome')
        localizacao = request.form.get('localizacao')
        modalidade = request.form.get('modalidade')
        quantidade_alunos = int(request.form.get('quantidade_alunos'))
        self.database.add_escola(nome, localizacao, modalidade, quantidade_alunos)
        return redirect('/')

    def distribuicao(self):
        escolas = self.database.list_escolas()
        distribuicao = []
        total_arroz = 0
        total_feijao = 0
        total_leite = 0

        for escola in escolas:
            quantidade = escola['quantidade_alunos']
            arroz = quantidade * 2
            feijao = quantidade * 1
            leite = quantidade * 1
            total_arroz += arroz
            total_feijao += feijao
            total_leite += leite
            distribuicao.append({
                'nome': escola['nome'],
                'localizacao': escola['localizacao'],
                'modalidade': escola['modalidade'],
                'quantidade_alunos': quantidade,
                'arroz': arroz,
                'feijao': feijao,
                'leite': leite
            })

        return render_template(
            'distribuicao.html',
            distribuicao=distribuicao,
            total_alunos=self.database.total_alunos(),
            total_arroz=total_arroz,
            total_feijao=total_feijao,
            total_leite=total_leite,
            estoque=self.database.list_estoque()
        )

    def atualizar_estoque(self):
        produto = request.form.get('produto')
        quantidade = int(request.form.get('quantidade'))
        
        with self.database.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                'UPDATE estoque SET quantidade = quantidade + ? WHERE produto = ?',
                (quantidade, produto)
            )
            conn.commit()
        
        return redirect('/')

    def remover_alimento(self):
        produto = request.form.get('produto')
        quantidade = int(request.form.get('quantidade'))
        
        with self.database.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                'UPDATE estoque SET quantidade = CASE WHEN quantidade - ? < 0 THEN 0 ELSE quantidade - ? END WHERE produto = ?',
                (quantidade, quantidade, produto)
            )
            conn.commit()
        
        return redirect('/')

    def create_app(self):
        return self.app
