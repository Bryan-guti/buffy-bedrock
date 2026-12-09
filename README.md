# Buffy Bedrock

Version de **Buffy Ultra** para **Minecraft Bedrock** (1.21 y mas nuevo).

## Lee esto primero

Bedrock **no carga shaders como Java**. Bedrock usa otro motor grafico (RenderDragon),
y sus archivos de shader estan dentro del juego. Ningun paquete de texturas puede
cambiar sombras, reflejos ni olas como en Java.

Por eso este paquete no trae sombras ni olas nuevas. Trae lo que Bedrock si permite
cambiar con un paquete de recursos:

1. **Color del cielo** por bioma, mas azul y mas limpio (15 biomas).
2. **Color de la niebla** mas claro y del color del cielo.
3. **Color del agua** mas profundo, con niebla de agua azul oscuro.
4. **Sol nuevo**: disco suave con brillo, como en el paquete de Java.

Todo es un cambio de color y de una imagen. **No baja los FPS** y no usa mas memoria.
Funciona en telefono, consola y Windows.

## Instalacion

1. Descarga `Buffy-Bedrock.mcpack`.
2. Abre el archivo. Bedrock lo importa solo (doble toque o doble clic).
   Si no abre, cambia el nombre a `Buffy-Bedrock.zip` y pon la carpeta
   en `resource_packs`.
3. En el juego: Ajustes → Global Resources (o Recursos del mundo) → activa
   **Buffy Bedrock**.
4. Entra al mundo. Si el cielo no cambia, sal y vuelve a entrar: Bedrock
   guarda los colores al cargar el mundo.

## Que archivos toca

- `biomes_client.json`: color de cielo, niebla y agua por bioma.
- `textures/environment/sun.png`: el sol (lo crea el script).
- `pack_icon.png`: el icono del paquete (lo crea el script).

## Ajustes rapidos

- Mas azul en el cielo: en `biomes_client.json`, cambia `"sky_color"` de cada bioma.
- Niebla mas densa: en `biomes_client.json`, acerca `"fog_color"` al color del cielo.
- Agua mas oscura: cambia `"water_surface_color"` y `"water_fog_color"`.

## Si quieres el efecto completo en Bedrock

Solo hay dos caminos reales, y ninguno es un paquete de texturas:

- **Ray tracing (RTX) en Windows** con un paquete "deferred" oficial. Necesita
  una tarjeta RTX y el juego en modo RTX.
- **Clientes modificados** de Bedrock en Android o Windows, que parchean
  RenderDragon. No funcionan en consola ni en iPhone, y se rompen con cada
  actualizacion del juego.

Este repositorio no usa ninguno de los dos. Es un paquete de colores y texturas,
seguro y legal.

## Como se compila

```
python3 tools/make_pack.py
```

Ese comando crea las dos imagenes y `Buffy-Bedrock.mcpack` en la carpeta de arriba.
No necesita ninguna libreria extra: usa solo Python 3.
