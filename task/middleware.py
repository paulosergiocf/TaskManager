
"""
Funcionamento do Middleware
__init__(self, get_response):

Esse método é chamado uma vez quando o servidor Django inicia. 
O parâmetro get_response representa a função que processa a próxima etapa da solicitação. 
É armazenado como um atributo da classe para ser chamado mais tarde.
__call__(self, request):

Esse método é chamado em cada requisição.
Aqui, o middleware adiciona um atributo personalizado ao objeto request chamado user_info. 
Esse atributo armazena um dicionário com informações sobre o usuário logado (request.user).
Em seguida, o middleware chama get_response(request) para continuar o processamento da solicitação e retornar a resposta.
Vantagens de Usar Este Middleware
Centralização de Lógica:

O middleware centraliza a lógica de adicionar informações sobre o usuário a cada requisição, 
evitando a repetição de código em diferentes partes da aplicação.
Facilidade de Acesso:

Qualquer parte da aplicação pode acessar as informações do usuário por meio de request.user_info['user'], 
sem precisar consultar diretamente o objeto request.user.
Expansibilidade:

Este middleware pode ser facilmente expandido para incluir outras informações relevantes sobre o usuário, 
omo permissões, grupos ou preferências.
"""

class UserInfoMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        request.user_info = {
            'user': request.user,
        }
        response = self.get_response(request)
        return response
