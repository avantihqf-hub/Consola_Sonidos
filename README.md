# Consola de audio

## Puesta en marcha
1. Crea un repositorio en GitHub y sube **todo el contenido** de esta carpeta (incluida la carpeta oculta `.github`).
2. En el repo: **Settings → Pages → Build and deployment → Deploy from a branch → main / (root)**.
3. En **Settings → Actions → General → Workflow permissions** elige *Read and write permissions* (por si tu cuenta lo exige).
4. Tu consola quedara en `https://TU-USUARIO.github.io/NOMBRE-DEL-REPO/`.

## Añadir audios
Sube los archivos a una subcarpeta de `audios/`. Cada subcarpeta es una categoria:

    audios/musica/ambiente.mp3     -> categoria "Musica", pista "Ambiente"
    audios/efectos/puerta_abre.mp3 -> categoria "Efectos", pista "Puerta abre"

Puedes crear las carpetas que quieras (`audios/voces`, `audios/ambientes`…).
Al subir, el Action actualiza `audios.json` solo (tarda 1-2 minutos). Recarga la pagina con Ctrl+Shift+R.

## Consejos
- Usa mp3 u ogg; los wav pesan mucho. GitHub rechaza archivos de mas de 100 MB.
- Nombres sin tildes ni espacios: `puerta_abre.mp3`.
- Los audios de hasta 2 MB se precargan al abrir la pagina; los mas pesados (musica) se cargan al primer Play.
- Probar en local: `python3 generar_audios.py` y luego `python3 -m http.server` (abre http://localhost:8000).
