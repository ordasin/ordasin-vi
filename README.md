# ORDASIN VI

A full-screen launcher for PC games. **[Español abajo](#español)**

![Menu](img/menu.png)

## [⬇ Download the ZIP](https://github.com/ordasin/ordasin-vi/raw/descargas/ORDASIN-VI-launcher.zip)

**It does not include the game, larp or any mods.** You need them already working: this only opens them.

## Does it slow the game down?

**No: the launcher closes when the game opens.** While you play it uses no RAM and no graphics card. Only a tiny script stays waiting for the game to close, and then it opens the launcher again (you can turn that off in Settings).

With the menu open it does use some RAM and graphics card, because the background is animated.

## What it does

- **Universal:** made to work with any fork or port. It recognises the game whatever its program is called
- **My games:** up to 5 games or versions, each with its own picture
- **Mods:** turn them on and off, and save groups to switch in one go. Nothing is deleted
- **Free up RAM:** closes only the programs you select. Discord is left alone
- **Shader loading bar:** percentage and time left, if your larp version reports it
- **Sessions:** time played, and real FPS read from the log larp leaves in the game folder
- **12 trophies** for playing
- **Crash help:** tells you why the game closed when it can, and copies a report to ask for help
- **Warnings** before you play if you are low on RAM or disk space, or if the graphics driver changed
- Xbox controller, keyboard and mouse
- English, Spanish, Portuguese, French, German and Italian

| | |
|---|---|
| ![Mods](img/mods.png) | ![Trophies](img/trophies.png) |
| ![Loading shaders](img/loading.png) | ![Crash help](img/crash.png) |

## How it works

1. You press **PLAY**. If you are low on RAM or disk space, it warns you first.
2. It opens the same file you always use to start the game. It does not change the game or larp.
3. It shows the loading screen until the game window appears. If your larp version reports the shaders, it waits until they are ready.
4. The launcher closes, and you play as usual.
5. When you close the game, the launcher comes back with the time played and your FPS. If the game crashed, it tries to tell you why.

- **Mods:** it looks for the `mods` folder of your game. To turn a mod off it adds `.apagado` to its name, and removes it to turn it on again.
- **FPS:** it reads them from the log larp writes. It does not hook into the game.
- **Your data:** settings, sessions and trophies are text files in the launcher's own folder.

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

## Make it yours

- **Your music:** put your songs in the `musica` folder (.mp3, .wav, .m4a or .wma) and pick one in **Settings**. You can change the volume or mute it with **M**
- **Your backgrounds:** put your pictures in the `fondos` folder (.jpg or .png)
- **A picture for each game:** in **My games**, press **F** (or **X** on the controller)
- **Colours:** day, sunset, night and neon, or let them change with the time of day

## Good to know

- The .exe is not signed, so Windows may warn you the first time.
- It does not connect to the internet and saves everything in its own folder.
- To remove it, turn off "Open when the PC starts" in Settings if you used it, and delete the folder.

## Build it yourself

Run `fuente/compilar.cmd`. It uses the C# compiler that ships with Windows; there is nothing to install.

## Something wrong?

Open an **Issue** and paste the text from **Copy report**. It removes your name and folders, but have a look before posting it.
Translation fixes are welcome: they are all in `fuente/Idiomas.txt`.

---

## Español

Un launcher a pantalla completa para juegos de PC.

### [⬇ Descargar el ZIP](https://github.com/ordasin/ordasin-vi/raw/descargas/ORDASIN-VI-launcher.zip)

**No incluye el juego, larp ni mods.** Tienes que tenerlos ya funcionando: esto solo los abre.

### ¿Le quita rendimiento al juego?

**No: el launcher se cierra cuando se abre el juego.** Mientras juegas no gasta RAM ni gráfica. Solo queda un script mínimo esperando a que cierres el juego, y entonces vuelve a abrir el launcher (se puede quitar en Ajustes).

Con el menú abierto sí gasta algo de RAM y de gráfica, porque el fondo es animado.

### Qué hace

- **Universal:** pensado para funcionar con cualquier fork o port. Reconoce el juego se llame como se llame su programa
- **Mis juegos:** hasta 5 juegos o versiones, cada uno con su foto
- **Mods:** los enciende y apaga, y guarda grupos para cambiarlos de golpe. No borra nada
- **Liberar RAM:** cierra solo los programas que tú marques. Discord no se toca
- **Barra de carga de efectos:** porcentaje y tiempo que falta, si tu versión de larp lo da
- **Partidas:** tiempo jugado y FPS reales, leídos del registro que larp deja en la carpeta del juego
- **12 trofeos** por jugar
- **Ayuda si se cierra el juego:** te dice por qué cuando puede saberlo, y copia un informe para pedir ayuda
- **Avisos** antes de jugar si te queda poca RAM o poco disco, o si ha cambiado el driver de la gráfica
- Mando de Xbox, teclado y ratón
- Español, inglés, portugués, francés, alemán e italiano

### Cómo funciona

1. Pulsas **JUGAR**. Si te queda poca RAM o poco disco, te avisa antes.
2. Abre el mismo archivo con el que arrancas siempre el juego. No cambia nada del juego ni de larp.
3. Enseña la pantalla de carga hasta que sale la ventana del juego. Si tu versión de larp da el avance de los efectos, espera a que estén listos.
4. El launcher se cierra y juegas como siempre.
5. Al cerrar el juego, el launcher vuelve con el tiempo jugado y tus FPS. Si el juego se cerró de golpe, intenta decirte por qué.

- **Mods:** busca la carpeta `mods` de tu juego. Para apagar un mod le añade `.apagado` al nombre, y se lo quita para encenderlo.
- **FPS:** los lee del registro que escribe larp. No se mete dentro del juego.
- **Tus datos:** los ajustes, las partidas y los trofeos son archivos de texto en la carpeta del launcher.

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

### Ponlo a tu gusto

- **Tu música:** mete tus canciones en la carpeta `musica` (.mp3, .wav, .m4a o .wma) y elige una en **Ajustes**. Puedes cambiar el volumen o silenciarla con **M**
- **Tus fondos:** mete tus fotos en la carpeta `fondos` (.jpg o .png)
- **Una foto para cada juego:** en **Mis juegos**, pulsa **F** (o **X** en el mando)
- **Colores:** día, atardecer, noche y neón, o que cambien según la hora

### Conviene saber

- El .exe no está firmado: Windows puede avisar la primera vez.
- No se conecta a internet y lo guarda todo en su propia carpeta.
- Para quitarlo, desactiva "Abrir al encender el PC" en Ajustes si lo usaste y borra la carpeta.

### ¿Algo falla?

Abre un **Issue** y pega el texto de **Copiar informe**. Quita tu nombre y tus carpetas, pero échale un vistazo antes de publicarlo.

---

Fan project, not affiliated with any game company. / Proyecto de un aficionado, sin relación con ninguna empresa de videojuegos.
