import pandas as pd
import requests
from datetime import datetime
import time

class BVCLoader:
    """
    Módulo de ingesta de datos (Extract) para renta variable de la BVC.
    Se conecta mediante peticiones HTTP a la API financiera para descargar
    los precios históricos expresados en COP.
    """

    def __init__(self, api_key: str = None):
        # En producción, estos datos pueden venir también del archivo .env
        self.base_url = "https://api.tu-proveedor-financiero.com/v1/bvc/historical"
        self.headers = {
            "Authorization": f"Bearer {api_key}" if api_key else "",
            "Content-Type": "application/json"
        }

    def fetch_historical_data(self, ticker: str, start_date: str, end_date: str) -> pd.DataFrame:
        """
        Descarga la serie de tiempo para un activo específico.
        
        Args:
            ticker (str): Símbolo de la acción (Ej: 'ECOPETROL', 'PFBCOLOM').
            start_date (str): Fecha de inicio en formato 'YYYY-MM-DD'.
            end_date (str): Fecha de fin en formato 'YYYY-MM-DD'.
            
        Returns:
            pd.DataFrame: Datos crudos extraídos de la API.
        """
        print(f"[{datetime.now().strftime('%H:%M:%S')}] Iniciando extracción para {ticker}...")
        
        params = {
            "symbol": ticker,
            "start": start_date,
            "end": end_date
        }

        try:
            # Ejecutamos la llamada HTTP a la API
            # response = requests.get(self.base_url, headers=self.headers, params=params)
            # response.raise_for_status()  # Detiene la ejecución si hay error (ej. 404 o 401)
            # raw_data = response.json()
            
            # -------------------------------------------------------------
            # SIMULACIÓN DE RESPUESTA (Mientras defines tu API real)
            # -------------------------------------------------------------
            raw_data = [
                {"date": "2024-01-02", "close": 2450.00, "volume": 1500000},
                {"date": "2024-01-03", "close": 2480.00, "volume": 1200000},
                {"date": "2024-01-04", "close": 2465.00, "volume": 800000}
            ]
            
            # Convertimos la respuesta JSON cruda en un DataFrame de Pandas
            df = pd.DataFrame(raw_data)
            
            # Renombramos las columnas para que coincidan EXACTAMENTE 
            # con las columnas que creamos en nuestra tabla MySQL
            df = df.rename(columns={
                "date": "trade_date",
                "close": "close_price",
                "volume": "volume"
            })
            
            df['ticker'] = ticker
            
            print(f"[{datetime.now().strftime('%H:%M:%S')}] Extracción exitosa: {len(df)} registros obtenidos.")
            return df
            
        except requests.exceptions.RequestException as e:
            print(f"Error de conexión al extraer {ticker}: {e}")
            return pd.DataFrame() # Retorna DataFrame vacío para no romper el proceso general