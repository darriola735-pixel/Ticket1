OrderTotal=float(input("Ingrese el total de la orden:"))

is_premium = input("el usuario es premium?(si/no):")=="si"

if is_premium: 
    shippingcost = 0

elif OrderTotal > 20:
    shippingcost = 2
 
else: shippingcost = 0

print ("El costo de envio es",shippingcost)

