print("Programa para calcular el iva y 25% de productos")
p = int(input("¿Cuántos productos son? "))
while p > 0:
    v = float(input("Precio del producto: "))
    iv = v * 0.16
    vc = v * 0.25
    print(f"IVA: {iv}")
    print(f"25% del precio: {vc}")
    p = p - 1
print("Proceso finalizado.")