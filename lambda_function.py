import json

from processing.new_data import get_reponse, get_data
from processing.clean_data import create_new_data

def lambda_handler(event, context):
    text = "Desde AWS!!!"

    raw_data = get_data()
    data = "Hola desde lambda"
    clean_data = create_new_data(data)

    # TODO implement
    return {
        'statusCode': 200,
        'data1': json.dumps(raw_data),
        "data2": json.dumps(clean_data)
    }
