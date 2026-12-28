"""Gráficos do README, com os resultados das consultas MDX executadas no cubo.

pip install -r docs/requirements.txt
python docs/gerar_graficos.py
"""

from pathlib import Path

import matplotlib.pyplot as plt

RAIZ = Path(__file__).resolve().parent.parent
SAIDA = RAIZ / "docs"
AZUL, CINZA, TINTA, TINTA_SUAVE = "#2a78d6", "#b9b8b2", "#0b0b0b", "#52514e"
plt.rcParams["text.parse_math"] = False  # "$" é cifrão, não fórmula


def br(valor: float, casas: int = 1) -> str:
    return f"{valor:,.{casas}f}".replace(",", "_").replace(".", ",").replace("_", ".")


def salvar(fig, nome: str, titulo: str, subtitulo: str, nota: str) -> None:
    """Aplica título, subtítulo e fonte no mesmo lugar em todos os gráficos e salva o PNG."""
    altura = fig.get_figheight()
    fig.get_layout_engine().set(rect=(0, 0.42 / altura, 1, 1 - 1.3 / altura))
    fig.text(0.015, 1 - 0.14 / altura, titulo, va="top", fontsize=14, fontweight="bold", color=TINTA)
    fig.text(0.015, 1 - 0.48 / altura, subtitulo, va="top", fontsize=10.5, color=TINTA_SUAVE)
    fig.text(0.015, 0.12 / altura, nota, fontsize=8.5, color=TINTA_SUAVE)
    fig.savefig(SAIDA / f"{nome}.png", dpi=150, facecolor="white")
    plt.close(fig)


def limpar(ax, eixo_valor: str) -> None:
    """Remove o eixo de valores (os números já estão nas marcas) e as bordas."""
    getattr(ax, f"{eixo_valor}axis").set_visible(False)
    ax.spines[["top", "right", "left", "bottom"]].set_visible(False)
    ax.tick_params(length=0, labelsize=10)


def barras_h(ax, nomes, valores, rotulos, cores, folga: float = 1.3) -> None:
    marcas = ax.barh(list(nomes), list(valores), color=cores, height=0.66)
    ax.bar_label(marcas, rotulos, padding=5, fontsize=10, color=TINTA)
    ax.invert_yaxis()
    ax.set_xlim(0, max(valores) * folga)
    limpar(ax, "x")


def barras_v(ax, nomes, valores, rotulos, cores, folga: float = 1.18) -> None:
    marcas = ax.bar(list(nomes), list(valores), color=cores, width=0.68)
    ax.bar_label(marcas, rotulos, padding=3, fontsize=9.5, color=TINTA)
    ax.set_ylim(0, max(valores) * folga)
    limpar(ax, "y")

FONTE = "Fonte: consultas MDX de etapa3-particoes-agregacoes-roles-mdx/mdx/ (base de exemplo, em US$)."
PAISES = {"Estados Unidos": 9389789.51, "Austrália": 9061000.58, "Reino Unido": 3391712.21,
          "Alemanha": 2894312.34, "França": 2644017.71, "Canadá": 1977844.86}
CATEGORIAS = {"Bicicletas": (9359102.62, 9162324.85), "Acessórios": (293709.71, 407050.25)}


def paises() -> None:
    total = sum(PAISES.values())
    fig, ax = plt.subplots(figsize=(9, 4), layout="constrained")
    barras_h(ax, PAISES, PAISES.values(), [f"US$ {br(v / 1e6, 2)} mi  ({br(v / total * 100)}%)" for v in PAISES.values()],
             [AZUL] * 2 + [CINZA] * 4, 1.35)
    dois = sum(list(PAISES.values())[:2]) / total * 100
    salvar(fig, "vendas_pais", "Estados Unidos e Austrália somam quase dois terços das vendas",
           f"Os dois países respondem por {br(dois)}% de US$ {br(total / 1e6, 2)} milhões", FONTE)


def categorias() -> None:
    fig, eixos = plt.subplots(1, 2, figsize=(10, 3.9), layout="constrained")
    for ax, (nome, valores) in zip(eixos, CATEGORIAS.items()):
        variacao = (valores[1] / valores[0] - 1) * 100
        barras_v(ax, ["2007", "2008 (jan–jul)"], valores, [f"US$ {br(v / 1e6, 2)} mi" for v in valores],
                 [CINZA, AZUL], 1.2)
        ax.set_title(f"{nome}: {'+' if variacao > 0 else '−'}{br(abs(variacao))}%", loc="left", fontsize=10.5, color=TINTA)
    salvar(fig, "categorias_ano", "Em sete meses, 2008 já supera 2007 em acessórios e quase empata em bicicletas",
           "Resultado do conjunto nomeado [Bikes and Accessories]. As escalas dos painéis são diferentes", FONTE)


def main() -> None:
    plt.switch_backend("Agg")
    paises()
    categorias()


if __name__ == "__main__":
    main()
