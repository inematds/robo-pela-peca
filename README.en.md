# 🦾 Robots by Attachment

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

[![Robots by Attachment](guia/assets/banner-en.jpg)](https://inematds.github.io/robo-pela-peca/guia/en/)

## What it is

Robots by Attachment is a free kit for understanding what a robot can actually do by looking at its attachments. It’s for anyone who watches robot videos on their phone, teaches technology, or shares tech news and wants to tell proven capabilities from promises. It includes a three-question checklist, a ready-to-use prompt for your AI to create a robot profile, and a small program that checks the profile. You only need a browser to read the guide. The program is optional.

## 📖 User guide

Full guide with a step-by-step walkthrough at **https://inematds.github.io/robo-pela-peca/guia/en/**

🎬 [Military robot dog swims with a jet in place of its tail](https://www.youtube.com/watch?v=-rxUbPHwrpg)

🎬 [Does this six-tentacle robot really exist?](https://www.youtube.com/watch?v=S7nvLlrzMls) (Short, in Portuguese)

## The example in the kit

The Vision 60 robot dog was shown with its swimming tail in 2022. It weighs about 51 kg and can walk over rough terrain.
With a jet-powered tail from another manufacturer that weighs 0.9 kg without its battery, it can swim at up to 3 knots (about 5.6 km/h).
In the water, it tucks in its legs and steers with the jet. Footage shows it using a back-mounted arm to open a door and handle a box.
The video leaves it unclear who controls the arm, so the profile marks it as “unconfirmed”. 
Figures verified on December 16, 2026: the robot’s figures on the manufacturer’s page (https://www.ghostrobotics.io/vision-60) and the tail’s figures in the data Onyx Industries released to the press.

## Paste into your AI chat

```text
I saw a robot in a video and want to understand what it can actually do. Create a profile for it in three parts.
1. THE BASE ROBOT: Describe the robot without any attachments. Say what it can do on its own and how much it weighs, if you know.
2. THE ATTACHMENTS: List everything attached to it (tail, arm, camera, gripper, sensor). For each attachment, say what new capability it gives the robot, whether it comes from the same manufacturer or a different one, how much it weighs if you know, and who controls it: “the robot itself”, “a person using a remote control”, or “unconfirmed”.
3. PROOF OR PROMISE: For each attachment, mark “shown in real footage”, “manufacturer data”, or “just a promise”.
At the end, list anything you left out because you couldn’t confirm it. Include the date the robot was introduced, if you know it.
Don’t make up numbers. If you don’t know, write “I don’t know”.
At the end, repeat the record in JSON using this template (replace the values; for "prova", use video_real, fabricante, or so_promessa; for "controle", use autonomo, remoto, autonomo_ou_remoto, or nao_confirmado; unknown weight = null):
{"robo": "", "base": {"o_que_faz": "", "peso_kg": null, "fonte": ""}, "pecas": [{"nome": "", "funcao_nova": "", "peso_kg": null, "fabricante_diferente": false, "prova": ["video_real"], "controle": "nao_confirmado", "fonte": ""}], "fora": []}
Video or news article:
```

## How much it costs

The guide and the kit are free, and the checklist works without AI. To have the AI build the fact sheet, you use an AI chatbot, either the free version or the subscription you already have. The kit doesn't charge for use.

- **🧠 AI:** Reads the ready-to-use prompt with your description of the video and builds the robot fact sheet. Each conversation counts toward your plan's limit, free or paid.
- **⚙️ Software, no AI:** The fact sheet program runs on your computer, with Python 3.8 or later. It checks the fact sheet and flags claims without proof, without using AI or the internet.

## What’s in the kit

This kit helps you understand what a robot in a video can really do by looking at its attachment and separating what’s backed by proof from what’s just a promise.

| File | Purpose |
|---|---|
| `kit/checklist.md` | The 3 questions on one page, covering the base robot, the attachment, and the evidence |
| `kit/video-real.md` | 3 things to check before sharing a video of a robot, with a case of unconfirmed origin (in Portuguese) |
| `kit/pedido.md` | A ready-to-use AI prompt with instructions |
| `kit/exemplos/vision60.json` | The example profile, with verified data only |
| `kit/ficha.py` | The program that checks a profile and flags promises without evidence |
| `tests/test_ficha.py` | 9 automated tests for the program |

---

## Technical setup

Requires Python 3.8 or later and uses only the standard library. Tested on Linux with Python 3.12 on 16/12/2026.

```bash
git clone https://github.com/inematds/robo-pela-peca.git
cd robo-pela-peca
python3 -m unittest discover -s tests -v        # 9 testes
python3 kit/ficha.py kit/exemplos/vision60.json # relatório em português
python3 kit/ficha.py kit/exemplos/vision60.json --lang en   # ou es
python3 kit/ficha.py sua-ficha.json --estrito    # sai com 1 se houver "só promessa"
```

### Profile format (JSON)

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

- `prova` accepts `video_real`, `fabricante`, or `so_promessa` as a single value or a list.
- `controle` accepts `autonomo`, `remoto`, `autonomo_ou_remoto`, or `nao_confirmado`. It defaults to `nao_confirmado` when omitted.
- The program exits with `0` on success, `1` when `--estrito` is set and any attachment is marked “just a promise”, or `2` when the profile is invalid.

### What the tests cover

The tests cover a valid example, attachment weight as a percentage of the robot’s weight, the “don’t say it acts on its own” warning, decimal commas and points by language, promises with neither evidence nor a source, required fields, invalid values, strict mode, and an invalid profile.

## The process from start to finish

| # | Step | Command | Who |
|---|---|---|---|
| 0 | Check whether you can trust the video: who made it, what is written in the scene, follow one part | `kit/video-real.md` | 🧠 you |
| 1 | Watch the robot in the video and note the base robot, its attachments, and what people claim it can do | — | 🧠 You |
| 2 | Paste the prompt into your AI chat along with a description of the video | `kit/pedido.md` | 🧠 You + AI chat |
| 3 | (Optional) Save the profile as JSON and check it | `python3 kit/ficha.py sua-ficha.json` | ⚙️ Program |
| 4 | Repeat only claims backed by evidence and label the rest “unconfirmed” | — | 🧠 You |
| 5 | Run the tests before each change to the kit | `python3 -m unittest discover -s tests` | ⚙️ Script |
| 6 | Commit and push to `main` to publish the guide on GitHub Pages | `git push` | ⚙️ GitHub Actions |

---

Free on [INEMA.CLUB](https://inema.club).