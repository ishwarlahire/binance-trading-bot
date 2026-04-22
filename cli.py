import argparse
from bot.logging_config import setup_logger
from bot.orders import place_order
from bot.validators import validate_side, validate_type, validate_qty

def main():
    setup_logger()
    p=argparse.ArgumentParser(description='Binance Futures Testnet Bot')
    p.add_argument('--symbol', required=True)
    p.add_argument('--side', required=True)
    p.add_argument('--type', required=True)
    p.add_argument('--quantity', required=True)
    p.add_argument('--price')
    a=p.parse_args()
    try:
        symbol=a.symbol.upper()
        side=validate_side(a.side)
        order_type=validate_type(a.type)
        qty=validate_qty(a.quantity)
        price=float(a.price) if a.price else None
        if order_type=='LIMIT' and price is None:
            raise ValueError('price is required for LIMIT order')

        print('Order Request Summary')
        print('Symbol:',symbol)
        print('Side:',side)
        print('Type:',order_type)
        print('Quantity:',qty)
        if price is not None:
            print('Price:',price)

        r=place_order(symbol,side,order_type,qty,price)
        print('Order Placed Successfully')
        print('orderId:', r.get('orderId'))
        print('status:', r.get('status'))
        print('executedQty:', r.get('executedQty'))
        print('avgPrice:', r.get('avgPrice','N/A'))
    except Exception as e:
        print('Failed:', e)

if __name__=='__main__':
    main()
