# Condomínio Manager

Sistema web em Python para gestão básica de condomínio, estruturado de forma modular com Flask.

## Funcionalidades

- Autenticação administrativa
- Dashboard gerencial
- Cadastro de unidades
- Cadastro de moradores
- Controle financeiro de cobranças
- Identificação automática de cobranças pendentes/atrasadas
- Registro e encerramento de ocorrências
- Controle de entrada e saída de visitantes
- Persistência com SQLAlchemy e SQLite
- Organização por módulos/Blueprints
- Testes básicos com pytest

## Arquitetura

```text
condominio_manager/
├── app/
│   ├── auth/
│   ├── dashboard/
│   ├── fees/
│   ├── occurrences/
│   ├── residents/
│   ├── units/
│   ├── visitors/
│   ├── static/
│   ├── templates/
│   ├── config.py
│   ├── extensions.py
│   ├── models.py
│   ├── services.py
│   └── __init__.py
├── tests/
├── .env.example
├── requirements.txt
├── README.md
└── run.py
```

## Instalação

### Windows

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python run.py
```

### Linux/macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python run.py
```

Abra:

```text
http://127.0.0.1:5000
```

## Primeiro acesso

- Usuário: `admin`
- Senha: `admin123`

> Troque a senha e a SECRET_KEY antes de usar em produção.

## Banco de dados

Por padrão o sistema usa SQLite, criando `condominio.db` automaticamente.

Para outro banco, defina a variável:

```env
DATABASE_URL=postgresql://usuario:senha@localhost/condominio
```

Para PostgreSQL também será necessário instalar o driver apropriado.

## Práticas utilizadas

- Application Factory
- Blueprints por domínio
- Camada de configuração separada
- Extensões desacopladas da aplicação
- ORM com SQLAlchemy
- Senhas armazenadas por hash
- Models centralizados e serviços de regra de negócio separados
- Templates reutilizando layout base
- Rotas protegidas por autenticação
- Testes automatizados básicos

## Próximas evoluções recomendadas

A estrutura já permite acrescentar sem reescrever a aplicação:

- Controle de usuários e perfis de acesso
- Síndico, administrador, porteiro e morador
- Reservas de salão, churrasqueira e áreas comuns
- Correspondências e encomendas
- Prestadores de serviço
- Assembleias, atas e votações
- Comunicação e avisos
- Multas
- Boletos/Pix
- Relatórios PDF/Excel
- API REST
- PostgreSQL
- Docker
- Logs e auditoria
- Upload de documentos
- LGPD
