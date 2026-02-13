#P rojeto Django

Este repositório contém um projeto web desenvolvido com o framework **Django (Python)** para fins de estudo e prática de desenvolvimento backend.

---

# Sobre o Projeto

O objetivo deste projeto é praticar:

- Estruturação de projetos Django
- Organização de apps
- Templates (HTML)
- Arquivos estáticos (CSS/JS)
- Banco de dados SQLite
- Uso de Git e GitHub


# Estrutura

django/
│
├── core/              # Configurações principais do projeto
├── app/               # Aplicação principal
├── templates/app/     # Arquivos HTML
├── static/app/        # CSS, JS e arquivos estáticos
├── manage.py          # Comandos do Django
└── db.sqlite3         # Banco de dados (desenvolvimento)

---

## Tecnologias Utilizadas

- Python
- Django
- SQLite
- HTML
- CSS
- Git

---

# Como Executar o Projeto

# Clone o repositório

```bash
git clone https://github.com/Arthur2173/django.git
cd django

#Verifique se o Django esta instalado na sua maquina

pip install django

#comandos para criar o banco de dados(models)

python3 manage.py makemigrations

python3 manage.py migrate

#iniciar o servidor 

python3 manage.py runserver


 


