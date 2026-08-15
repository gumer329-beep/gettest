INPUT_PATH_GETNET = "data/input/GETNET"
TABLE_CONFIGS = {
    "GETNET": {
        "query_maping": [  # ← Obtener filtro
            {
                "columna_csv": "Sucursal",
                "tabla_catalogo": "Tesoreria_Referencia",
                "columna_relacion_catalogo": "Referencia",
                "columna_id_catalogo": "Id",
                "alias_destino": "Id_Referencia",
                # "where_clause": "IdFormaPago =  AND IdSubFormaPago = ",  # ← Ajusta aquí
                "enabled": False,
            }
        ],
    }
}
