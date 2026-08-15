from scripts.processors.process_input import leer_csv, pd
from scripts.config import INPUT_PATH_GETNET


def clean_getnet_data():
    """Realiza la limpieza de los datos de Getnet."""
    df = leer_csv(INPUT_PATH_GETNET).copy()
    all_results = []
    df["Total"] = pd.to_numeric(df["Total"], errors="coerce")
    df["Fecha Depósito"] = pd.to_datetime(
        df["Fecha Depósito"], format="%d/%m/%Y", errors="coerce"
    )

    filtro_venta = ["Venta", "Devolución"]
    mascara_venta = df["Tipo Transacción"].isin(filtro_venta)
    mascara_deposito = df["Fecha Depósito"].notna()
    df = df[mascara_venta & mascara_deposito]
    all_results.append(df)  # Acumulamos
    print(f"Procesado lote con {len(df)} filas, acumulados {len(all_results)} chunks")
    df_final = pd.concat(all_results, ignore_index=True)
    # 🚀 ELIMINAR DUPLICADOS EN TODO EL CONJUNTO
    df_sin_duplicados = df_final.drop_duplicates()
    df_sin_duplicados = (
        df_sin_duplicados.groupby(
            [
                "Afiliación",
                "Nombre del comercio",
                "Tipo Transacción",
                "Fecha Transacción",
            ]
        )
        .agg({"Total": "sum"})
        .reset_index()
    )

    # Unir todos los resultados en un solo DataFrame

    # Exportar con un solo header
    df_sin_duplicados.to_csv(
        "resultado_sin_duplicados.csv", index=False, encoding="latin1"
    )
    print(f"Total filas procesadas (con duplicados): {len(df_final)}")
    print(f"Filas después de eliminar duplicados: {len(df_sin_duplicados)}")


# clean_getnet_data()
