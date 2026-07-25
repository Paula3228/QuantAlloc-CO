#Aquí es donde ocurre la fase Transform (Transformación): la limpieza matemática para asegurarnos de que no entre "basura" al optimizador.
import pandas as pd
from datetime import datetime

# Importamos nuestros propios módulos
from database.db_manager import DatabaseManager
from ingestion.bvc_loader import BVCLoader

def run_bvc_pipeline():
    print("=== Iniciando Pipeline ETL para BVC ===")
    
    # 1. Instanciamos nuestras "máquinas"
    db = DatabaseManager()
    bvc_extractor = BVCLoader(api_key="TU_API_KEY_AQUI")
    
    # 2. Definimos nuestro universo de inversión inicial (Activos BVC de alta liquidez)
    tickers_bvc = ["ECOPETROL", "PFBCOLOM", "ISA", "GEB", "CELSIA"]
    start_date = "2020-01-01" # Histórico de largo plazo para SAA
    end_date = datetime.now().strftime("%Y-%m-%d")
    
    # 3. Iteramos sobre cada activo
    for ticker in tickers_bvc:
        
        # --- ETAPA 1: EXTRACT (Extracción) ---
        df_raw = bvc_extractor.fetch_historical_data(ticker, start_date, end_date)
        
        # Si la API falló y devolvió un DataFrame vacío, saltamos al siguiente ticker
        if df_raw.empty:
            print(f"⚠️ Sin datos extraídos para {ticker}. Saltando...")
            continue
            
        # --- ETAPA 2: TRANSFORM (Transformación) ---
        print(f"[{datetime.now().strftime('%H:%M:%S')}] Transformando datos para {ticker}...")
        df_clean = df_raw.copy()
        
        # A. Estandarización de Fechas
        df_clean['trade_date'] = pd.to_datetime(df_clean['trade_date']).dt.date
        
        # B. Limpieza de Nulos (Solo eliminamos si falta el precio o el volumen por error de la API)
        df_clean = df_clean.dropna(subset=['close_price', 'volume'])
        
        # C. Eliminación de Duplicados
        df_clean = df_clean.drop_duplicates(subset=['ticker', 'trade_date'], keep='last')
        
        # ELIMINADO: El filtro df_clean = df_clean[df_clean['volume'] > 0] fue removido.
        # Ahora los días con volumen 0 entrarán a MySQL para que el usuario 
        # y el módulo de Screening decidan qué hacer con ellos.
        
        if df_clean.empty:
            print(f"⚠️ {ticker} quedó vacío tras la limpieza. Saltando...")
            continue

        # --- ETAPA 3: LOAD (Carga) ---
        print(f"[{datetime.now().strftime('%H:%M:%S')}] Cargando {len(df_clean)} registros de {ticker} en MySQL...")
        
        # Usamos 'append' para agregar datos nuevos sin borrar los históricos existentes
        db.insert_dataframe(df_clean, table_name="bvc_equity", if_exists="append")
        
    print("=== Pipeline ETL BVC Finalizado ===")

if __name__ == "__main__":
    run_bvc_pipeline()