# Pedido pronto: monte a ficha do robô que você viu

Cole este texto na sua IA (Claude, ChatGPT, Gemini) e, embaixo dele, descreva o vídeo ou cole o texto da notícia.

```text
Vi um robô num vídeo e quero entender o que ele faz de verdade.
Monte a ficha dele em três partes:
1. A BASE: o robô sem nada preso. O que ele faz sozinho e quanto pesa, se souber.
2. AS PEÇAS: cada coisa presa nele (cauda, braço, câmera, garra, sensor). Para cada peça diga:
   - a função nova que ela dá ao robô;
   - se é do mesmo fabricante do robô ou de outro;
   - o peso, se souber;
   - quem comanda: o robô sozinho, uma pessoa por controle remoto, ou "não confirmado".
3. PROVA OU PROMESSA: para cada peça, marque uma destas:
   - "vídeo real mostra" (aparece fazendo, sem corte suspeito);
   - "dado do fabricante" (está publicado por quem fez);
   - "só promessa" (alguém disse, mas não vi prova).
No fim, liste o que ficou de fora porque não dá para confirmar.
Não invente número. Se não souber, escreva "não sei".
No fim, repita a ficha em JSON, neste modelo (troque os valores; em "prova" use video_real, fabricante ou so_promessa;
em "controle" use autonomo, remoto, autonomo_ou_remoto ou nao_confirmado; peso desconhecido = null):
{"robo": "", "base": {"o_que_faz": "", "peso_kg": null, "fonte": ""}, "pecas": [{"nome": "", "funcao_nova": "", "peso_kg": null, "fabricante_diferente": false, "prova": ["video_real"], "controle": "nao_confirmado", "fonte": ""}], "fora": []}

O vídeo / a notícia:
<cole aqui>
```

Depois, se quiser conferir pelo programa: copie a parte da resposta que começa em `{` e termina em `}`, salve num arquivo (ex.: `sua-ficha.json`) e rode `python3 kit/ficha.py sua-ficha.json`.
