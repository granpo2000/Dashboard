Alunos: 

Cristhian Markos Pusca - RGM 13329472
Lucas Bernini - 31731911

Execução da Aplicação

Criar ambiente virtual: 
python -m venv venv

Ativar ambiente virtual: 
venv\Scripts\activate

Instalar dependências: 
pip install -r requirements.txt

Rodar aplicação: 
python app.py
Acessar em: http://127.0.0.1:5000

Observações:

Senhas são armazenadas com hash usando Flask-Bcrypt.

Validação de e-mail é feita via WTForms com o validador.

Filtragem de tarefas é case-insensitive.

Todos os templates utilizam herança de Email() .base.html para consistência visual
