def get_weather(location):
    return {"temperature": "15C", "condition": "Cloudy"}

def get_exchange_rate(amount, _from, to, rate):
    try:
        calculated_amount = float(amount) * float(rate)
        return {
            "amount": amount,
            "from": _from,
            "to": to,
            "rate_used": rate,
            "converted_amount": f"{calculated_amount:.2f}",
            "status": "success"
        }
    except Exception as e:
        return {"status": "error", "message": str(e)}