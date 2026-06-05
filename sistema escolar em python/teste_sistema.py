#!/usr/bin/env python
# -*- coding: utf-8 -*-

from database import Database
from school_app import MerendaSchoolApp

# Testar banco de dados
db = Database('merenda.db')

# Verificar usuários criados
nutricionista = db.get_usuario_by_email('nutricionista@escola.com')
estoquista = db.get_usuario_by_email('estoquista@escola.com')

print('✓ Usuários criados com sucesso!')
print(f'  - Nutricionista: {nutricionista["email"]} (tipo: {nutricionista["tipo"]})')
print(f'  - Estoquista: {estoquista["email"]} (tipo: {estoquista["tipo"]})')
print()

# Testar autenticação
resultado = db.autenticar_usuario('nutricionista@escola.com', '12345678')
if resultado:
    print('✓ Autenticação funcionando!')
    print(f'  Email: {resultado["email"]}, Tipo: {resultado["tipo"]}')
print()

# Testar app
app = MerendaSchoolApp()
print('✓ Aplicação carregada com sucesso!')
print()
print('═' * 50)
print('✨ SISTEMA PRONTO PARA USO!')
print('═' * 50)
print()
print('Acesse: http://localhost:5000')
print()
print('Credenciais de Teste:')
print('  Nutricionista: nutricionista@escola.com / 12345678')
print('  Estoquista: estoquista@escola.com / 12345678')
