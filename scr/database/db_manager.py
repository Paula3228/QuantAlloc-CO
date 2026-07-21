import os
import pandas as pd
from sqlalchemy import create_engine
from sqlalchemy.exc import SQLAlchemyError
from dotenv import load_dotenv    #leer las credenciales de tu base de datos desde un archivo oculto llamado

# Cargamos las variables de entorno (credenciales seguras)
load_dotenv()

class DatabaseManager:
    """
    Gestor centralizado para la conexión y operaciones con MySQL.
    Garantiza que el motor cuantitativo se comunique de forma segura
    con la infraestructura de datos.
    """
    
    def __init__(self):
        # Obtenemos las credenciales desde un archivo oculto .env
        self.user = os.getenv("DB_USER", "root")
        self.password = os.getenv("DB_PASSWORD", "")
        self.host = os.getenv("DB_HOST", "localhost")
        self.port = os.getenv("DB_PORT", "3306")
        self.database = os.getenv("DB_NAME", "quantalloc_co")
        
        # Construimos la cadena de conexión estándar de SQLAlchemy
        self.connection_string = f"mysql+pymysql://{self.user}:{self.password}@{self.host}:{self.port}/{self.database}"
        self.engine = self._create_engine()

    def _create_engine(self):  #Control de tráfico,grupo de conexiones
        """Crea el motor de conexión de SQLAlchemy."""
        try:
            engine = create_engine(self.connection_string)
            return engine
        except SQLAlchemyError as e:
            print(f"Error crítico al conectar con la base de datos: {e}")
            raise

    def get_data_as_dataframe(self, query: str) -> pd.DataFrame:   #traductor de un texto SQL a pandas para seguir con la el EDA
        """
        Ejecuta una consulta SQL y retorna los resultados listos 
        para el motor cuantitativo (Pandas DataFrame).
        """
        try:
            # Pandas usa el engine de SQLAlchemy para traducir SQL a DataFrame
            df = pd.read_sql(query, con=self.engine)
            return df
        except Exception as e:
            print(f"Error ejecutando la consulta: {e}")
            return pd.DataFrame()

    def insert_dataframe(self, df: pd.DataFrame, table_name: str, if_exists: str = 'append'):  #mapea el DataFrame y lo inyecta limpiamente en la tabla de MySQL con datos ya limpios
        
        try:
            df.to_sql(name=table_name, con=self.engine, if_exists=if_exists, index=False)
            print(f"Datos insertados exitosamente en la tabla '{table_name}'.")
        except Exception as e:
            print(f"Error al insertar datos en {table_name}: {e}")