from django.contrib.auth import get_user_model
from core.models import Problema

User = get_user_model()

# Criar usuário cliente de teste
cliente, created = User.objects.get_or_create(username='test_cliente')
if created:
    cliente.set_password('senha123')
    cliente.is_cliente = True
    cliente.save()

# Criar usuário oficina de teste
oficina, created = User.objects.get_or_create(username='test_oficina')
if created:
    oficina.set_password('senha123')
    oficina.is_oficina = True
    oficina.save()

# Criar problema de teste
problema, created = Problema.objects.get_or_create(
    cliente=cliente,
    titulo='Teste de Aceitação',
    modelo_carro='Fiat Uno',
    descricao='Descrição de teste para aceitar chamado via view.'
)
if created:
    print(f"Problema criado: {problema.pk}")
else:
    print(f"Problema já existe: {problema.pk}")

# Usar test client para simular login da oficina e aceitar o problema via POST
from django.test import Client
c = Client()
logged_in = c.login(username='test_oficina', password='senha123')
print('Login oficina:', logged_in)

# Acessar página de detalhe (GET)
resp_get = c.get(f'/problema/{problema.pk}/')
print('GET /problema/:', resp_get.status_code)

# Enviar POST para aceitar
resp_post = c.post(f'/problema/{problema.pk}/')
print('POST /problema/:', resp_post.status_code, 'Redirected:', resp_post.status_code in (301,302))

# Recarregar objeto e mostrar resultados
problema.refresh_from_db()
print('Status depois do POST:', problema.status)
print('Oficina atribuída:', problema.oficina.username if problema.oficina else None)
