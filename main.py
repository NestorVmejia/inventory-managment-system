from storage import inicializar_datos, cargar_datos, guardar_datos
ganacia_total=0

##########################################################
# funciones reutilizables
def validar_float(mensaje, permitir_cero=True):
    while True:
        try:
            valor=float(input(mensaje))
            if valor < 0:
                print("No se permiten numeros negativos")
                continue
            if not permitir_cero and valor == 0:
                print ("el valor debe ser mayor a 0")
                continue
            return valor
        except ValueError:
            print("debes ingresar un numero valido...")
            
def validar_int(mensaje, permitir_cero=True):
    while True:
        try:
            valor=int(input(mensaje))
            if valor < 0:
                print("No se permiten numeros negativos")
                continue
            if not permitir_cero and valor == 0:
                print ("el valor debe ser mayor a 0")
                continue
            return valor
        except ValueError:
            print("debes ingresar un numero valido...")
    

##########################################################
# funcion ver menu productos
def menu():
    print("1. Ver datos")
    print("2. Agregar producto")
    print("3. Vender producto")
    print("4. Ver ventas")
    print("5. Ver ganancias")
    print("6. Ver margen de producto")
    print("7. Salir")
    print("\n")

##########################################################
# funcion agregar productos    
def agregar_producto(datos):
    nombre=input("Nombre del producto: ").strip().lower()
    if not nombre:
        print ("El nombre no puede estar vacio")
        return
    if nombre in datos["productos"]:
        print("el nombre ya existe")
        return
    

    PrecioCompra = validar_float("Precio de compra: ")
    PrecioVenta  =  validar_float("precio de venta: ")
    
    if PrecioVenta<PrecioCompra:
        print("no puedes vender el producto debajo de lo que costo")
        return
    
    cantidad=validar_int("Stock surtido: ")
    
    datos["productos"][nombre]={
        "precio_compra" : PrecioCompra,
        "precio_venta" : PrecioVenta, 
        "cantidad" : cantidad
    }
    print("producto agregado correctamente!!!!") 

##########################################################
# funcion vender productos
def vender_producto(datos):
    nombre=input("Producto vendido: ").strip().lower()
    
    if nombre not in datos["productos"]:
        print("el producto no existe en el sistema...")
        return
    
    producto =datos["productos"][nombre]
    cantidad =validar_int("Cantidad a vender: ")
    
    if producto["cantidad"]<cantidad:
        print("no hay suficiente stock")
        return
    # restar stock
    producto["cantidad"]-= cantidad
    # calcular precios
    
    total_ventas = producto["precio_venta"] * cantidad
    costo_total = producto ["precio_compra"] *cantidad
    ganancia = total_ventas-costo_total
    #registrar venta
    venta = {
        "producto": nombre,
        "cantidad": cantidad,
        "precio_compra": producto["precio_compra"],
        "precio_venta": producto["precio_venta"],
        "total": total_ventas,
        "ganancia": ganancia
}

    datos["ventas"].append(venta)
    
    print ("✅venta realizada correctamente!!!")
    print(f"total: {total_ventas}")
    print(f"ganancia obtenida: {ganancia}")
    
###################################################### 
#función ver productos
def ver_productos(datos):
    productos = datos["productos"]
    if not productos:
        print ("no hay productos registrados, registra unooo!!!")
        return
    print ("\n ---- LISTA DE PRODUCTOS ----")
    for nombre, info in productos.items():
        print(f"producto: {nombre}")
        print(f"Inversión: ${info['precio_compra']}")
        print(f"Precio de venta: ${info['precio_venta']}")
        print(f"stock: {info['cantidad']}")
        print("-"*30)


###################################################### 
#función ver ventas
def ver_ventas(datos):
    ventas = datos["ventas"]
    if not ventas:
        print ("no hay ventas registradas en el sistema...")
        return
    print("\n--- HISTORIAL DE VENTAS! ---")
    for i, venta in enumerate(ventas,start=1):
        print (f"Venta #{i}")
        print (f"Producto: {venta['producto']}")
        print (f"Cantidad: {venta['cantidad']}")
        print (f"Inversión por unidad: ${venta['precio_compra']}")
        print (f"Precio de venta por unidad: ${venta['precio_venta']}")
        print (f"Total venta: ${venta['total']}")
        print (f"Ganancia: ${venta['ganancia']}")
        print("-"*30)

###################################################### 
#función calcular ganancias

def calcular_ganancias(datos):
    ventas = datos ["ventas"]
    if not ventas:
        print ("Ganancias no registradas")
        return
    total=0
    for venta in ventas:
        total+=venta["ganancia"]
    print(f"\n Ganancia total acumulada: ${total}")
###################################################### 
#función de margen de producto
def margen_producto(datos):
    ventas =datos["ventas"]
    
    if not ventas:
        print ("no hay ventas registradas")
        return
    resumen = {}
    
    for venta in ventas:
        nombre = venta["producto"]
        if nombre not in resumen:
            resumen[nombre] = {
                "ingreso": 0,
                "ganancia": 0
            }
        resumen[nombre]["ingreso"]+=venta["total"]
        resumen[nombre]["ganancia"]+=venta["ganancia"]
    
    print("\n --- Margen promedio por producto ---")
    for nombre, info in resumen.items():
        ingreso=info["ingreso"]
        ganancia = info["ganancia"]
        
        margen =(ganancia / ingreso)*100 if ingreso > 0 else 0 
        
        print(f"Producto: {nombre}")
        print(f"Ingreso total: {ingreso}")
        print(f"Ganancia: {ganancia}")
        print(f"Margen: {margen:.2f}%")
        
###################################################### 
#función principal  
def main():
    inicializar_datos()
    datos=cargar_datos()
    print("\n")
    print("sistema iniciado correctamente")
    print("\n |||___Inventario___|||")
    
    while True:
        print("\n")
        menu()
        
        opcion = input ("Elige una opción: ")
        if opcion == "1":
            ver_productos(datos)
        elif opcion == "2":
            agregar_producto(datos)
            guardar_datos(datos)
        elif opcion== "3":
            print("ventas: ")
            vender_producto(datos)
            guardar_datos(datos)
        elif opcion=="4":
            ver_ventas(datos)
        elif opcion=="5":
            calcular_ganancias(datos)
        elif opcion == "6":
            margen_producto(datos)
        elif opcion == "7":
            guardar_datos(datos)
            print("saliendo...")
            break

        else:
            print("opcion invalida, intente de nuevo")
        
    
if __name__ == "__main__":
    main()

