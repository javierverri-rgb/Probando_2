def verificar_energia(consumo_gpu, fuente_watts):
    if fuente_watts < (consumo_gpu + 200): # Margen de seguridad
        return "⚠️ Fuente insuficiente. Necesitas una más potente."
    else:
        return "✅ Energía suficiente."

# Llamada a la función
resultado = verificar_energia(300, 750)
print(resultado)