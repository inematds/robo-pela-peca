#!/usr/bin/env python3
"""ficha.py — lê a ficha de um robô (JSON) e mostra, peça por peça, que função nova ela dá
e o que ainda é só promessa.

Uso:
  python3 kit/ficha.py kit/exemplos/vision60.json            # relatório em português
  python3 kit/ficha.py kit/exemplos/vision60.json --lang en  # em inglês (ou es)
  python3 kit/ficha.py minha-ficha.json --estrito            # sai com 1 se houver promessa sem prova

Só usa a biblioteca padrão do Python 3.8+.
"""
import argparse
import json
import sys

PROVAS = ("video_real", "fabricante", "so_promessa")
CONTROLES = ("autonomo", "remoto", "autonomo_ou_remoto", "nao_confirmado")

TXT = {
    "pt": {
        "titulo": "Ficha do robô: {robo}",
        "base": "Base: {o_que_faz}",
        "peso_base": "Peso da base: {peso} kg",
        "pecas": "Peças encaixadas ({n}):",
        "peca": "- {nome} → {funcao}",
        "peso_peca": "    peso: {peso} kg ({pct}% do peso da base)",
        "outro_fab": "    feita por outro fabricante: a função não vem do robô, vem da peça",
        "prova": "    prova: {prova}",
        "fonte_falta": "    ATENÇÃO: sem fonte — confira antes de repetir",
        "promessa": "    PROMESSA: não conte como fato até ver prova",
        "controle_nc": "    ATENÇÃO: não está confirmado quem comanda; não diga que age sozinho",
        "controle": "    controle: {controle}",
        "fora": "Fica fora (não confirmado):",
        "resumo": "Resumo: {n} peça(s), {f} função(ões) nova(s), {p} promessa(s) sem prova, {s} sem fonte.",
        "provas": {"video_real": "vídeo real mostra", "fabricante": "dado publicado pelo fabricante",
                   "so_promessa": "só promessa"},
        "controles": {"autonomo": "sozinho (autônomo)", "remoto": "controle remoto",
                      "autonomo_ou_remoto": "sozinho ou por controle remoto", "nao_confirmado": "não confirmado"},
        "erro": "Ficha inválida: {msg}",
    },
    "en": {
        "titulo": "Robot sheet: {robo}",
        "base": "Base: {o_que_faz}",
        "peso_base": "Base weight: {peso} kg",
        "pecas": "Attached parts ({n}):",
        "peca": "- {nome} → {funcao}",
        "peso_peca": "    weight: {peso} kg ({pct}% of the base weight)",
        "outro_fab": "    made by another company: the function comes from the part, not the robot",
        "prova": "    proof: {prova}",
        "fonte_falta": "    WARNING: no source — check before repeating it",
        "promessa": "    PROMISE: do not count it as fact until you see proof",
        "controle_nc": "    WARNING: who controls it is not confirmed; do not say it acts on its own",
        "controle": "    control: {controle}",
        "fora": "Left out (not confirmed):",
        "resumo": "Summary: {n} part(s), {f} new function(s), {p} promise(s) without proof, {s} without source.",
        "provas": {"video_real": "real video shows it", "fabricante": "data published by the maker",
                   "so_promessa": "promise only"},
        "controles": {"autonomo": "on its own (autonomous)", "remoto": "remote control",
                      "autonomo_ou_remoto": "on its own or by remote control", "nao_confirmado": "not confirmed"},
        "erro": "Invalid sheet: {msg}",
    },
    "es": {
        "titulo": "Ficha del robot: {robo}",
        "base": "Base: {o_que_faz}",
        "peso_base": "Peso de la base: {peso} kg",
        "pecas": "Piezas acopladas ({n}):",
        "peca": "- {nome} → {funcao}",
        "peso_peca": "    peso: {peso} kg ({pct}% del peso de la base)",
        "outro_fab": "    hecha por otro fabricante: la función viene de la pieza, no del robot",
        "prova": "    prueba: {prova}",
        "fonte_falta": "    ATENCIÓN: sin fuente — compruébalo antes de repetirlo",
        "promessa": "    PROMESA: no la cuentes como hecho hasta ver una prueba",
        "controle_nc": "    ATENCIÓN: no está confirmado quién lo controla; no digas que actúa solo",
        "controle": "    control: {controle}",
        "fora": "Queda fuera (no confirmado):",
        "resumo": "Resumen: {n} pieza(s), {f} función(es) nueva(s), {p} promesa(s) sin prueba, {s} sin fuente.",
        "provas": {"video_real": "un video real lo muestra", "fabricante": "dato publicado por el fabricante",
                   "so_promessa": "solo promesa"},
        "controles": {"autonomo": "solo (autónomo)", "remoto": "control remoto",
                      "autonomo_ou_remoto": "solo o por control remoto", "nao_confirmado": "no confirmado"},
        "erro": "Ficha no válida: {msg}",
    },
}


class FichaInvalida(ValueError):
    pass


def validar(ficha):
    """Confere os campos obrigatórios. Levanta FichaInvalida com a mensagem do primeiro problema."""
    if not isinstance(ficha, dict):
        raise FichaInvalida("a ficha precisa ser um objeto JSON")
    if not ficha.get("robo"):
        raise FichaInvalida("falta o campo 'robo'")
    base = ficha.get("base")
    if not isinstance(base, dict) or not base.get("o_que_faz"):
        raise FichaInvalida("falta 'base.o_que_faz'")
    pecas = ficha.get("pecas")
    if not isinstance(pecas, list) or not pecas:
        raise FichaInvalida("'pecas' precisa ser uma lista com pelo menos uma peça")
    for i, p in enumerate(pecas, 1):
        for campo in ("nome", "funcao_nova", "prova"):
            if not p.get(campo):
                raise FichaInvalida("peça %d: falta '%s'" % (i, campo))
        provas = p["prova"] if isinstance(p["prova"], list) else [p["prova"]]
        for pr in provas:
            if pr not in PROVAS:
                raise FichaInvalida("peça %d: prova '%s' não é uma de %s" % (i, pr, ", ".join(PROVAS)))
        if p.get("controle") and p["controle"] not in CONTROLES:
            raise FichaInvalida("peça %d: controle '%s' não é um de %s" % (i, p["controle"], ", ".join(CONTROLES)))
        peso = p.get("peso_kg")
        if peso is not None and (not isinstance(peso, (int, float)) or peso < 0):
            raise FichaInvalida("peça %d: 'peso_kg' precisa ser um número positivo ou null" % i)
    return True


def analisar(ficha):
    """Devolve um dicionário com o que o relatório precisa (sem texto, só dados)."""
    validar(ficha)
    peso_base = ficha["base"].get("peso_kg")
    itens = []
    for p in ficha["pecas"]:
        provas = p["prova"] if isinstance(p["prova"], list) else [p["prova"]]
        so_promessa = provas == ["so_promessa"]
        pct = None
        if p.get("peso_kg") is not None and peso_base:
            pct = round(100.0 * p["peso_kg"] / peso_base, 1)
        itens.append({
            "nome": p["nome"],
            "funcao": p["funcao_nova"],
            "peso": p.get("peso_kg"),
            "pct": pct,
            "outro_fabricante": bool(p.get("fabricante_diferente")),
            "provas": provas,
            "so_promessa": so_promessa,
            "sem_fonte": not p.get("fonte"),
            "controle": p.get("controle") or "nao_confirmado",
        })
    return {
        "robo": ficha["robo"],
        "o_que_faz": ficha["base"]["o_que_faz"],
        "peso_base": peso_base,
        "itens": itens,
        "fora": ficha.get("fora", []),
        "promessas": sum(1 for i in itens if i["so_promessa"]),
        "sem_fonte": sum(1 for i in itens if i["sem_fonte"]),
        "funcoes": len({i["funcao"] for i in itens if not i["so_promessa"]}),
    }


def num(x, lang):
    """Número com vírgula decimal em pt/es e ponto em en; inteiro sem casas."""
    s = ("%g" % x)
    return s if lang == "en" else s.replace(".", ",")


def relatorio(ficha, lang="pt"):
    t = TXT[lang]
    a = analisar(ficha)
    linhas = [t["titulo"].format(robo=a["robo"]), t["base"].format(o_que_faz=a["o_que_faz"])]
    if a["peso_base"]:
        linhas.append(t["peso_base"].format(peso=num(a["peso_base"], lang)))
    linhas.append("")
    linhas.append(t["pecas"].format(n=len(a["itens"])))
    for i in a["itens"]:
        linhas.append(t["peca"].format(nome=i["nome"], funcao=i["funcao"]))
        if i["pct"] is not None:
            linhas.append(t["peso_peca"].format(peso=num(i["peso"], lang), pct=num(i["pct"], lang)))
        if i["outro_fabricante"]:
            linhas.append(t["outro_fab"])
        linhas.append(t["prova"].format(prova=", ".join(t["provas"][p] for p in i["provas"])))
        if i["sem_fonte"]:
            linhas.append(t["fonte_falta"])
        if i["so_promessa"]:
            linhas.append(t["promessa"])
        if i["controle"] == "nao_confirmado":
            linhas.append(t["controle_nc"])
        else:
            linhas.append(t["controle"].format(controle=t["controles"][i["controle"]]))
    if a["fora"]:
        linhas.append("")
        linhas.append(t["fora"])
        linhas.extend("- " + f for f in a["fora"])
    linhas.append("")
    linhas.append(t["resumo"].format(n=len(a["itens"]), f=a["funcoes"], p=a["promessas"], s=a["sem_fonte"]))
    return "\n".join(linhas)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Lê a ficha de um robô e mostra o que cada peça muda.")
    ap.add_argument("ficha", help="arquivo JSON da ficha")
    ap.add_argument("--lang", choices=sorted(TXT), default="pt")
    ap.add_argument("--estrito", action="store_true", help="sai com 1 se houver promessa sem prova")
    args = ap.parse_args(argv)
    try:
        with open(args.ficha, encoding="utf-8") as f:
            ficha = json.load(f)
        print(relatorio(ficha, args.lang))
    except (FichaInvalida, json.JSONDecodeError) as e:
        print(TXT[args.lang]["erro"].format(msg=e), file=sys.stderr)
        return 2
    if args.estrito and analisar(ficha)["promessas"]:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
