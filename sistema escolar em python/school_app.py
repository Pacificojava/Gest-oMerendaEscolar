from flask import Flask, render_template, request, redirect
from database import Database


class MerendaSchoolApp:
    def __init__(self, database=None):
        self.database = database or Database()
        self.app = Flask(__name__, static_folder='static', template_folder='templates')
        self._register_routes()

    def _register_routes(self):
        @self.app.route('/')
        def home_route():
            return self.home()

        @self.app.route('/cadastrar_escola', methods=['POST'])
        def cadastrar_escola_route():
            return self.cadastrar_escola()

        @self.app.route('/distribuicao', methods=['POST'])
        def distribuicao_route():
            return self.distribuicao()

    def home(self):
        escolas = self.database.list_escolas()
        estoque = self.database.list_estoque()
        num_escolas = self.database.count_escolas()
        total_alunos = self.database.total_alunos()
        modalidades = self.database.modalidades_por_escola()

        return render_template(
            'home.html',
            escolas=escolas,
            estoque=estoque,
            num_escolas=num_escolas,
            total_alunos=total_alunos,
            modalidades=modalidades
        )

    def cadastrar_escola(self):
        nome = request.form['nome']
        localizacao = request.form['localizacao']
        modalidade = request.form['modalidade']
        quantidade_alunos = int(request.form['quantidade_alunos'])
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

    def create_app(self):
        return self.app
