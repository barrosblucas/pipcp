# SIPCP - Sistema Inteligente de Planejamento de Compras Públicas

## Visão Geral

Plataforma para automatizar e padronizar o planejamento de compras públicas (DFD, ETP, TR) conforme a Lei 14.133/2021.

## Arquitetura

- **Backend:** Python 3.12+ (FastAPI)
- **Banco de Dados:** MongoDB 8.0+ (Beanie ODM)
- **Frontend:** React 18+ (Vite + Tailwind CSS)

## Pré-requisitos

- Python 3.12+
- Node.js 18+
- MongoDB rodando localmente (porta 27017)

## Como Rodar

### Backend

1. Entre na pasta `backend`:
   ```bash
   cd backend
   ```
2. Instale as dependências (usando Poetry é recomendado, mas pip funciona se tiver requirements):
   ```bash
   pip install poetry
   poetry install
   ```
3. Crie um arquivo `.env` na pasta `backend` (se não existir) com:
   ```env
   MONGODB_URL=mongodb://localhost:27017
   MONGODB_DB_NAME=sipcp_db
   SECRET_KEY=sua_chave_secreta_aqui
   ```
4. Rode o servidor:
   ```bash
   poetry run uvicorn app.main:app --reload
   ```
   O backend estará em: `http://localhost:8000`
   Documentação API (Swagger): `http://localhost:8000/docs`

### Frontend

1. Entre na pasta `frontend`:
   ```bash
   cd frontend
   ```
2. Instale as dependências:
   ```bash
   npm install
   ```
3. Rode o servidor de desenvolvimento:
   ```bash
   npm run dev
   ```
   O frontend estará em: `http://localhost:5173`

## Estrutura do Projeto

- `/backend`: Código fonte da API
  - `/app/models`: Modelos do banco de dados (Beanie)
  - `/app/api`: Rotas da API
  - `/app/core`: Configurações e segurança
- `/frontend`: Código fonte da interface
  - `/src/pages`: Páginas (Dashboard, Login)
  - `/src/components`: Componentes reutilizáveis
