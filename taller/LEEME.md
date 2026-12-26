# Taller de Pulpiñata
- `bash prepara.sh` instala voces y letra. `voz.py` = guion, voces, efectos y música. `dib.py` = personaje, fondos y letreros.
- Cada episodio es un `epNN_tema.py` con `guion()` y `cuadro(c,t)`. Se corre: `python3 epNN_tema.py voz`, luego `hoja` (vista previa en PNG), luego `video` (sale en `../videos`).
- Voces: `n` narradora, `p` Pulpiñata, `e` inglés, `a` animales. La consola muestra lo que un lector automático entendió: las palabras en inglés deben salir bien antes de publicar.

## Reglas
- Cada episodio lleva historia, chiste y final propios. No repetir plantilla cambiando palabras.
- **15 a 25 segundos**, vertical, 3 a 6 palabras en inglés. (24 dic 2026: en YouTube, los 10 videos más vistos de 'partes de la cara' duran 13 a 22 s casi todos; el de 52 M dura 22 s.)
- El problema se ve en el primer segundo. Una palabra nueva cada 3 o 4 s, dicha 2 veces a ritmo (120 bpm). El final conecta con el inicio.
- Título que sea una pregunta y diga el tema ("¿De qué color es la hoja?" de Pepo el Capibara: 1.3 M; canales casi iguales sin gancho: 1 a 26 vistas).
- Más de un minuto solo cuando TikTok ya pueda pagar (10,000 seguidores).
- Antes de publicar: `python3 oye.py NN-tema` debe dar 0 alertas. Una palabra suelta corta se puede oír mal ("dog"): usar "a dog", "so big".
- `canta()` cambia las notas pero deforma las palabras: no usarla para vocabulario.
- Siempre marcado como contenido para niños.

## Ajustes del 26 dic 2026 (con numeros reales)
TikTok, porcentaje que lo termina: 17 s = 24 %, 20 s = 12 %, 24 s = 5 %, 55 s = 3 %. YouTube: 34 vistas en 4 videos, 0 suscriptores. Son pocos datos: volver a medir y corregir esto.
- **Durar 14 a 18 segundos** (antes 15 a 25). 3 o 4 palabras en ingles, no 6.
- El primer cambio fuerte pasa antes de 2 s. Lo que mejor retiene es un problema que le pasa a Pulpiñata (perdio la cara, los colores); adivinar retuvo menos.
- **Cierre de 2 a 3 s que invita, y que sea parte del chiste** de ese episodio, distinto cada vez (en el 5, el ultimo boton es SUSCRIBETE). Nada de "dale like y suscribete" pegado al final. Dos versiones: YouTube dice "Suscribete" y TikTok dice "Siguenos" (variable RED=tiktok, ver ep05b_boton_corto.py).
- No prometer premios ni presionar a los niños por un like o una suscripcion. En la descripcion se le habla a los papas.
- Descripcion: primera linea util para papas y luego "Suscribete para aprender ingles jugando". Maximo 3 hashtags.
- Mirar en cada ciclo: porcentaje que lo termina, suscriptores y seguidores ganados. Si el cierre baja mucho la retencion, acortarlo.

## Episodios
1. Colores (estornuda y pierde sus colores)
2. Números 1 a 6 (cosquillas y dulces)
3. Cara: eye, nose, mouth (se le cae la cara)
4. Animales: cat, dog, cow, duck, baby (quién está en la caja)
5. Contrarios: big, small, up, fast (el botón; se publica la version corta 05b)
