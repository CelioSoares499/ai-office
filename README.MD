# AI Office

Plataforma experimental de gerenciamente e orquestração
de agentes de Inteligência Artificial.

## Sobre o projeto

O AI Office é um projeto de portfólio desenvolvido com o
objeitvo de estudar e aplicar conceitos de:

- Desenvolvimento de APIs com Python
- Inteligencia artificial generativa.
- Arquitetura multiagentes.
- Automação de processos.
- Integração entre sistemas.

## Tecnologias

- Python
- FastAPI
- Uvicorn
- Git
- GitHub

## Funcionalidades atuais

- [X] API inicial com FastAPI
- [X] Endpoint de apresentação
- [X] Endpoint de health check
- [X] Listagem demonstrativa de agentes
- [X] Endpoint de informações do escritório

## Próximas implementações

- [ ] Persistência com PostgreSQL
- [ ] Cadastro de agentes
- [ ] Integração com modelos de IA
- [ ] Orquestração com n8n
- [ ] Arquitetura multiagentes
- [ ] Interface visual 3D

## Execução local

### 1. Clone o repositório

git clone URL_DO_REPOSITORIO

### 2. Entre na pasta backend

cd backend

### 3. Crie o ambiente virtual

python -m venv .venv

### 4. Ative o ambiente virtual

Windows PowerShell:

.\.venv\Scripts\Activate.ps1

### 5. Instale as dependências

pip install -r requirements.txt

### 6. Execute a API

python -m uvicorn app.main:app --reload

## Documentação da API

Após iniciar o servidor:

http://127.0.0.1:8000/docs

## Status

Em desenvolvimento.
