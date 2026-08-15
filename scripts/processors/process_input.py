from pathlib import Path
import pandas as pd
from scripts.config import INPUT_PATH_GETNET


def leer_csv(INPUT_PATH):
    """Lee archivos CSV de la carpeta de entrada y devuelve una lista de DataFrames."""
    columnsgetnet = [
        "Fecha Depósito",
        "Fecha de cierre",
        "Hora Transacción",
        "Afiliación",
        "Nombre del comercio",
        "Tipo Transacción",
        "Fecha Transacción",
        "Total",
    ]
    input_folder = Path(INPUT_PATH)
    csv_files = list(input_folder.glob("*.csv"))
    if not csv_files:
        print(
            f"No se encontraron archivos CSV en la carpeta: {input_folder.absolute()}"
        )
        return
    else:
        print(
            f"Encontrados {len(csv_files)} archivos CSV en la carpeta: {input_folder.absolute()}"
        )
        all_results = []
        for file in csv_files:
            print(f"Procesando len({len(csv_files)}): {file.name}")
            if INPUT_PATH == INPUT_PATH_GETNET:
                chunk_size = 100000
                # Ajusta este valor según la memoria disponible
                for chunk in pd.read_csv(
                    file,
                    usecols=columnsgetnet,
                    chunksize=chunk_size,
                    encoding="latin1",
                    # header="True",
                    keep_default_na=False,
                    dtype=str,
                ):
                    all_results.append(chunk)
        return pd.concat(all_results, ignore_index=True)
