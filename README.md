# ORDASIN VI

A full-screen launcher for PC games. **[Español abajo](#español)**

![Video](img/video.webp)

[▶ Watch it with sound](https://github.com/user-attachments/assets/fa1be63d-a233-4b67-918c-59e565603d73)

## [⬇ Download the ZIP](https://github.com/ordasin/ordasin-vi/raw/descargas/ORDASIN-VI-launcher.zip)

**It does not include the game, larp or any mods.** You need them already working: this only opens them.

## Does it slow the game down?

**No: the launcher closes when the game opens.** While you play it uses no RAM and no graphics card. Only a tiny script stays waiting for the game to close, and then it opens the launcher again (you can turn that off in Settings).

With the menu open it does use some RAM and graphics card, because the background is drawn live. If that bothers you, turn off **Settings > Effects** or **Settings > Realistic background**.

## What it does

- **Universal:** made to work with any fork or port. It recognises the game whatever its program is called
- **Your pictures and your music:** [how to add them](#use-your-own-pictures-and-music)
- **My games:** up to 5 games or versions, each with its own cover
- **Realistic background:** sea, clouds, city and palm trees drawn live by your graphics card, by day, at sunset, at night or in a storm, with gulls, boats and glass panels
- **Mods:** turn them on and off, and save groups to switch in one go. Nothing is deleted
- **Install mods:** drop an `.asi`, a `.zip` or a folder on the window
- **Find the faulty mod:** when the game crashes and you don't know why, it narrows it down in a few sessions
- **FPS with and without mods:** see what each mod costs you
- **Servers:** the public servers of [AmericasM](https://americasm.tech), a separate multiplayer program. Pick one and AmericasM opens and joins it. The list is only asked for when you open the page
- **Free up RAM:** closes only the programs you select. Discord is left alone
- **Shader loading bar:** percentage and time left, if your larp version reports it
- **Sessions:** time played, and real FPS read from the log larp leaves in the game folder
- **12 trophies** for playing
- **Crash help:** tells you why the game closed when it can, points at the mods you added since it last went well, and copies a report to ask for help
- **Warnings** before you play if you are low on RAM or disk space, or if the graphics driver changed
- Xbox, PS5 and PS4 controllers, keyboard and mouse
- English, Spanish, Portuguese, French, German and Italian

| | |
|---|---|
| ![Menu](img/menu.png) | ![Storm](img/storm.png) |
| ![My games](img/games.png) | ![Night](img/night.png) |
| ![Settings, by day](img/day.png) | ![PlayStation buttons](img/playstation.png) |
| ![Mods](img/mods.png) | ![Drop to install](img/drop.png) |
| ![Crash help](img/crash.png) | ![Finding the faulty mod](img/search.png) |
| ![FPS with and without mods](img/fps.png) | ![Trophies](img/trophies.png) |
| ![Loading shaders](img/loading.png) | ![Servers](img/servers.png) |

## How it works

1. You press **PLAY**. If you are low on RAM or disk space, it warns you first.
2. It opens the same file you always use to start the game. It does not change the game or larp.
3. It shows the loading screen until the game window appears. If your larp version reports the shaders, it waits until they are ready.
4. The launcher closes, and you play as usual.
5. When you close the game, the launcher comes back with the time played and your FPS. If the game crashed, it tries to tell you why.

- **Mods:** it looks for the `mods` folder of your game. To turn a mod off it adds `.apagado` to its name, and removes it to turn it on again.
- **FPS:** it reads them from the log larp writes. It does not hook into the game.
- **Servers:** it reads the public list from `americasm.tech` and opens AmericasM with the server you choose. If you don't have AmericasM, it opens its download page in your browser: the launcher downloads and installs nothing. AmericasM uses its own game settings, not the ones of your games here.
- **Your data:** settings, sessions and trophies are text files in the launcher's own folder.

## What's new in 1.5.2

**Fixed**
- With XeSS frame generation, a 5-second stretch was left out of the FPS and stutter count if even one frame had no data, so some stutters were missing. Now it counts when most of its frames are gameplay. Loading is still left out
- Sessions already saved keep their old numbers

## What's new in 1.5.1

**Fixed**
- The intro said "Pulsa cualquier botón para saltar" in Spanish in every language. Now it is translated

## What's new in 1.5

**New: storm and living background**
- **Storm:** a fifth mood, with lightning, rain, drops on the glass and thunder. With colours following the time of day, it shows up by itself one night in three
- **The city is alive:** gulls, boats, a plane, shooting stars, neon beams and floating lights
- **More movement:** the camera moves closer when you enter a menu, sparks on **PLAY** and a sweep between screens
- **New opening intro,** with its own sound
- **Effects: Yes / No** switch in Settings, to remove all those animations. They also turn themselves off if your PC struggles

**New: My games with covers**
- Each game has a cover with its name, sessions, time played and FPS. The launcher draws it by itself, or you can use your own picture

**New: PS5 and PS4 controllers**
- DualSense, DualSense Edge and DualShock 4, by cable or Bluetooth, with nothing to install
- The launcher shows ✕ ○ □ △ by itself when you use one, and goes back to A B X Y with an Xbox controller

**New: music**
- New main song, "Marea lunar", and two more to choose from: "Costa de neón" and "Original del menú". All made for this launcher

**Fixed**
- The text under the title is now "Your games on your PC"
- The mouse wheel did nothing in My games. Now it moves through the list
- My games is also moved with left and right

**Tested**
- 148 automatic checks and several launches with a test program. On an RX 6600 the menu runs at 67 to 99 FPS at 1080p
- **PlayStation controllers have not been tested on a real one yet,** and they do not vibrate. If yours fails, please open an Issue and say which one it is and whether it uses cable or Bluetooth
- Not tested on a slow PC. If the background gives you trouble, turn off **Effects** first, and then **Realistic background**

**How to use what's new**
- **Storm:** Settings > Colours, left or right until **Storm**. Thunder follows the **Menu sounds** volume
- **Effects:** Settings > Effects, the last row
- **Songs:** Settings > Song, left or right
- **Covers:** in My games, press **F** (**X** on Xbox, **□** on PlayStation) to use your own picture. Press it again to go back to the automatic one
- **PS5 or PS4 controller:** connect it to Windows by cable or Bluetooth and open the launcher. **✕** accept, **○** back, **□** mute, **△** remove from the list. It is only for the launcher: inside the game it depends on your version

## What's new in 1.4

**New: realistic look**
- The sea, sky and city are now drawn live by your graphics card: moving waves, clouds with volume, the moon, and city lights reflected in the water
- Four moods: day, sunset, night and neon. It can follow the time of day
- Glass panels that blur the background behind them, and a glint that runs around the selected button
- The view moves slightly with the menu and the mouse, and the palm trees sway in the wind
- On slower PCs it lowers its own quality and, if that is not enough, goes back to the old background

**New: mods**
- **Drop to install:** drop an `.asi`, a `.zip` or a folder on the window, or press **F** in Mods. If you already had that mod, the old one is kept in `mods-anteriores` and your settings are not touched
- **Find fault:** turns on half of your mods, you play, you say whether it crashed, and it repeats until one is left. Then it turns that one off and leaves the others as they were
- **A clue after a crash:** lists the mods you added or changed since the last session that went well, with a button to turn them off. It is a clue, not proof
- **FPS with and without mods:** compares sessions where everything else was the same. It needs at least 2 sessions and 10 minutes on each side, and larp has to leave its log

**Fixed**
- The buttons under the mod list now move with left and right, and the ones on the crash screen in all four directions
- Some `.bat` files made it read the wrong program name
- Very short sessions said "This game does not report its FPS". Now they say they were too short to measure

**Tested**
- Played for real on one PC (RX 6600, 1440p) with one larp build: opens the game, steps aside, comes back and shows the right FPS
- Not tested on a slow PC. If the background gives you trouble, turn it off in Settings and please open an Issue

## What's new in 1.3

**New**
- Works with more ports: it recognises the game even if its program is not called `larp.exe`
- Looks for mods, FPS logs and crash logs in the folders other ports use

**Fixed**
- The launcher could come back too early with ports that use another program name
- A mods folder chosen by hand was shared by all your games. Now each game keeps its own

## What's new in 1.2

**New**
- Shader loading bar, with percentage and time left, if your larp version reports it
- The crash report includes the end of the game log

**Fixed**
- Sessions showed no FPS unless larp wrote them with XeSS. Now they are read from the original larp log too
- The launcher stepped aside while shaders were still loading. Now it waits until they are ready, if your larp version reports it

## How to use

1. [**Download the ZIP**](https://github.com/ordasin/ordasin-vi/raw/descargas/ORDASIN-VI-launcher.zip) and unzip it anywhere except Program Files.
2. Open `ORDASIN VI.exe`, press **PLAY** and choose the file you open your game with (.exe, .bat, .cmd or .ps1).
3. Press **PLAY** again.

## Use your own pictures and music

**Your pictures as the background**
1. Open the launcher folder and put your pictures in `fondos` (.jpg or .png). 1920x1080 or larger looks best.
2. Close the launcher and open it again. They change by themselves every few seconds; it uses the 30 newest.

Your pictures are shown instead of the realistic background. To get it back, take them out of `fondos`.

**Your music**
1. Put your songs in the `musica` folder (.mp3, .wav, .m4a or .wma).
2. Close the launcher and open it again.
3. Go to **Settings > Song** and pick one with left and right. The volume is just above, and **M** mutes it (**X** on an Xbox controller, **□** on a PlayStation one).

**A picture for each game**
1. Go to **My games** and move to the game.
2. Press **F** (**X** on Xbox, **□** on PlayStation) and choose the picture. The launcher keeps its own copy. Press it again to remove it.

**Colours**

In **Settings > Colours**: day, sunset, night, neon and storm, or let them change with the time of day. They change the realistic background too.

## Good to know

- The .exe is not signed, so Windows may warn you the first time.
- It saves everything in its own folder. It only connects to the internet if you open **Servers**, to read the list from `americasm.tech`. It sends nothing about you or your games, but that site sees your IP address, like any website.
- Only install mods from sites you trust: the launcher copies them, it cannot tell whether they are safe.
- To remove it, turn off "Open when the PC starts" in Settings if you used it, and delete the folder.

## Build it yourself

Run `fuente/compilar.cmd`. It uses the C# compiler that ships with Windows; there is nothing to install. The background is in `fuente/realista`: `mar.hlsl` is the sea and the sky, `piezas.py` creates the city, the palm trees and the waves, and `cancion.py`, `cancion2.py` and `sonidos.py` create the music and the sounds. No photos or game files are used.

## Something wrong?

Open an **Issue** and paste the text from **Copy report**. It removes your name and folders, but have a look before posting it.
Translation fixes are welcome: they are all in `fuente/Idiomas.txt`.

## Licence

[MIT](LICENSE): you can use, change and share it, even in your own project, as long as you keep the copyright notice.

---

## Español

Un launcher a pantalla completa para juegos de PC. **[▶ Ver el vídeo con sonido](https://github.com/user-attachments/assets/fa1be63d-a233-4b67-918c-59e565603d73)**

### [⬇ Descargar el ZIP](https://github.com/ordasin/ordasin-vi/raw/descargas/ORDASIN-VI-launcher.zip)

**No incluye el juego, larp ni mods.** Tienes que tenerlos ya funcionando: esto solo los abre.

### ¿Le quita rendimiento al juego?

**No: el launcher se cierra cuando se abre el juego.** Mientras juegas no gasta RAM ni gráfica. Solo queda un script mínimo esperando a que cierres el juego, y entonces vuelve a abrir el launcher (se puede quitar en Ajustes).

Con el menú abierto sí gasta algo de RAM y de gráfica, porque el fondo se dibuja en directo. Si te molesta, quita **Ajustes > Efectos** o **Ajustes > Fondo realista**.

### Qué hace

- **Universal:** pensado para funcionar con cualquier fork o port. Reconoce el juego se llame como se llame su programa
- **Tus imágenes y tu música:** [cómo ponerlas](#pon-tus-imágenes-y-tu-música)
- **Mis juegos:** hasta 5 juegos o versiones, cada uno con su portada
- **Fondo realista:** mar, nubes, ciudad y palmeras dibujados en directo por tu gráfica, de día, al atardecer, de noche o con tormenta, con gaviotas, barcos y paneles de cristal
- **Mods:** los enciende y apaga, y guarda grupos para cambiarlos de golpe. No borra nada
- **Instalar mods:** suelta en la ventana un `.asi`, un `.zip` o una carpeta
- **Buscar el mod que falla:** cuando el juego se cierra y no sabes por qué, lo encuentra en unas pocas partidas
- **FPS con y sin mods:** mira cuánto te cuesta cada mod
- **Servidores:** los servidores públicos de [AmericasM](https://americasm.tech), un programa aparte para jugar en línea. Eliges uno y se abre AmericasM y entra. La lista solo se pide al abrir esa página
- **Liberar RAM:** cierra solo los programas que tú marques. Discord no se toca
- **Barra de carga de efectos:** porcentaje y tiempo que falta, si tu versión de larp lo da
- **Partidas:** tiempo jugado y FPS reales, leídos del registro que larp deja en la carpeta del juego
- **12 trofeos** por jugar
- **Ayuda si se cierra el juego:** te dice por qué cuando puede saberlo, señala los mods que has puesto desde la última vez que fue bien, y copia un informe para pedir ayuda
- **Avisos** antes de jugar si te queda poca RAM o poco disco, o si ha cambiado el driver de la gráfica
- Mandos de Xbox, PS5 y PS4, teclado y ratón
- Español, inglés, portugués, francés, alemán e italiano

### Cómo funciona

1. Pulsas **JUGAR**. Si te queda poca RAM o poco disco, te avisa antes.
2. Abre el mismo archivo con el que arrancas siempre el juego. No cambia nada del juego ni de larp.
3. Enseña la pantalla de carga hasta que sale la ventana del juego. Si tu versión de larp da el avance de los efectos, espera a que estén listos.
4. El launcher se cierra y juegas como siempre.
5. Al cerrar el juego, el launcher vuelve con el tiempo jugado y tus FPS. Si el juego se cerró de golpe, intenta decirte por qué.

- **Mods:** busca la carpeta `mods` de tu juego. Para apagar un mod le añade `.apagado` al nombre, y se lo quita para encenderlo.
- **FPS:** los lee del registro que escribe larp. No se mete dentro del juego.
- **Servidores:** lee la lista pública de `americasm.tech` y abre AmericasM con el servidor que elijas. Si no tienes AmericasM, abre su página de descarga en el navegador: el launcher no descarga ni instala nada. AmericasM usa sus propios ajustes del juego, no los de tus juegos de aquí.
- **Tus datos:** los ajustes, las partidas y los trofeos son archivos de texto en la carpeta del launcher.

### Novedades de la 1.5.2

**Corregido**
- Con la generación de fotogramas XeSS, un tramo de 5 segundos no contaba para los FPS ni los tirones si un solo fotograma no tenía datos, así que faltaban tirones. Ahora cuenta si la mayoría de sus fotogramas son de juego. Las cargas siguen fuera
- Las partidas ya guardadas conservan sus números

### Novedades de la 1.5.1

**Corregido**
- La intro decía "Pulsa cualquier botón para saltar" en español en todos los idiomas. Ahora está traducido

### Novedades de la 1.5

**Nuevo: tormenta y fondo con vida**
- **Tormenta:** un quinto ambiente, con rayos, lluvia, gotas en el cristal y truenos. Con los colores según la hora, sale sola una noche de cada tres
- **La ciudad se mueve:** gaviotas, barcos, un avión, estrellas fugaces, haces de neón y luces flotando
- **Más movimiento:** la cámara se acerca al entrar en un menú, saltan chispas en **JUGAR** y hay un barrido entre pantallas
- **Intro nueva al abrir,** con su propio sonido
- **Efectos: Sí / No** en Ajustes, para quitar todas esas animaciones. También se quitan solas si a tu PC le cuesta

**Nuevo: Mis juegos con portadas**
- Cada juego tiene una portada con su nombre, partidas, tiempo jugado y FPS. La dibuja el launcher solo, o puedes poner tu foto

**Nuevo: mandos de PS5 y PS4**
- DualSense, DualSense Edge y DualShock 4, por cable o Bluetooth, sin instalar nada
- El launcher enseña solo ✕ ○ □ △ cuando usas uno, y vuelve a A B X Y con el de Xbox

**Nuevo: música**
- Canción principal nueva, "Marea lunar", y dos más para elegir: "Costa de neón" y "Original del menú". Todas hechas para este launcher

**Corregido**
- El texto de debajo del título ahora es "Tus juegos en tu PC"
- La rueda del ratón no hacía nada en Mis juegos. Ahora se mueve por la lista
- Mis juegos también se mueve con izquierda y derecha

**Probado**
- 148 pruebas automáticas y varios arranques con un programa de prueba. En una RX 6600 el menú va entre 67 y 99 FPS a 1080p
- **Los mandos de PlayStation aún no se han probado con uno de verdad,** y no vibran. Si el tuyo falla, abre un Issue y di cuál es y si va por cable o Bluetooth
- Sin probar en un PC flojo. Si el fondo te da problemas, quita primero **Efectos** y luego **Fondo realista**

**Cómo se usa lo nuevo**
- **Tormenta:** Ajustes > Colores, izquierda o derecha hasta **Tormenta**. Los truenos siguen el volumen de **Sonidos del menú**
- **Efectos:** Ajustes > Efectos, la última fila
- **Canciones:** Ajustes > Canción, izquierda o derecha
- **Portadas:** en Mis juegos, pulsa **F** (**X** en Xbox, **□** en PlayStation) para poner tu foto. Si lo pulsas otra vez, vuelve la automática
- **Mando de PS5 o PS4:** conéctalo a Windows por cable o Bluetooth y abre el launcher. **✕** aceptar, **○** volver, **□** silenciar, **△** quitar de la lista. Es solo para el launcher: dentro del juego depende de tu versión

### Novedades de la 1.4

**Nuevo: aspecto realista**
- El mar, el cielo y la ciudad los dibuja ahora tu gráfica en directo: olas que se mueven, nubes con volumen, la luna y las luces de la ciudad reflejadas en el agua
- Cuatro ambientes: día, atardecer, noche y neón. Puede cambiar solo según la hora
- Paneles de cristal que desenfocan el fondo, y un brillo que recorre el botón elegido
- La vista se mueve un poco con el menú y con el ratón, y las palmeras se mecen con el viento
- En PC flojos baja solo la calidad y, si no basta, vuelve al fondo de antes

**Nuevo: mods**
- **Soltar para instalar:** suelta en la ventana un `.asi`, un `.zip` o una carpeta, o pulsa **F** en Mods. Si ya tenías ese mod, guarda el anterior en `mods-anteriores` y respeta tus ajustes
- **Buscar fallo:** enciende la mitad de tus mods, juegas, le dices si ha fallado, y repite hasta que queda uno. Entonces apaga ese y deja los demás como estaban
- **Una pista tras un cierre:** te dice qué mods has puesto o cambiado desde la última partida que fue bien, con un botón para apagarlos. Es una pista, no una prueba
- **FPS con y sin mods:** compara partidas en las que todo lo demás era igual. Hacen falta al menos 2 partidas y 10 minutos por lado, y que larp deje su registro

**Corregido**
- Los botones de debajo de la lista de mods se mueven con izquierda y derecha, y los de la pantalla de cierre en las cuatro direcciones
- Con algunos `.bat` leía mal el nombre del programa
- Las partidas muy cortas decían "Este juego no dice sus FPS". Ahora dicen que fueron muy cortas para medirlos

**Probado**
- Jugado de verdad en un PC (RX 6600, 1440p) con una versión de larp: abre el juego, se quita, vuelve y enseña bien los FPS
- Sin probar en un PC flojo. Si el fondo te da problemas, quítalo en Ajustes y abre un Issue, por favor

### Novedades de la 1.3

**Nuevo**
- Funciona con más ports: reconoce el juego aunque su programa no se llame `larp.exe`
- Busca los mods, los FPS y los fallos en las carpetas que usan otros ports

**Corregido**
- El launcher podía volver antes de tiempo con ports que usan otro nombre de programa
- La carpeta de mods elegida a mano era la misma para todos los juegos. Ahora cada juego tiene la suya

### Novedades de la 1.2

**Nuevo**
- Barra de carga de efectos, con el porcentaje y el tiempo que falta, si tu versión de larp lo da
- El informe de fallos incluye el final del registro del juego

**Corregido**
- Las partidas salían sin FPS si larp no los escribía con XeSS. Ahora también se leen del registro del larp original
- El launcher se quitaba mientras aún cargaban los efectos. Ahora espera a que estén listos, si tu versión de larp lo indica

### Cómo se usa

1. Descarga el ZIP y descomprímelo donde quieras menos en Archivos de programa.
2. Abre `ORDASIN VI.exe`, pulsa **JUGAR** y elige el archivo con el que abres tu juego (.exe, .bat, .cmd o .ps1).
3. Vuelve a pulsar **JUGAR**.

### Pon tus imágenes y tu música

**Tus imágenes de fondo**
1. Abre la carpeta del launcher y mete tus imágenes en `fondos` (.jpg o .png). Mejor de 1920x1080 o más.
2. Cierra el launcher y vuelve a abrirlo. Van cambiando solas cada pocos segundos; usa las 30 más nuevas.

Tus imágenes se ven en lugar del fondo realista. Para recuperarlo, sácalas de `fondos`.

**Tu música**
1. Mete tus canciones en la carpeta `musica` (.mp3, .wav, .m4a o .wma).
2. Cierra el launcher y vuelve a abrirlo.
3. Ve a **Ajustes > Canción** y elige una con izquierda y derecha. El volumen está justo encima, y con **M** se silencia (**X** en el mando de Xbox, **□** en el de PlayStation).

**Una foto para cada juego**
1. Entra en **Mis juegos** y ponte encima del juego.
2. Pulsa **F** (**X** en Xbox, **□** en PlayStation) y elige la foto. El launcher guarda su propia copia. Si lo pulsas otra vez, la quita.

**Colores**

En **Ajustes > Colores**: día, atardecer, noche, neón y tormenta, o que cambien según la hora. También cambian el fondo realista.

### Conviene saber

- El .exe no está firmado: Windows puede avisar la primera vez.
- Lo guarda todo en su propia carpeta. Solo se conecta a internet si abres **Servidores**, para leer la lista de `americasm.tech`. No envía nada tuyo ni de tus juegos, pero esa web ve tu dirección IP, como cualquier página.
- Instala solo mods de sitios de los que te fíes: el launcher los copia, no puede saber si son seguros.
- Para quitarlo, desactiva "Abrir al encender el PC" en Ajustes si lo usaste y borra la carpeta.

### ¿Algo falla?

Abre un **Issue** y pega el texto de **Copiar informe**. Quita tu nombre y tus carpetas, pero échale un vistazo antes de publicarlo.

### Licencia

[MIT](LICENSE): puedes usarlo, cambiarlo y compartirlo, también en tu propio proyecto, si mantienes el aviso de autor.

---

Fan project, not affiliated with any game company. / Proyecto de un aficionado, sin relación con ninguna empresa de videojuegos.
