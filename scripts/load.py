import os
from dotenv import load_dotenv
from models import db, Registro, Destino
from flask import Flask
from scripts.transform import *

load_dotenv()


app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('POSTGRES_URI')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)

def registro_existe(id_google):
    return db.session.query(db.exists().where(Registro.id_google == id_google)).scalar()

def add_data_to_db(sheet):
    nomes_das_abas = ['CESSNA AGOSTO 2025', 'CARAVAN AGOSTO 2025', 'HELICÓPTERO AGOSTO 2025', 'AEROMÉDICO AGOSTO 2025']
    mapa_aeronave = {
        'CESSNA AGOSTO 2025': 'CESSNA',
        'CARAVAN AGOSTO 2025': 'CARAVAN',
        'HELICÓPTERO AGOSTO 2025': 'HELICÓPTERO',
        'AEROMÉDICO AGOSTO 2025': 'AEROMÉDICO'
    }

    with app.app_context():
        try:
            for nome_da_aba in nomes_das_abas:
                worksheet = sheet.worksheet(nome_da_aba)
                values = worksheet.get_all_values() #Extrai todos os dados da aba atual
                headers = ['Nº', 'RELATÓRIO DA VOARE', 'PREFIXO', 'DATA DO VOO', 'NOME DO PILOTO', 'TRAJETO',
                           'HORAS VOADAS', 'CUSTO DO VOO', 'O.M.A', 'NÚMERO SEI', 'FINALIDADE']
                start_idx = find_header_index(values, headers)

                if start_idx is not None:
                    data_rows = values[start_idx + 1:]

                    for row in data_rows:
                        if len(row) < 12 or not row[1]: #Desconsidera linhas vazias ou incompletas
                            continue

                        aeronave = mapa_aeronave.get(nome_da_aba, '')
                        id_google = f"{row[1]}-{aeronave}-AGOSTO-2025"

                        if registro_existe(id_google):
                            continue

                        dt_voo = format_date(row[4])
                        if dt_voo is None:
                            continue

                        horas_voadas = format_duration(row[7])
                        if horas_voadas is None:
                            continue

                        registro = Registro(
                            aeronave=aeronave,
                            prefixo=row[3],
                            dt_voo=dt_voo,
                            origem_voo="Boa Vista-RR",
                            nome_piloto=row[5],
                            empresa="VOARE TÁXI AÉREO",
                            cnpj="00.581.615/0001-59",
                            oma=truncate_string(row[9], 120),
                            relatorio_empresa=truncate_string(row[1], 120),
                            horas_voadas=horas_voadas,
                            custo_do_voo=format_float(row[8]),
                            numero_da_nota_fiscal="",
                            data_da_nota_fiscal=dt_voo,
                            numero_do_sei=truncate_string(row[10], 120),
                            finalidade=truncate_string(row[11], 255),
                            id_google=id_google
                        )
                        db.session.add(registro)
                        db.session.flush()

                        destinos = row[6].split('-')
                        for ordem, destino_nome in enumerate(destinos):
                            destino = Destino(
                                registro_id=registro.registro_id,
                                ordem=ordem + 1,
                                destino=destino_nome.strip()
                            )
                            db.session.add(destino)

            db.session.commit()
        except Exception as e:
            db.session.rollback()
            print(f"Erro: {e}")
