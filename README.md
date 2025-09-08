# CRUD MongoDB com Python e Docker

Este projeto demonstra como realizar operações de CRUD (Create, Read, Update, Delete) em um banco de dados MongoDB utilizando Python e a biblioteca `pymongo`. O ambiente do banco de dados é facilmente configurado usando Docker e inclui o `mongo-express` para visualização dos dados via navegador.

## Funcionalidades

- **CRUD completo**: Criação, leitura, atualização e remoção de usuários no MongoDB.
- **Script Python**: O arquivo `app.py` contém funções para cada operação.
- **Docker**: Facilita a execução do MongoDB e do mongo-express localmente.
- **Visualização web**: Acesse o mongo-express para visualizar e editar dados pelo navegador.

## Pré-requisitos

- [Python 3.8+](https://www.python.org/downloads/)
- [Docker](https://www.docker.com/get-started)
- [Git](https://git-scm.com/downloads)

## Instalação

1. **Clone o repositório**
   ```
   git clone https://github.com/seu-usuario/trabalho_db1.git
   cd trabalho_db1
   ```

2. **Crie o arquivo `.env`**
   ```
   MONGO_URI=mongodb://localhost:27017
   MONGO_DB=trabalho_db1
   ```

3. **Instale as dependências Python**
   ```
   pip install pymongo python-dotenv
   ```

## Executando o MongoDB e mongo-express com Docker

1. **Inicie os serviços**
   ```
   docker-compose up
   ```
2. **Acesse o mongo-express**
   - Abra o navegador e vá para: [http://localhost:8081](http://localhost:8081)

## Executando o script Python

1. **Execute o script**
   ```
   python app.py
   ```
2. O script irá:
   - Criar dois usuários
   - Listar todos os usuários
   - Atualizar um usuário
   - Deletar um usuário
   - Listar os usuários após cada operação

## Estrutura dos arquivos

- `app.py`: Script Python com as funções CRUD.
- `docker-compose.yml`: Configuração dos serviços MongoDB e mongo-express.
- `.env`: Variáveis de ambiente para conexão com o banco.
- `.data/db`: Pasta para persistência dos dados do MongoDB.

## Observações

- O script é executado via terminal, não possui interface web própria.
- Para visualizar e editar os dados via web, utilize o mongo-express conforme instruções acima.

## Licença

Este projeto é apenas para fins
