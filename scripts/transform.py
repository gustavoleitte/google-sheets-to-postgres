from datetime import datetime, timedelta

def format_date(date_str):
    if not date_str:
        return None
    try:
        return datetime.strptime(date_str, '%d/%m/%Y').date()
    except ValueError:
        return None

def format_float(value_str):
    try:
        return float(value_str.replace('.', '').replace(',', '.'))
    except ValueError:
        return None

def format_duration(horas_voadas_str):
    try:
        horas, minutos, segundos = map(int, horas_voadas_str.split(':'))
        return timedelta(hours=horas, minutes=minutos, seconds=segundos)
    except ValueError:
        return None

def truncate_string(value, max_length):
    if value and isinstance(value, str):
        return value[:max_length]
    return value

def find_header_index(values, headers):
    for idx, row in enumerate(values):
        if all(header in row for header in headers):
            return idx
    return None

