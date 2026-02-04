<h1 align="center">Novo WhatsApp</h1>

<p align="center">
  Um aplicativo web de mensageiro moderno e intuitivo, inspirado no WhatsApp.
  <br />
  Desenvolvido com Python e Flask, oferecendo uma experiência de chat em tempo real com interface web responsiva.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Status-Em%20Desenvolvimento-blue" alt="Status do Projeto" />
  <img src="https://img.shields.io/badge/License-MIT-yellow" alt="Licença" />
  <img src="https://img.shields.io/badge/Platform-Web-green" alt="Plataformas" />
</p>

---

## Tecnologias / Tech Stack

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white" alt="Flask" />
  <img src="https://img.shields.io/badge/SQLAlchemy-D71F00?style=for-the-badge&logo=sqlalchemy&logoColor=white" alt="SQLAlchemy" />
  <img src="https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white" alt="HTML5" />
  <img src="https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white" alt="CSS3" />
  <img src="https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white" alt="SQLite" />
</p>

---

## Principais Funcionalidades

- Sistema de autenticação completo (login e cadastro)
- Gerenciamento de contatos
- Envio e recebimento de mensagens em tempo real
- Sessões de usuário persistentes
- Interface web responsiva e moderna
- Banco de dados relacional com SQLAlchemy
- Estrutura MVC para organização do código

---

## Estrutura do Projeto

NovoWhatsApp/ <br/>
├── app.py <br/>
├── database.py <br/>
├── requirements.txt <br/>
├── models/ <br/>
│   ├── __init__.py <br/>
│   ├── contacts.py <br/>
│   ├── messages.py <br/>
│   ├── sessions.py <br/>
│   └── user.py <br/>
├── static/ <br/>
│   └── styles.css <br/>
├── templates/ <br/>
│   ├── index.html <br/>
│   ├── signin.html <br/>
│   └── signup.html <br/>
├── instance/ <br/>
└── __pycache__/ <br/>

---

## Arquitetura

O projeto segue uma arquitetura MVC (Model-View-Controller) simplificada:

- **Model**: Camada de dados com SQLAlchemy ORM, definindo as entidades User, Contacts, Messages e Sessions
- **View**: Templates HTML com CSS para a interface do usuário
- **Controller**: Aplicação Flask em app.py que gerencia as rotas e lógica de negócio
- **Database**: Configuração do banco de dados SQLite em database.py

A aplicação utiliza Flask como framework web principal, SQLAlchemy para mapeamento objeto-relacional, e templates Jinja2 para renderização das páginas HTML.

---

## Instalação

Siga os passos abaixo para rodar o projeto localmente:

No terminal: <br/>

### Clone o repositório
```bash
git clone https://github.com/seu-usuario/NovoWhatsApp.git
```

### Acesse o diretório
```bash
cd NovoWhatsApp
```

### Crie um ambiente virtual (opcional, mas recomendado)
```bash
python -m venv venv
source venv/bin/activate  # No Windows: venv\Scripts\activate
```

### Instale as dependências
```bash
pip install -r requirements.txt
```

### Execute a aplicação
```bash
python app.py
```

---

## Uso

1. Acesse a aplicação no navegador
2. Faça cadastro ou login
3. Adicione contatos
4. Inicie conversas enviando mensagens
5. Gerencie suas sessões ativas

---

<p align="center"> Desenvolvido com ❤️ usando Python e Flask </p>