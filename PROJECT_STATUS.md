# Status do Projeto SIPCP

Este documento mantém o registro atualizado das funcionalidades, arquitetura e estrutura do projeto **SIPCP - Sistema Inteligente de Planejamento de Compras Públicas**.

**Última Atualização:** 21/11/2025

---

## 1. Visão Geral

O SIPCP é uma plataforma para automatizar e padronizar o planejamento de compras públicas (DFD, ETP, TR) conforme a Lei 14.133/2021.

## 2. Stack Tecnológica

- **Backend:** Python 3.12+ (FastAPI)
- **Banco de Dados:** MongoDB 8.0+ (Beanie ODM - Async)
- **Frontend:** React 18+ (Vite + Tailwind CSS)
- **Autenticação:** JWT (OAuth2 Password Flow)
- **Segurança:** Bcrypt (Nativo)

---

## 3. Funcionalidades Implementadas

### 3.1 Backend (API)

O backend está rodando na porta `8000` e possui os seguintes módulos:

#### **Autenticação & Segurança**

- [x] Login com JWT (`POST /api/v1/auth/login`)
  - [x] Correção: Uso de `application/x-www-form-urlencoded` no frontend.
- [x] Recuperação de usuário atual (`GET /api/v1/auth/me`)
- [x] Hash de senha com Bcrypt
- [x] Middleware de proteção de rotas

#### **Gestão de Usuários**

- [x] Modelo de dados `User` com perfis
- [x] Cadastro de usuários (`POST /api/v1/users/`)
- [x] Listagem de usuários (`GET /api/v1/users/`)
- [x] **Seed:** Script `seed.py` funcional.

#### **Gestão de Documentos**

- [x] Modelo de dados `DocumentFile`
- [x] Upload de arquivos PDF/DOCX (`POST /api/v1/documents/upload`)
  - [x] Extração de texto automática (OCR via PyMuPDF)
- [x] Listagem de documentos (`GET /api/v1/documents/`)

### 3.2 Frontend (Interface)

O frontend está rodando na porta `5173` e possui:

#### **Estrutura Base**

- [x] Roteamento (Login -> Dashboard)
- [x] Layout Principal com Sidebar e Logout
- [x] **Correção:** Login agora envia dados no formato correto para OAuth2.

#### **Páginas**

- [x] **Login:** Integrado e corrigido.
- [x] **Dashboard:** Visão geral.
- [x] **Documentos:** Upload e Listagem integrados.
- [x] **Busca Inteligente:** Interface pronta.
- [x] **Configurações:** Interface pronta.
- [x] **Admin:** Painel de gestão de usuários integrado.

---

## 4. Estrutura de Arquivos Atual

### Backend (`/backend`)

```
/app
  /api/v1          # Rotas da API
  /core            # config.py, security.py
  /db              # mongodb.py
  /models          # user.py, document.py
  /services        # ocr.py
  main.py          # Entrypoint
seed.py            # Script de inicialização
```

### Frontend (`/frontend`)

```
/src
  /components      # Layout.tsx
  /pages           # Dashboard.tsx, Login.tsx, Documents.tsx, Search.tsx, Settings.tsx, Admin.tsx
  /context         # AuthContext.tsx
  App.tsx          # Rotas
```

---

## 5. Próximos Passos (Roadmap Imediato)

1.  **Busca Textual:** Implementar endpoint de busca full-text no MongoDB (`/api/v1/search`).
2.  **Geração de DFD:** Criar template e formulário para o Documento de Formalização da Demanda.
3.  **Validação E2E:** Confirmar funcionamento completo do Admin e Upload.
