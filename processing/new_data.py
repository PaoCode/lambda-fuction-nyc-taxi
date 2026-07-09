import boto3 
import pandas as pd 
from io import BytesIO

s3 = boto3.client("s3")
bucket = "xideralaws-curso-paoesquivel2026"
key = "parquet/nyc_taxi_download.parquet"

def get_data():
    response = s3.get_object(Bucket=bucket, Key= key)
    df = pd.read_parquet(BytesIO(response["Body"].read()))
    # Convertir columna a datetime
    df["tpep_pickup_datetime"] = pd.to_datetime(df["tpep_pickup_datetime"], errors="coerce")
    # Calcular fecha mínima (último año)
    fecha_min = pd.Timestamp.now() - pd.DateOffset(years=1)
    # Filtrar solo registros recientes
    df = df[df["tpep_pickup_datetime"] >= fecha_min]
    return df

def get_reponse():
    response = "Hola mundo desde new data"
    return response