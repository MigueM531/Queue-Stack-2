from clases_base import *


class Atraccion:
    def __init__(self, nombre, capacidad):
        self.nombre = nombre
        self.capacidad = capacidad
        self.visitantes = Stack()

    def agregar_visitante(self, visitante):
        self.visitantes.push(visitante)

    def procesar_turno(self):
        procesados = Queue()
        for _ in range(self.capacidad):
            if not self.visitantes.is_empty():
                procesados.enqueue(self.visitantes.pop())
        return procesados  

    def __str__(self):
        return f"{self.nombre}: {self.visitantes}"


class ParqueDiversiones:
    def __init__(self):
        self.atracciones = Queue()

        self.atracciones.enqueue(Atraccion("Montaña Rusa", 3))
        self.atracciones.enqueue(Atraccion("Carros Chocones", 2))
        self.atracciones.enqueue(Atraccion("Rueda de la Fortuna", 2))
        self.atracciones.enqueue(Atraccion("Casa del Terror", 2))

    def agregar_visitante(self, visitante):
        primera = self.atracciones.first()
        primera.agregar_visitante(visitante)

    def agregar_atraccion(self, nombre, capacidad):
        self.atracciones.enqueue(Atraccion(nombre, capacidad))

    def eliminar_atraccion(self, nombre):
        nueva_cola = Queue()
        visitantes_temp = Stack()
        while not self.atracciones.is_empty():
            atraccion = self.atracciones.dequeue()
            if atraccion.nombre == nombre:
                while not atraccion.visitantes.is_empty():
                    visitantes_temp.push(atraccion.visitantes.pop())
            else:
                nueva_cola.enqueue(atraccion)
    
        if not visitantes_temp and nueva_cola.is_empty():
            return
        siguiente = nueva_cola.first()
        while not visitantes_temp.is_empty():
            siguiente.visitantes.push(visitantes_temp.pop())
        self.atracciones = nueva_cola

    def ejecutar_turno(self):

        procesados_siguiente = Queue()
        nueva_cola = Queue()

        while not self.atracciones.is_empty():
            atraccion = self.atracciones.dequeue()

            while not procesados_siguiente.is_empty():
                atraccion.agregar_visitante(procesados_siguiente.dequeue())

            procesados = atraccion.procesar_turno()
            procesados_siguiente = procesados

            print(f"{atraccion.nombre} -> Procesados: {procesados}, "
                  f"En espera: {atraccion.visitantes}")

            nueva_cola.enqueue(atraccion)

        self.atracciones = nueva_cola


    def estado(self):

        colatemp = Queue()

        while not self.atracciones.is_empty():
            atraccion = self.atracciones.dequeue()
            print(atraccion)
            colatemp.enqueue(atraccion)

        while not colatemp.is_empty():
            self.atracciones.enqueue(colatemp.dequeue())

def prueba_escenario():
    print("🎢 INICIO DE SIMULACIÓN DEL PARQUE DE DIVERSIONES 🎢\n")

    parque = ParqueDiversiones()

    visitantes = ["A1", "N1", "A2", "N2", "A3", "A4", "N3"]
    for v in visitantes:
        parque.agregar_visitante(v)
    print("➡️ Visitantes iniciales agregados a la Montaña Rusa.\n")

    print("📋 Estado inicial del parque:")
    parque.estado()
    print("\n")

    turno = 1
    for _ in range(2):
        print(f"--- 🎯 TURNO {turno} ---")
        parque.ejecutar_turno()
        print("📊 Estado después del turno:")
        parque.estado()
        print("\n")
        turno += 1

    print("🆕 Se agrega una nueva atracción: 'Simulador 4D' (capacidad 2)\n")
    parque.agregar_atraccion("Simulador 4D", 2)
    print("📋 Estado del parque después de agregar la nueva atracción:")
    parque.estado()
    print("\n")

    print(f"--- 🎯 TURNO {turno} (con la nueva atracción) ---")
    parque.ejecutar_turno()
    parque.estado()
    print("\n")
    turno += 1

    print("⚠️ Se elimina la atracción 'Rueda de la Fortuna'.")
    print("   Los visitantes se trasladan a la siguiente atracción.\n")
    parque.eliminar_atraccion("Rueda de la Fortuna")
    print("📋 Estado del parque tras eliminar una atracción:")
    parque.estado()
    print("\n")

    while True:
        print(f"--- 🎯 TURNO {turno} ---")
        parque.ejecutar_turno()
        parque.estado()
        print()

        todas_vacias = True
        colatemp = Queue()
        while not parque.atracciones.is_empty():
            atr = parque.atracciones.dequeue()
            if not atr.visitantes.is_empty():
                todas_vacias = False
            colatemp.enqueue(atr)
        while not colatemp.is_empty():
            parque.atracciones.enqueue(colatemp.dequeue())

        if todas_vacias:
            print("✅ Todos los visitantes han salido del parque.\n")
            break

        turno += 1

    print("🎡 FIN DE LA SIMULACIÓN 🎡")

prueba_escenario()