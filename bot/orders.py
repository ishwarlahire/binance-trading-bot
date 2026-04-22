import logging
from bot.client import get_client

def place_order(symbol, side, order_type, quantity, price=None):
    client=get_client()
    params={'symbol':symbol.upper(),'side':side,'type':order_type,'quantity':quantity}
    if order_type=='LIMIT':
        params['price']=price
        params['timeInForce']='GTC'
    logging.info(f'Order Request: {params}')
    try:
        res=client.futures_create_order(**params)
        logging.info(f'Order Response: {res}')
        return res
    except Exception as e:
        logging.error(str(e))
        raise
