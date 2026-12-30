# 🦾 El robot según la pieza

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

[![El robot según la pieza](guia/assets/banner-es.jpg)](https://inematds.github.io/robo-pela-peca/guia/es/)

## Qué es

El robot según la pieza es un kit gratis para entender qué hace realmente un robot al mirar qué piezas lleva incorporadas. Sirve para quienes ven videos de robots en el celular, enseñan tecnología o comparten novedades y quieren distinguir lo que está comprobado de lo que es solo una promesa. Incluye tres preguntas en una lista de verificación, una solicitud lista para que tu IA arme la ficha del robot y un programa pequeño que verifica la ficha. Para leer el kit basta con un navegador. Usar el programa es opcional.

## 📖 Guía de uso

Guía completa (página de presentación y paso a paso) en **https://inematds.github.io/robo-pela-peca/guia/es/**

🎬 [Un perro robot militar nada con un propulsor a chorro en lugar de cola](https://www.youtube.com/watch?v=-rxUbPHwrpg)

🎬 [¿Este robot de seis tentáculos existe de verdad?](https://www.youtube.com/watch?v=S7nvLlrzMls) (Short, en portugués)

## El ejemplo del kit

El perro robot Vision 60 (presentado con la cola para nadar en 2022) pesa unos 51 kg y camina por terrenos difíciles.
Con una cola propulsada a chorro de 0,9 kg sin la batería, fabricada por otra empresa, nada a hasta 3 nudos (unos 5,6 km/h).
En el agua recoge las patas y el chorro hace de timón. Con un brazo en el lomo, se lo ve abrir una puerta y manipular una caja.
El video no indica quién controla el brazo, así que la ficha lo marca como «no confirmado». 
Cifras verificadas el 16 de diciembre de 2026: las del robot en la página del fabricante (https://www.ghostrobotics.io/vision-60) y las de la cola en los datos que Onyx Industries difundió a la prensa.

## Pega esto en tu IA

```text
Vi un robot en un video y quiero entender qué hace realmente. Arma su ficha en tres partes.
1. LA BASE: el robot sin accesorios. Indica qué hace por sí solo y cuánto pesa, si lo sabes.
2. LAS PIEZAS: cada cosa que lleva incorporada (cola, brazo, cámara, pinza, sensor). Para cada pieza, indica qué función nueva le da al robot, si es del mismo fabricante del robot o de otro, cuánto pesa si lo sabes y quién la controla: el robot por sí solo, una persona por control remoto o "no confirmado".
3. PRUEBA O PROMESA: para cada pieza, marca "un video real lo muestra", "dato del fabricante" o "solo una promesa".
Al final, enumera lo que quedó fuera porque no se puede confirmar e indica la fecha en que se presentó el robot, si la sabes.
No inventes cifras. Si no sabes algo, escribe "no sé".
Al final, repite la ficha en JSON siguiendo este modelo (cambia los valores; en "prova", usa video_real, fabricante o so_promessa; en "controle", usa autonomo, remoto, autonomo_ou_remoto o nao_confirmado; peso desconocido = null):
{"robo": "", "base": {"o_que_faz": "", "peso_kg": null, "fonte": ""}, "pecas": [{"nome": "", "funcao_nova": "", "peso_kg": null, "fabricante_diferente": false, "prova": ["video_real"], "controle": "nao_confirmado", "fonte": ""}], "fora": []}
El video o la noticia:
```

## Cuánto cuesta

La guía y el kit son gratuitos, y la lista de verificación funciona sin IA. Para que la IA cree la ficha, usas una IA con la que puedas conversar, en la versión gratuita o con la suscripción que ya tienes. El kit no cobra por uso.

- **🧠 IA:** Lee la instrucción lista para usar con tu descripción del video y crea la ficha del robot. Cada conversación cuenta en el límite de tu plan, gratuito o de pago.
- **⚙️ Programa, sin IA:** El programa de la ficha funciona en tu computadora, con Python 3.8 o una versión más reciente. Revisa la ficha y te avisa si hay promesas sin pruebas, sin usar IA ni internet.

## Qué incluye el kit

Este kit te ayuda a entender qué hace de verdad el robot que ves en un video, fijándote en la pieza que lleva acoplada y separando lo que tiene pruebas de lo que es solo una promesa.

| Archivo | Para qué sirve |
|---|---|
| `kit/checklist.md` | Reúne las 3 preguntas (la base, la pieza y la prueba) en una página |
| `kit/video-real.md` | 3 cosas para revisar antes de compartir el video de un robot, con un caso de origen no confirmado (en portugués) |
| `kit/pedido.md` | Contiene la solicitud lista para usar con la IA, con instrucciones |
| `kit/exemplos/vision60.json` | Contiene la ficha del ejemplo, con datos verificados |
| `kit/ficha.py` | Verifica una ficha y avisa si hay promesas sin pruebas |
| `tests/test_ficha.py` | Contiene 9 pruebas automatizadas del programa |

---

## Instalación técnica

Se necesita Python 3.8 o posterior. El programa usa solo la biblioteca estándar. Se probó en Linux con Python 3.12 el 16/12/2026.

```bash
git clone https://github.com/inematds/robo-pela-peca.git
cd robo-pela-peca
python3 -m unittest discover -s tests -v        # 9 testes
python3 kit/ficha.py kit/exemplos/vision60.json # relatório em português
python3 kit/ficha.py kit/exemplos/vision60.json --lang en   # ou es
python3 kit/ficha.py sua-ficha.json --estrito    # sai com 1 se houver "só promessa"
```

### Formato de la ficha (JSON)

```json
{
  "robo": "nome do robô",
  "base": {"o_que_faz": "anda em terreno difícil", "peso_kg": 51, "fonte": "url ou descrição"},
  "pecas": [
    {"nome": "cauda com jato", "funcao_nova": "nadar", "peso_kg": 0.9,
     "fabricante_diferente": true,
     "prova": ["fabricante", "video_real"],
     "controle": "autonomo_ou_remoto",
     "fonte": "url ou descrição"}
  ],
  "fora": ["o que não dá para confirmar"]
}
```

- `prova` admite `video_real`, `fabricante` o `so_promessa` (un valor o una lista).
- `controle` admite `autonomo`, `remoto`, `autonomo_ou_remoto` o `nao_confirmado` (valor predeterminado si falta el campo).
- El programa devuelve `0` si todo está bien, `1` si se usa `--estrito` y alguna pieza figura como «solo una promesa», o `2` si la ficha es inválida.

### Qué cubren las pruebas

Un ejemplo válido, el peso de la pieza como % del peso del robot, el aviso «no digas que actúa por sí solo», el uso de coma o punto decimal según el idioma, las promesas sin prueba ni fuente, los campos obligatorios, los valores incorrectos, el modo estricto y las fichas inválidas.

## El proceso, de principio a fin

| # | Paso | Comando | Quién |
|---|---|---|---|
| 0 | Ver si se puede confiar en el video: quién lo hizo, qué está escrito en la escena, seguir una parte | `kit/video-real.md` | 🧠 tú |
| 1 | Ver el robot en el video y anotar la base, las piezas y lo que dicen que hace | — | 🧠 tú |
| 2 | Pegar la solicitud en la IA junto con la descripción del video | `kit/pedido.md` | 🧠 tú + IA conversacional |
| 3 | (Opcional) Guardar la ficha en JSON y verificarla | `python3 kit/ficha.py sua-ficha.json` | ⚙️ programa |
| 4 | Repetir solo lo que tiene pruebas e indicar que el resto está «no confirmado» | — | 🧠 tú |
| 5 | Ejecutar las pruebas antes de cada cambio para mantener el kit | `python3 -m unittest discover -s tests` | ⚙️ script |
| 6 | Publicar con un commit y un push a `main`. GitHub Pages aloja la guía | `git push` | ⚙️ GitHub Actions |

---

Gratis en [INEMA.CLUB](https://inema.club).