# models.py
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Registro(db.Model):
    __tablename__ = 'registro'

    registro_id = db.Column(db.Integer, primary_key=True)
    aeronave = db.Column(db.String(120))
    prefixo = db.Column(db.String(120))
    dt_voo = db.Column(db.Date)
    origem_voo = db.Column(db.String(120))
    nome_piloto = db.Column(db.String(120))
    empresa = db.Column(db.String(120))
    cnpj = db.Column(db.String(18))
    oma = db.Column(db.String(120))
    relatorio_empresa = db.Column(db.String(120))
    horas_voadas = db.Column(db.Interval)
    custo_do_voo = db.Column(db.Float)
    numero_da_nota_fiscal = db.Column(db.String(120))
    data_da_nota_fiscal = db.Column(db.Date)
    numero_do_sei = db.Column(db.String(120))
    finalidade = db.Column(db.String(255))
    id_google = db.Column(db.String(255), unique=True)

class Destino(db.Model):
    __tablename__ = 'destino'

    destino_id = db.Column(db.Integer, primary_key=True)
    registro_id = db.Column(db.Integer, db.ForeignKey('registro.registro_id'))
    ordem = db.Column(db.Integer)
    destino = db.Column(db.String(255))
