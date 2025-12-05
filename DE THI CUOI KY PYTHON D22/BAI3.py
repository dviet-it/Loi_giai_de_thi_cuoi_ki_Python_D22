foreign_currency = {
    "USD" : {"mua_vao" : 25720,    "ban_ra" : 26110}, 
    "EUR" : {"mua_vao" : 28298.07, "ban_ra" : 29848.73},
    "JPY" : {"mua_vao" : 172.35,   "ban_ra" : 183.30}
}

def buy_fc(fc, amount):
    return float(foreign_currency[fc]["ban_ra"] * amount)
    
fc = input()
amount = float(input())

print(buy_fc(fc, amount))