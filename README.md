# 🦾 Robô pela peça

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

[![Robô pela peça](guia/assets/banner.jpg)](https://inematds.github.io/robo-pela-peca/guia/)

## O que é

Robô pela peça é um kit grátis para entender o que um robô faz de verdade olhando o que está preso nele. Serve para quem vê vídeo de robô no celular, ensina tecnologia ou repassa novidade e quer separar o que está provado do que é só promessa. Traz três perguntas num checklist, um pedido pronto para a sua IA montar a ficha do robô e um programa pequeno que confere a ficha. Para ler, basta o navegador; o programa é opcional.

## 📖 Guia de uso

Guia completo (landing + passo a passo): **https://inematds.github.io/robo-pela-peca/guia/**

🎬 Vídeo: [Cão robô militar nada com um jato no lugar do rabo](https://www.youtube.com/watch?v=-rxUbPHwrpg)

🎬 Vídeo: [Este robô de seis tentáculos existe mesmo?](https://www.youtube.com/watch?v=S7nvLlrzMls)

## O exemplo do kit

O cão robô Vision 60 (apresentado com a cauda de nado em 2022) pesa cerca de 51 kg e anda em terreno difícil.
Com uma cauda de jato de 0,9 kg sem a bateria, de outro fabricante, ele nada a até 3 nós (cerca de 5,6 km/h):
na água recolhe as patas e o jato vira o leme. Com um braço nas costas, aparece abrindo porta e mexendo numa caixa;
o vídeo não diz quem comanda o braço, então a ficha marca "não confirmado". Números conferidos em 16/12/2026:
os do robô na página do fabricante (https://www.ghostrobotics.io/vision-60); os da cauda, nos dados que a Onyx Industries divulgou à imprensa.

## Cole na sua IA

```text
Vi um robô num vídeo e quero entender o que ele faz de verdade. Monte a ficha dele em três partes.
1. A BASE: o robô sem nada preso. O que ele faz sozinho e quanto pesa, se souber.
2. AS PEÇAS: cada coisa presa nele (cauda, braço, câmera, garra, sensor). Para cada peça diga a função nova que ela dá ao robô, se é do mesmo fabricante do robô ou de outro, o peso se souber, e quem comanda: o robô sozinho, uma pessoa por controle remoto, ou "não confirmado".
3. PROVA OU PROMESSA: para cada peça, marque "vídeo real mostra", "dado do fabricante" ou "só promessa".
No fim, liste o que ficou de fora porque não dá para confirmar, e a data em que o robô foi apresentado, se souber.
Não invente número. Se não souber, escreva "não sei".
No fim, repita a ficha em JSON, neste modelo (troque os valores; em "prova" use video_real, fabricante ou so_promessa; em "controle" use autonomo, remoto, autonomo_ou_remoto ou nao_confirmado; peso desconhecido = null):
{"robo": "", "base": {"o_que_faz": "", "peso_kg": null, "fonte": ""}, "pecas": [{"nome": "", "funcao_nova": "", "peso_kg": null, "fabricante_diferente": false, "prova": ["video_real"], "controle": "nao_confirmado", "fonte": ""}], "fora": []}
O vídeo ou a notícia:
```

## Quanto custa

O guia e o kit são gratuitos, e o checklist funciona sem IA. Para a IA montar a ficha, você usa uma IA de conversa, na versão grátis ou na assinatura que já tem. O kit não cobra por uso.

- **🧠 IA:** Lê o pedido pronto com a sua descrição do vídeo e monta a ficha do robô. Cada conversa conta no limite do seu plano, grátis ou pago.
- **⚙️ Programa, sem IA:** O programa da ficha roda no seu computador, com Python 3.8 ou mais novo. Confere a ficha e avisa promessa sem prova, sem usar IA nem internet.

## O que vem no kit

Este kit serve para você entender o que um robô de vídeo faz de verdade, olhando a peça presa nele e separando o que tem prova do que é só promessa.

| Arquivo | Para quê |
|---|---|
| `kit/checklist.md` | as 3 perguntas (a base, a peça, a prova) numa página |
| `kit/video-real.md` | 3 coisas para conferir antes de compartilhar o vídeo de um robô, com um caso de origem não confirmada |
| `kit/pedido.md` | o pedido pronto para a IA, com instruções |
| `kit/exemplos/vision60.json` | a ficha do exemplo, só com dados conferidos |
| `kit/ficha.py` | o programa que confere uma ficha e avisa promessa sem prova |
| `tests/test_ficha.py` | 9 testes automáticos do programa |

---

## Instalação técnica

Pré-requisito: Python 3.8 ou mais novo (só biblioteca padrão). Testado em Linux com Python 3.12, em 16/12/2026.

```bash
git clone https://github.com/inematds/robo-pela-peca.git
cd robo-pela-peca
python3 -m unittest discover -s tests -v        # 9 testes
python3 kit/ficha.py kit/exemplos/vision60.json # relatório em português
python3 kit/ficha.py kit/exemplos/vision60.json --lang en   # ou es
python3 kit/ficha.py sua-ficha.json --estrito    # sai com 1 se houver "só promessa"
```

### Formato da ficha (JSON)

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

- `prova`: `video_real`, `fabricante` ou `so_promessa` (um valor ou uma lista).
- `controle`: `autonomo`, `remoto`, `autonomo_ou_remoto` ou `nao_confirmado` (padrão quando ausente).
- Saída do programa: `0` ok; `1` com `--estrito` e alguma peça só promessa; `2` ficha inválida.

### O que os testes cobrem

Exemplo válido, peso da peça em % do robô, aviso "não diga que age sozinho", vírgula/ponto por idioma, promessa sem
prova e sem fonte, campos obrigatórios, valores errados, modo estrito e ficha inválida.

## O processo, do início ao fim

| # | Passo | Comando | Quem |
|---|---|---|---|
| 0 | Ver se dá para confiar no vídeo: quem fez, o que está escrito na cena, seguir uma parte | `kit/video-real.md` | 🧠 você |
| 1 | Ver o robô no vídeo e anotar base, peças e o que dizem que ele faz | — | 🧠 você |
| 2 | Colar o pedido na IA com a descrição do vídeo | `kit/pedido.md` | 🧠 você + IA de conversa |
| 3 | (Opcional) Salvar a ficha em JSON e conferir | `python3 kit/ficha.py sua-ficha.json` | ⚙️ programa |
| 4 | Repetir só o que tem prova; o resto como "não confirmado" | — | 🧠 você |
| 5 | Manter o kit: rodar os testes antes de cada mudança | `python3 -m unittest discover -s tests` | ⚙️ script |
| 6 | Publicar: commit + push na `main`; o GitHub Pages serve o guia | `git push` | ⚙️ GitHub Actions |

---

Grátis no [INEMA.CLUB](https://inema.club).
