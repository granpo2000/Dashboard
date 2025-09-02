from models import Livro, Usuario, Emprestimo
from sqlalchemy.orm import Session

# ---------------- LIVROS ----------------
def adicionar_livro(db: Session, titulo, autor, ano, genero):
    livro = Livro(titulo=titulo, autor=autor, ano=ano, genero=genero)
    db.add(livro)
    db.commit()
    db.refresh(livro)
    return livro

def listar_livros(db: Session):
    return db.query(Livro).all()

def buscar_livro(db: Session, titulo):
    return db.query(Livro).filter(Livro.titulo.ilike(f"%{titulo}%")).all()

def remover_livro(db: Session, livro_id):
    livro = db.query(Livro).filter(Livro.id == livro_id).first()
    if livro:
        db.delete(livro)
        db.commit()
        return True
    return False

# ---------------- USUÁRIOS ----------------
def adicionar_usuario(db: Session, nome, email):
    usuario = Usuario(nome=nome, email=email)
    db.add(usuario)
    db.commit()
    db.refresh(usuario)
    return usuario

def listar_usuarios(db: Session):
    return db.query(Usuario).all()

# ---------------- EMPRÉSTIMOS ----------------
def emprestar_livro(db: Session, usuario_id, livro_id):
    livro = db.query(Livro).filter(Livro.id == livro_id, Livro.disponivel == 1).first()
    usuario = db.query(Usuario).filter(Usuario.id == usuario_id).first()

    if livro and usuario:
        livro.disponivel = 0
        emprestimo = Emprestimo(usuario_id=usuario_id, livro_id=livro_id)
        db.add(emprestimo)
        db.commit()
        db.refresh(emprestimo)
        return emprestimo
    return None

def devolver_livro(db: Session, emprestimo_id):
    emprestimo = db.query(Emprestimo).filter(Emprestimo.id == emprestimo_id).first()
    if emprestimo:
        emprestimo.livro.disponivel = 1
        db.delete(emprestimo)
        db.commit()
        return True
    return False
