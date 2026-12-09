# Banco de vídeos listos para voz

_Creado: 2026-12-09 — Jorge (con el agente, chat https://claude.ai/code/session_019BG1dKZygMuME9B6Dijoxk)_

Pedido de Jorge: «créame 20 vídeos … y los dejes preparados para cuando se nos actualice ElevenLabs solo tengamos que poner la voz y subirlos» → ampliado a **50**.

Cada vídeo tiene: tema verificado con ≥ 2 fuentes, locución (130–145 palabras), `metadatos.json` (títulos, textos, comentario, etiquetas, texto de portada), arte con el estilo del vídeo largo, `gen_NN.py` con el montaje denso (32–44 planos) y hoja de fotogramas con **tiempos provisionales** revisada; `motor.calidad` provisional sin ❌. El `estado.md` de cada lote tiene el apartado «Cuando haya voz» con los comandos.

**Total: 50 vídeos · ≈39,391 caracteres de ElevenLabs** (plan starter: 40.000 al mes; se renueva el 15-12 → caben todos en un mes, sin margen para rehacer tomas si se suman los lotes diarios).

## Cuando haya créditos (por lote)
1. Desde el Mac: `voz.py --sin-contexto` (del vídeo largo) con `generadores/bloques.json` → `NN-locucion.mp3` + `NN-alineacion.json` (voz `op8soO9fvP07F3mjbJuB`, `eleven_v4`, 0.5/0.75).
2. `python3 lotes/<lote>/generadores/gen_NN.py DIR NN-locucion.mp3 NN-alineacion.json` → **mirar la hoja con la voz real** (`motor.render --hoja`) y retocar si hace falta.
3. `python3 -m motor.render DIR/episodio.json --salida DIR/out` → `motor.calidad --mp4` → `motor.portadas` (texto en `metadatos.json` → `portada` o en `estado.md`).
4. Al chat → «ok» → publicar (AGENTE §8), separados ≥ 1 h.

Avisos antes de publicar: **Voyager 1** (banco-e 01) dejó de mandar datos el 14-11-2026: comprobar el estado de la misión. **Sagrada Familia** (banco-m 03): comprobar la fecha de fin. Los avisos de «ritmo poco variado» y «pocos fondos» se recalculan con la voz.

| # | Lote y vídeo | Título | Tema | Caracteres | Calidad prov. | Generador | Hoja |
|---|---|---|---|---|---|---|---|
| 1 | `2026-12-04-tarde` 01 | El T. rex está más cerca de TI que del estegosaurio 🦖 | Ciencia | 764 | 95 | sí | sí |
| 2 | `2026-12-04-tarde` 02 | Una nube pesa como 100 elefantes ☁️🐘 | Ciencia | 784 | 91 | sí | sí |
| 3 | `2026-12-04-tarde` 03 | Nadie miraba la Mona Lisa… hasta que la robaron 🖼️ | Histórico | 772 | 100 | sí | sí |
| 4 | `2026-12-05-tarde` 01 | El agua de tu vaso es MÁS VIEJA que el Sol 💧☀️ | Espacio | 784 | 96 | sí | sí |
| 5 | `2026-12-05-tarde` 02 | Este cuervo RECUERDA tu cara 🐦‍⬛ (y te guarda rencor) | Ciencia | 868 | 96 | sí | sí |
| 6 | `2026-12-05-tarde` 03 | El hormigón romano se CURA solo 🏛️ | Histórico | 853 | 96 | sí | sí |
| 7 | `2026-12-07-tarde` 01 | El Everest NO es la cima más cercana al espacio 🏔️🌎 | Espacio | 765 | 96 | sí | sí |
| 8 | `2026-12-07-tarde` 02 | Esta abeja está dando DIRECCIONES 🐝🧭 | Ciencia | 795 | 96 | sí | sí |
| 9 | `2026-12-07-tarde` 03 | Antes del despertador te despertaba UNA PERSONA ⏰🪟 | Histórico | 816 | 96 | sí | sí |
| 10 | `2026-12-08-tarde` 01 | La Luna está ENCOGIENDO (y tiembla) 🌕📉 | Espacio | 791 | 91 | sí | sí |
| 11 | `2026-12-08-tarde` 02 | Este animal sobrevivió al ESPACIO sin traje 🐻💧🚀 | Ciencia | 809 | 91 | sí | sí |
| 12 | `2026-12-08-tarde` 03 | Una COMPUTADORA de hace 2.000 años en el fondo del mar ⚙️🌊 | Histórico | 773 | 95 | sí | sí |
| 13 | `2026-12-09-banco-a` 01 | Aquí dentro cabe la TIERRA (y se está encogiendo) 🪐🌀 | Espacio | 756 | 96 | sí | sí |
| 14 | `2026-12-09-banco-a` 02 | Su corazón late DOS veces por minuto 🐋❤️ | Ciencia | 784 | 91 | sí | sí |
| 15 | `2026-12-09-banco-a` 03 | La Gran Pirámide era BLANCA (y brillaba) 🔺✨ | Histórico | 822 | 96 | sí | sí |
| 16 | `2026-12-09-banco-b` 01 | Estas piedras se MUEVEN SOLAS 🪨❄️ | Misterio | 783 | 100 | sí | sí |
| 17 | `2026-12-09-banco-b` 02 | Esta naranja VERDE ya está madura 🍊💚 | Cotidiano | 812 | 95 | sí | sí |
| 18 | `2026-12-09-banco-b` 03 | ¿Cuánto ADELGAZA el Sol cada segundo? ☀️⚖️ | Espacio | 766 | 100 | sí | sí |
| 19 | `2026-12-09-banco-c` 01 | Tienes TANTAS bacterias como células 🦠🧬 | Ciencia | 743 | 100 | sí | sí |
| 20 | `2026-12-09-banco-c` 02 | Por qué se te DUERME el pie 🦶⚡ | Cotidiano | 782 | 100 | sí | sí |
| 21 | `2026-12-09-banco-d` 01 | Saturno tiene un HEXÁGONO (y nadie sabe por qué dura) 🪐⬡ | Espacio | 762 | 96 | sí | sí |
| 22 | `2026-12-09-banco-d` 02 | Esta pata vuelve a CRECER (y sin cicatriz) 🦎✨ | Ciencia | 737 | 95 | sí | sí |
| 23 | `2026-12-09-banco-d` 03 | NADIE sabe leer este libro 📜🔍 | Misterio | 850 | 100 | sí | sí |
| 24 | `2026-12-09-banco-e` 01 | Su señal tarda UN DÍA en llegar 🛰️📡 | Espacio | 786 | 96 | sí | sí |
| 25 | `2026-12-09-banco-e` 02 | Ese dolor NO es ácido láctico 💪🔥 | Cotidiano | 763 | 96 | sí | sí |
| 26 | `2026-12-09-banco-e` 03 | Soldados contra EMÚS: adivina quién ganó 🪶🏆 | Histórico | 814 | 91 | sí | sí |
| 27 | `2026-12-09-banco-f` 01 | El Sol es 400 veces MÁS GRANDE que la Luna… y encaja 🌑☀️ | Espacio | 775 | 91 | sí | sí |
| 28 | `2026-12-09-banco-f` 02 | Su corazón late 1.200 VECES por minuto 🐦❤️ | Ciencia | 801 | 91 | sí | sí |
| 29 | `2026-12-09-banco-f` 03 | El triángulo de las Bermudas: un misterio SIN misterio 🔺🚢 | Misterio | 790 | 100 | sí | sí |
| 30 | `2026-12-09-banco-g` 01 | Marte tiene una GRIETA de 4.000 km 🔴🪐 | Espacio | 726 | 100 | sí | sí |
| 31 | `2026-12-09-banco-g` 02 | ¿Estornudas al mirar al SOL? No eres raro ☀️🤧 | Cotidiano | 727 | 100 | sí | sí |
| 32 | `2026-12-09-banco-g` 03 | Solo se ven DESDE ARRIBA (y la IA encontró 303 más) ✈️🦜 | Histórico | 847 | 100 | sí | sí |
| 33 | `2026-12-09-banco-h` 01 | En la Luna hay BASURA (y es nuestra) 🌕🗑️ | Espacio | 811 | 96 | sí | sí |
| 34 | `2026-12-09-banco-h` 02 | Esta tortuga respira por la COLA 🐢💧 | Ciencia | 737 | 96 | sí | sí |
| 35 | `2026-12-09-banco-h` 03 | POV: recibes la señal «Wow!» 📡👽 | Misterio | 820 | 96 | sí | sí |
| 36 | `2026-12-09-banco-i` 01 | Te cae POLVO del espacio (5.200 toneladas al año) ☄️✨ | Espacio | 761 | 100 | sí | sí |
| 37 | `2026-12-09-banco-i` 02 | Ni los gemelos tienen las mismas HUELLAS 👆🧬 | Ciencia | 764 | 100 | sí | sí |
| 38 | `2026-12-09-banco-i` 03 | ¿De dónde salió esta PIEDRA de Stonehenge? 🪨❓ | Histórico | 746 | 95 | sí | sí |
| 39 | `2026-12-09-banco-j` 01 | Aquí LLUEVE METANO (y hay mares) 🪐🌧️ | Espacio | 776 | 96 | sí | sí |
| 40 | `2026-12-09-banco-j` 02 | El caracol tiene MILES de dientes 🐌🦷 | Ciencia | 762 | 96 | sí | sí |
| 41 | `2026-12-09-banco-j` 03 | Parecía un MONSTRUO. Era hielo. 🌊🧊 | Misterio | 793 | 96 | sí | sí |
| 42 | `2026-12-09-banco-k` 01 | El microondas nació de una CHOCOLATINA derretida 🍫📡 | Cotidiano | 784 | 100 | sí | sí |
| 43 | `2026-12-09-banco-k` 02 | El ornitorrinco BRILLA con luz ultravioleta 💚🔦 | Ciencia | 871 | 95 | sí | sí |
| 44 | `2026-12-09-banco-k` 03 | El PRIMER SELFIE de la historia es de 1839 📸⏳ | Histórico | 819 | 96 | sí | sí |
| 45 | `2026-12-09-banco-l` 01 | Por qué EXPLOTAN las palomitas 🍿💥 | Cotidiano | 752 | 96 | sí | sí |
| 46 | `2026-12-09-banco-l` 02 | Un elefante NO puede saltar 🐘🚫 | Ciencia | 841 | 96 | sí | sí |
| 47 | `2026-12-09-banco-l` 03 | Sube a este barco: NO hay nadie 🚢👻 | Misterio | 778 | 96 | sí | sí |
| 48 | `2026-12-09-banco-m` 01 | El kétchup se vendía como MEDICINA 🍅💊 | Histórico | 823 | 96 | sí | sí |
| 49 | `2026-12-09-banco-m` 02 | ¿7 AÑOS en tu estómago? Lo que pasa de verdad con el chicle 🍬 | Cotidiano | 747 | 91 | sí | sí |
| 50 | `2026-12-09-banco-m` 03 | 144 años de obras y AÚN no está terminada ⛪🏗️ | Histórico | 806 | 96 | sí | sí |
