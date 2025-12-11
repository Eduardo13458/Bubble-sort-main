import random

class Order:
    # Contadores estáticos (variables de clase)
    SwapCount = 0
    ComparisonCount = 0

    @staticmethod
    def ResetCounts():
        """Reinicia los contadores a 0."""
        Order.SwapCount = 0
        Order.ComparisonCount = 0

    @staticmethod
    def Exchange(array, index1, index2):
        """Helper para intercambiar elementos y contar el swap."""
        if index1 == index2:
            return
        # Intercambio estilo Python (tuple unpacking)
        array[index1], array[index2] = array[index2], array[index1]
        Order.SwapCount += 1
    # ==========================================
    #  BUBBLE SORT (Burbuja)
    # ==========================================
    @staticmethod
    def BubbleSort(array):
        n = len(array)
        # range(n-1) equivale a for(int i=0; i < n-1; i++)
        for i in range(n - 1):
            swapped = False
            
            for j in range(n - i - 1):
                Order.ComparisonCount += 1
                if array[j] > array[j + 1]:
                    Order.Exchange(array, j, j + 1)
                    swapped = True
            
            if not swapped:
                break

    # ==========================================
    #  COCKTAIL SORT (Burbuja Bidireccional)
    # ==========================================
    @staticmethod
    def CocktailSort(array):
        swapped = True
        start = 0
        end = len(array)

        while swapped:
            swapped = False

            # --- IDA (Izquierda -> Derecha) ---
            for i in range(start, end - 1):
                Order.ComparisonCount += 1
                if array[i] > array[i + 1]:
                    Order.Exchange(array, i, i + 1)
                    swapped = True

            if not swapped:
                break

            swapped = False
            end = end - 1 # Protegemos el final

            # --- VUELTA (Derecha -> Izquierda) ---
            # range(inicio, fin, paso) -> paso -1 para ir hacia atrás
            for i in range(end - 2, start - 1, -1):
                Order.ComparisonCount += 1
                if array[i] > array[i + 1]:
                    Order.Exchange(array, i, i + 1)
                    swapped = True

            start = start + 1 # Protegemos el inicio

# ==========================================
#  EJEMPLO DE USO (Testing)
# ==========================================
if __name__ == "__main__":
    # Generar una lista de prueba
    size = 10
    original_list = [random.randint(1, 100) for _ in range(size)]
    
    print(f"Lista original: {original_list}")
    print("-" * 40)

    # 1. Probar Bubble Sort
    lista_bubble = original_list.copy() # Copia para no perder la original
    Order.ResetCounts()
    Order.BubbleSort(lista_bubble)
    print(f"Bubble Sort:   {lista_bubble}")
    print(f"Stats -> Swaps: {Order.SwapCount}, Comparaciones: {Order.ComparisonCount}")
    print("-" * 40)

    # 2. Probar Cocktail Sort
    lista_cocktail = original_list.copy()
    Order.ResetCounts()
    Order.CocktailSort(lista_cocktail)
    print(f"Cocktail Sort: {lista_cocktail}")
    print(f"Stats -> Swaps: {Order.SwapCount}, Comparaciones: {Order.ComparisonCount}")