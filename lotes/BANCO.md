# Banco de vídeos listos para voz

_Creado: 2026-12-09 — Jorge (con el agente, chat https://claude.ai/code/session_019BG1dKZygMuME9B6Dijoxk)_

Pedido de Jorge: «créame 20 vídeos … y los dejes preparados para cuando se nos actualice ElevenLabs solo tengamos que poner la voz y subirlos» → ampliado a **50** (09-12) y **otros 50** el 10-12 («no sabemos si estaremos preparados para los 30 días»).

Cada vídeo tiene: tema verificado con ≥ 2 fuentes, locución (130–145 palabras), `metadatos.json` (títulos, textos, comentario, etiquetas, texto de portada), arte con el estilo del vídeo largo, `gen_NN.py` con el montaje denso (32–44 planos) y hoja de fotogramas con **tiempos provisionales** revisada; `motor.calidad` provisional sin ❌. El `estado.md` de cada lote tiene el apartado «Cuando haya voz» con los comandos.

**Total: 100 vídeos · ≈77.739 caracteres de ElevenLabs** (plan starter: 40.000 al mes → unos 1.9 meses de voz).

## Usados (con voz)
Desde el 2026-12-17 cada turno pone voz a los 3 siguientes de la tabla (DECISIONS «Cada turno pone voz al banco»).
- #1–3 `2026-12-04-tarde` 01–03 → publicados el 17-12 (YouTube 7kNVLpZ50pk, z98ZuTpsULw, dB49ElT6Jew; TikTok).
- #4–6 `2026-12-05-tarde` 01–03 → con voz el 17-12 (tarea de las 20:00 del 16-12), en revisión en https://claude.ai/code/session_019BG1dKdainJ9fdjRty6s15.
- #7–9 `2026-12-07-tarde` 01–03 → lote del turno **2026-12-17-tarde** (Agente 20:00 (Jorge)), en revisión en https://claude.ai/code/session_019BG1dL4mHc8AnGnbD2SaAu.
- #10–12 `2026-12-08-tarde` 01–03 → lote del turno **2026-12-25-tarde** (Agente 20:00 (Jorge)), en revisión en https://claude.ai/code/session_019BG1dFmMgdrLHLWTAsMv4k.
- #13–15 `2026-12-09-banco-a` 01–03 → lote del turno **2026-12-27-tarde** (Agente 20:00 (Jorge)), en revisión en https://claude.ai/code/session_019BG1dH7kZ1LJMRTt4VtvdP.

- #16–18 `2026-12-09-banco-b` 01–03 → lote del turno **2026-12-28-tarde** (Agente 20:00 (Jorge)), en revisión en https://claude.ai/code/session_019BG1dJWV3pcUM3LeZY41ws.

- #19–21 `2026-12-09-banco-c` 01–02 y `2026-12-09-banco-d` 01 → lote del turno **2026-12-29-tarde** (Agente 20:00 (Jorge)), en revisión en https://claude.ai/code/session_019BG1dKUr6ykfHq4XMT9H4Y. 

- #22–24 `2026-12-09-banco-d` 02–03 y `2026-12-09-banco-e` 01 → lote del turno **2027-01-01-tarde** (Agente 20:00 (Jorge)), en revisión en https://claude.ai/code/session_019BG1dFaN8r2W87doH3cSSw (el lote 2026-12-30-tarde se quedó sin Mac). **Siguientes: #25–27 (`2026-12-09-banco-e` 02–03 y `2026-12-09-banco-f` 01).**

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
| 51 | `2026-12-10-banco-a` 01 | Hay HIELO en la Luna (y lo encontraron estrellando un cohete) 🌙🧊 | Espacio | 778 | 100 | sí | sí |
| 52 | `2026-12-10-banco-a` 02 | La nutria marina tiene un BOLSILLO secreto 🦦🪨 | Ciencia | 764 | 100 | sí | sí |
| 53 | `2026-12-10-banco-a` 03 | ¿Qué sujeta estas piedras? NADA 🏔️🧱 | Histórico | 815 | 96 | sí | sí |
| 54 | `2026-12-10-banco-b` 01 | La Estación Espacial está CAYENDO ahora mismo 🛰️⬇️ | Espacio | 803 | 100 | sí | sí |
| 55 | `2026-12-10-banco-b` 02 | Baja del árbol UNA vez por semana 🦥🌿 | Ciencia | 729 | 100 | sí | sí |
| 56 | `2026-12-10-banco-b` 03 | NO lo has vivido antes (aunque lo parezca) 🧠🔁 | Cotidiano | 792 | 100 | sí | sí |
| 57 | `2026-12-10-banco-c` 01 | Esta estrella parpadea… y ese planeta NO ✨🪐 | Espacio | 818 | 96 | sí | sí |
| 58 | `2026-12-10-banco-c` 02 | La jirafa tiene los MISMOS huesos en el cuello que tú 🦒 | Ciencia | 755 | 96 | sí | sí |
| 59 | `2026-12-10-banco-c` 03 | Big Ben NO es la torre 🔔🕰️ | Histórico | 772 | 91 | sí | sí |
| 60 | `2026-12-10-banco-d` 01 | Hay HIELO en Mercurio (el más cercano al Sol) 🪐🧊 | Espacio | 783 | 95 | sí | sí |
| 61 | `2026-12-10-banco-d` 02 | Los delfines duermen con MEDIO cerebro 🐬😴 | Ciencia | 764 | 100 | sí | sí |
| 62 | `2026-12-10-banco-d` 03 | POV: llegas a un río ROJO 🌈🏞️ | Misterio | 747 | 100 | sí | sí |
| 63 | `2026-12-10-banco-e` 01 | Nada es tan REDONDO como el Sol ☀️⚪ | Espacio | 762 | 100 | sí | sí |
| 64 | `2026-12-10-banco-e` 02 | Su corazón está en la CABEZA 🦐❤️ | Ciencia | 738 | 100 | sí | sí |
| 65 | `2026-12-10-banco-e` 03 | ¿Sabes qué significa OK? 🤔 (nació de una broma) | Histórico | 789 | 100 | sí | sí |
| 66 | `2026-12-10-banco-f` 01 | Marte está OXIDADO (y su cielo es color caramelo) 🔴🚀 | Espacio | 714 | 100 | sí | sí |
| 67 | `2026-12-10-banco-f` 02 | Hay 20.000.000.000.000.000 HORMIGAS 🐜🌍 | Ciencia | 755 | 100 | sí | sí |
| 68 | `2026-12-10-banco-f` 03 | Pon la LENGUA arriba (adiós al dolor del helado) 🍦🧠 | Cotidiano | 718 | 100 | sí | sí |
| 69 | `2026-12-10-banco-g` 01 | Plutón tiene un CORAZÓN de hielo 🩵🪐 | Espacio | 786 | 95 | sí | sí |
| 70 | `2026-12-10-banco-g` 02 | Tu perro NO ve en blanco y negro 🐶🎨 | Ciencia | 727 | 95 | sí | sí |
| 71 | `2026-12-10-banco-g` 03 | La Estatua de la Libertad era color COBRE 🗽🟠 | Histórico | 753 | 95 | sí | sí |
| 72 | `2026-12-10-banco-h` 01 | La cola del cometa va DELANTE ☄️☀️ | Espacio | 731 | 100 | sí | sí |
| 73 | `2026-12-10-banco-h` 02 | Este PAPÁ da a luz 🐴🌊 | Ciencia | 742 | 100 | sí | sí |
| 74 | `2026-12-10-banco-h` 03 | El lugar con MÁS RAYOS del mundo ⚡🌩️ | Misterio | 784 | 100 | sí | sí |
| 75 | `2026-12-10-banco-i` 01 | ¿Más ESTRELLAS que granos de arena? 🌌🏖️ | Espacio | 778 | 100 | sí | sí |
| 76 | `2026-12-10-banco-i` 02 | El búho NO puede mover los ojos 🦉👀 | Ciencia | 777 | 100 | sí | sí |
| 77 | `2026-12-10-banco-i` 03 | ¿Un ESCÁNDALO por un tenedor? 🍴😱 | Histórico | 764 | 100 | sí | sí |
| 78 | `2026-12-10-banco-j` 01 | Los «mares» de la Luna son de LAVA 🌕🌋 | Espacio | 782 | 95 | sí | sí |
| 79 | `2026-12-10-banco-j` 02 | Esta medusa puede REJUVENECER 🪼♾️ | Ciencia | 785 | 95 | sí | sí |
| 80 | `2026-12-10-banco-j` 03 | Estos pinos NO están rotos 🌲❓ | Misterio | 765 | 100 | sí | sí |
| 81 | `2026-12-10-banco-k` 01 | Tu cerebro gasta una QUINTA parte de tu energía 🧠⚡ | Cotidiano | 734 | 100 | sí | sí |
| 82 | `2026-12-10-banco-k` 02 | Esta rana se CONGELA… y en primavera revive 🐸🧊 | Ciencia | 777 | 100 | sí | sí |
| 83 | `2026-12-10-banco-k` 03 | Las zanahorias eran MORADAS (y amarillas) 🥕💜 | Histórico | 784 | 100 | sí | sí |
| 84 | `2026-12-10-banco-l` 01 | Tus dedos NO tienen músculos (los mueve tu antebrazo) 🖐️💪 | Cotidiano | 805 | 100 | sí | sí |
| 85 | `2026-12-10-banco-l` 02 | Los mosquitos te ELIGEN por tu olor 🦟👃 | Ciencia | 781 | 100 | sí | sí |
| 86 | `2026-12-10-banco-l` 03 | POV: eres la cafetera de la PRIMERA webcam ☕📷 | Histórico | 798 | 100 | sí | sí |
| 87 | `2026-12-10-banco-m` 01 | Tu estómago tiene ÁCIDO… y no se digiere 🫃🧪 | Cotidiano | 780 | 100 | sí | sí |
| 88 | `2026-12-10-banco-m` 02 | Por qué te RUGE la barriga (no siempre es hambre) 🫃🔊 | Cotidiano | 740 | 100 | sí | sí |
| 89 | `2026-12-10-banco-m` 03 | Adivina dónde hay MÁS pirámides (no es Egipto) 🔺🏜️ | Histórico | 772 | 100 | sí | sí |
| 90 | `2026-12-10-banco-n` 01 | Ese ROJO de las fotos es tu sangre 📸🩸 | Cotidiano | 728 | 100 | sí | sí |
| 91 | `2026-12-10-banco-n` 02 | El mapa de los sabores de la lengua es FALSO 👅❌ | Ciencia | 721 | 100 | sí | sí |
| 92 | `2026-12-10-banco-n` 03 | «Aquí hay dragones» casi NO sale en los mapas antiguos 🐉🗺️ | Histórico | 798 | 100 | sí | sí |
| 93 | `2026-12-10-banco-o` 01 | Tiritar te CALIENTA (tu cuerpo fabrica calor) 🥶🔥 | Cotidiano | 805 | 100 | sí | sí |
| 94 | `2026-12-10-banco-o` 02 | Las canas NACEN blancas (no se vuelven) 👩‍🦳🧬 | Cotidiano | 804 | 100 | sí | sí |
| 95 | `2026-12-10-banco-o` 03 | Se bebían el DINERO: el chocolate era bebida (y moneda) 🍫🪙 | Histórico | 765 | 100 | sí | sí |
| 96 | `2026-12-10-banco-p` 01 | Tus uñas hacen una CARRERA (y las de los pies pierden) 💅🦶 | Cotidiano | 692 | 100 | sí | sí |
| 97 | `2026-12-10-banco-p` 02 | El agua con gas DUELE (y no es por las burbujas) 🫧⚡ | Cotidiano | 775 | 100 | sí | sí |
| 98 | `2026-12-10-banco-p` 03 | Iba a arder unas SEMANAS… y ardió durante décadas 🔥🕳️ | Misterio | 799 | 100 | sí | sí |
| 99 | `2026-12-10-banco-q` 01 | Millones de círculos que NADIE sabe explicar 🌾🔍 | Misterio | 760 | 100 | sí | sí |
| 100 | `2026-12-10-banco-q` 02 | ¿Dónde termina el cielo? En Bolivia NO se sabe 🪞☁️ | Misterio | 760 | 100 | sí | sí |
