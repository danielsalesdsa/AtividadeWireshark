from socket import *
import sys

# Cria o socket TCP (orientado à conexão)
socket_servidor = socket(AF_INET, SOCK_STREAM)

# Prepara o socket do servidor
socket_servidor.bind(('', 6789))
socket_servidor.listen(1)

while True:
    # Estabelece a conexão
    print('Ready to serve...')
    socket_conexao, endereco_cliente = socket_servidor.accept()
    
    try:
        # Recebe a mensagem do cliente (requisição HTTP)
        mensagem = socket_conexao.recv(1024).decode()
        
        nome_arquivo = mensagem.split()[1]
        arquivo = open(nome_arquivo[1:])
        dados_arquivo = arquivo.read()
        
        # Envia a linha de status do cabeçalho HTTP
        socket_conexao.send("HTTP/1.1 200 OK\r\n".encode())
        socket_conexao.send("\r\n".encode())
        
        # Envia o conteúdo do arquivo ao cliente
        for i in range(0, len(dados_arquivo)):
            socket_conexao.send(dados_arquivo[i].encode())
        socket_conexao.send("\r\n".encode())
        
        # Fecha a conexão com o cliente
        socket_conexao.close()
        
    except IOError:
        # Envia mensagem de erro 404 se o arquivo não for encontrado
        socket_conexao.send("HTTP/1.1 404 Not Found\r\n".encode())
        socket_conexao.send("\r\n".encode())
        socket_conexao.send("<html><body><h1>404 Not Found</h1></body></html>".encode())
        
        # Fecha o socket do cliente
        socket_conexao.close()

socket_servidor.close()
sys.exit()