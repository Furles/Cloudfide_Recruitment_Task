import pandas as pd
import re


def add_virtual_column(df, role, new_column):
    # 1. Walidacja: nazwa nowej kolumny może mieć TYLKO litery i podkreślniki
    # (To sprawi, że "label3" z testu zwróci pusty DF)
    if not re.fullmatch(r'[a-zA-Z_]+', new_column):
        return pd.DataFrame()

    # 2. Walidacja: czy w 'role' nie ma zakazanych znaków (jak '&')
    # Dozwolone: litery, podkreślniki, operatory (+, -, *) i spacje
    if not re.fullmatch(r'[a-zA-Z_ \+\-\*]+', role):
        return pd.DataFrame()

    try:
        # Kopiujemy DF, aby nie zmieniać oryginału
        df_result = df.copy()

        # 3. Próba wykonania operacji
        # eval() sam sprawdzi, czy kolumny z 'role' istnieją w df
        # Jeśli nie istnieją, rzuci wyjątek i przejdzie do 'except'
        df_result = df_result.eval(f"{new_column} = {role}")

        return df_result

    except Exception:
        # Zwraca pusty DF, jeśli kolumny nie istnieją lub formuła jest błędna
        return pd.DataFrame()