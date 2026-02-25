
# -*- coding: utf-8 -*-
"""
Funding Rate Arbitrage Paper - Version Académique Complète v7
Février 2026
"""

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib.colors import HexColor, black
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, Image
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT, TA_RIGHT
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import os
import pickle

# Dictionnaire global pour stocker les numéros de page réels
PAGE_NUMBERS = {}

# Police UTF-8
if os.path.exists('/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf'):
    pdfmetrics.registerFont(TTFont('DejaVuSerif', '/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf'))
    pdfmetrics.registerFont(TTFont('DejaVuSerif-Bold', '/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'))
    pdfmetrics.registerFont(TTFont('DejaVuSerif-Italic', '/usr/share/fonts/truetype/dejavu/DejaVuSerif-Italic.ttf'))
    FONT_REGULAR = 'DejaVuSerif'
    FONT_BOLD = 'DejaVuSerif-Bold'
    FONT_ITALIC = 'DejaVuSerif-Italic'
else:
    FONT_REGULAR = 'Times-Roman'
    FONT_BOLD = 'Times-Bold'
    FONT_ITALIC = 'Times-Italic'

doc = SimpleDocTemplate(
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "funding_rate_arbitrage_paper.pdf"),
    pagesize=A4,
    rightMargin=2.5*cm, leftMargin=2.5*cm,
    topMargin=2.5*cm, bottomMargin=2.5*cm
)

BLACK = black
DARK_GRAY = HexColor("#333333")
GRAY = HexColor("#666666")

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name='PaperTitle', fontSize=15, textColor=BLACK, spaceAfter=10, alignment=TA_CENTER, fontName=FONT_BOLD, leading=19))
styles.add(ParagraphStyle(name='PaperSubtitle', fontSize=11, textColor=DARK_GRAY, spaceAfter=25, alignment=TA_CENTER, fontName=FONT_ITALIC))
styles.add(ParagraphStyle(name='Author', fontSize=11, textColor=BLACK, spaceBefore=10, spaceAfter=8, alignment=TA_CENTER, fontName=FONT_REGULAR))
styles.add(ParagraphStyle(name='AbstractTitle', fontSize=11, textColor=BLACK, spaceBefore=25, spaceAfter=10, alignment=TA_CENTER, fontName=FONT_BOLD))
styles.add(ParagraphStyle(name='Abstract', fontSize=10, textColor=BLACK, alignment=TA_JUSTIFY, fontName=FONT_ITALIC, leftIndent=1*cm, rightIndent=1*cm, leading=14, spaceAfter=15))
styles.add(ParagraphStyle(name='SectionHeader', fontSize=12, textColor=BLACK, spaceBefore=20, spaceAfter=12, fontName=FONT_BOLD, alignment=TA_LEFT))
styles.add(ParagraphStyle(name='SubsectionHeader', fontSize=11, textColor=BLACK, spaceBefore=16, spaceAfter=10, fontName=FONT_BOLD, alignment=TA_LEFT))
styles.add(ParagraphStyle(name='Body', fontSize=10, textColor=BLACK, alignment=TA_JUSTIFY, fontName=FONT_REGULAR, leading=14, spaceAfter=10, firstLineIndent=0.5*cm))
styles.add(ParagraphStyle(name='FirstPara', fontSize=10, textColor=BLACK, alignment=TA_JUSTIFY, fontName=FONT_REGULAR, leading=14, spaceAfter=10, firstLineIndent=0))
styles.add(ParagraphStyle(name='Equation', fontSize=10, alignment=TA_CENTER, spaceBefore=8, spaceAfter=8, fontName=FONT_ITALIC, textColor=BLACK))
styles.add(ParagraphStyle(name='TableTitle', fontSize=9, textColor=BLACK, spaceBefore=14, spaceAfter=6, fontName=FONT_BOLD, alignment=TA_LEFT))
styles.add(ParagraphStyle(name='TableNotes', fontSize=8, textColor=GRAY, spaceBefore=4, spaceAfter=12, fontName=FONT_ITALIC, alignment=TA_LEFT))
styles.add(ParagraphStyle(name='Keywords', fontSize=10, textColor=BLACK, spaceBefore=10, spaceAfter=10, fontName=FONT_REGULAR, alignment=TA_LEFT, leftIndent=1*cm, rightIndent=1*cm))
styles.add(ParagraphStyle(name='FigCaption', fontSize=9, textColor=BLACK, spaceBefore=6, spaceAfter=14, fontName=FONT_ITALIC, alignment=TA_CENTER))

FIG_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'figures')
PAGE_WIDTH = A4[0] - 5*cm  # usable width

# Styles for definition table cells
styles.add(ParagraphStyle(name='DefTerm', fontSize=7.5, textColor=BLACK, fontName=FONT_BOLD, leading=10))
styles.add(ParagraphStyle(name='DefText', fontSize=7.5, textColor=BLACK, fontName=FONT_REGULAR, leading=10, alignment=TA_JUSTIFY))
styles.add(ParagraphStyle(name='DefHeader', fontSize=7.5, textColor=BLACK, fontName=FONT_BOLD, leading=10))

def add_figure(story, filename, caption, width=None):
    path = os.path.join(FIG_DIR, filename)
    if not os.path.exists(path):
        story.append(Paragraph(f"[Figure manquante : {filename}]", styles['Body']))
        return
    if width is None:
        width = PAGE_WIDTH
    story.append(Spacer(1, 0.3*cm))
    story.append(Image(path, width=width, height=width*0.55))
    story.append(Paragraph(caption, styles['FigCaption']))

def create_table(data, col_widths, font_size=8):
    table = Table(data, colWidths=col_widths)
    table.setStyle(TableStyle([
        ('FONTNAME', (0, 0), (-1, 0), FONT_BOLD),
        ('FONTNAME', (0, 1), (-1, -1), FONT_REGULAR),
        ('FONTSIZE', (0, 0), (-1, -1), font_size),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('ALIGN', (0, 0), (0, -1), 'LEFT'),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('LINEABOVE', (0, 0), (-1, 0), 1, BLACK),
        ('LINEBELOW', (0, 0), (-1, 0), 0.5, BLACK),
        ('LINEBELOW', (0, -1), (-1, -1), 1, BLACK),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 5),
        ('TOPPADDING', (0, 0), (-1, -1), 5),
    ]))
    return table

def add_toc_entry(text, level=0):
    """Ajoute une entrée dans la table des matières"""
    return Paragraph(f'<a name="{text}"/>{text}', styles['SectionHeader'] if level == 0 else styles['SubsectionHeader'])

story = []

# =============================================================================
# PAGE DE TITRE
# =============================================================================
story.append(Spacer(1, 1.5*cm))
story.append(Paragraph(
    "Arbitrage de Funding Rate sur les Perpetual Futures :<br/>Analyse Empirique Multi-Cycles et Yield Stacking",
    styles['PaperTitle']
))
story.append(Paragraph("De la stratégie delta-neutre naïve au modèle Ethena", styles['PaperSubtitle']))
story.append(Paragraph("Février 2026", styles['Author']))
story.append(Paragraph("Résumé", styles['AbstractTitle']))

story.append(Paragraph(
    "Cet article examine la stratégie d'arbitrage de funding rate sur les contrats perpétuels "
    "de cryptomonnaies. Nous analysons six années de données (2020-2026) couvrant cinq cycles de marché "
    "distincts pour évaluer la profitabilité d'une position delta-neutre qui capte les paiements de funding "
    "tout en restant isolée des mouvements de prix. La question centrale : peut-on améliorer les rendements "
    "en 'timant le marché' avec du machine learning (Hidden Markov Model) plutôt que de rester investi "
    "en permanence ?",
    styles['Abstract']
))

story.append(Paragraph(
    "Nos résultats démontrent trois conclusions principales. <b>Premièrement</b>, la stratégie buy-and-hold "
    "(sans timing) est cycliquement profitable : le funding rate moyen atteint +14.14% annualisé sur ETH "
    "et +11.78% sur BTC, générant un rendement net de +7.67%/an (Sharpe 9.39) pour ETH après coût d'emprunt. "
    "Cependant, la période récente 2024-25 montre un funding rate (~3.8%) inférieur au coût d'emprunt (~4.5%), "
    "rendant la stratégie temporairement non profitable. <b>Deuxièmement</b>, le timing de marché par HMM "
    "détruit systématiquement de la valeur : les tests statistiques sur 11 périodes out-of-sample montrent "
    "une sous-performance significative (t=-4.01, p<0.001). <b>Troisièmement</b>, le yield stacking "
    "(substitution de l'ETH spot par du stETH staké) transforme le rendement en +11.17%/an (Sharpe 13.68), "
    "générant un excess return de +4.94% au-dessus des T-Bills.",
    styles['Abstract']
))
story.append(Paragraph("<b>Classification JEL :</b> G13, G14, G23", styles['Keywords']))
story.append(PageBreak())

# =============================================================================
# TABLE DES MATIÈRES
# =============================================================================
story.append(Paragraph("Table des matières", styles['AbstractTitle']))
story.append(Spacer(1, 0.5*cm))

# Style pour la table des matières
toc_main = ParagraphStyle(name='TOCMain', fontSize=10, fontName=FONT_BOLD, leading=14,
                          spaceBefore=3, spaceAfter=1, leftIndent=0)
toc_sub = ParagraphStyle(name='TOCSub', fontSize=9, fontName=FONT_REGULAR, leading=12,
                         spaceBefore=1, spaceAfter=1, leftIndent=20)
toc_page = ParagraphStyle(name='TOCPage', fontSize=10, fontName=FONT_REGULAR, leading=14,
                          alignment=TA_RIGHT)

# Fonction helper pour créer les lignes du TOC (2 colonnes : titre et page)
def toc_line(text, page, anchor, style):
    return [
        Paragraph(f'<link href="#{anchor}">{text}</link>', style),
        Paragraph(str(page), toc_page)
    ]

# Tableau de la table des matières
toc_data = [
    toc_line('<b>1. Introduction</b>', 3, 'section1', toc_main),
    toc_line('1.1 Définitions clés', 3, 'section1-1', toc_sub),
    toc_line('<b>2. Contexte de marché</b>', 5, 'section2', toc_main),
    toc_line('2.2 Cycles de marché crypto 2020-2026', 5, 'section2-2', toc_sub),
    toc_line('<b>3. Revue de littérature</b>', 6, 'section3', toc_main),
    toc_line('3.1 Carry trades et primes de risque', 6, 'section3-1', toc_sub),
    toc_line('3.2 Modèles à changement de régime', 7, 'section3-2', toc_sub),
    toc_line('3.3 Microstructure des marchés crypto', 7, 'section3-3', toc_sub),
    toc_line('3.4 Basis trading et DeFi', 7, 'section3-4', toc_sub),
    toc_line('<b>4. Mécanisme de funding rate</b>', 8, 'section4', toc_main),
    toc_line('4.1 Fondements théoriques', 8, 'section4-1', toc_sub),
    toc_line('4.2 Biais structurel du marché', 8, 'section4-2', toc_sub),
    toc_line('4.3 Anatomie d\'une position delta-neutre', 9, 'section4-3', toc_sub),
    toc_line('<b>5. Méthodologie</b>', 10, 'section5', toc_main),
    toc_line('5.1 Données', 10, 'section5-1', toc_sub),
    toc_line('5.2 Spécification du Hidden Markov Model', 11, 'section5-2', toc_sub),
    toc_line('5.3 Probabilités filtrées (forward-only)', 13, 'section5-3', toc_sub),
    toc_line('5.4 Validation walk-forward', 14, 'section5-4', toc_sub),
    toc_line('5.5 Tests statistiques', 14, 'section5-5', toc_sub),
    toc_line('5.6 Équations du backtest', 16, 'section5-6', toc_sub),
    toc_line('<b>6. Résultats empiriques</b>', 18, 'section6', toc_main),
    toc_line('6.1 Analyse sur un an (2025-2026)', 18, 'section6-1', toc_sub),
    toc_line('6.2 États HMM identifiés', 19, 'section6-2', toc_sub),
    toc_line('6.3 Walk-forward out-of-sample (6 ans)', 19, 'section6-3', toc_sub),
    toc_line('6.4 Performance par cycle de marché', 20, 'section6-4', toc_sub),
    toc_line('6.5 Grid search exploratoire', 20, 'section6-5', toc_sub),
    toc_line('6.6 Validation bootstrap', 21, 'section6-6', toc_sub),
    toc_line('<b>7. Yield stacking : le modèle Ethena</b>', 21, 'section7', toc_main),
    toc_line('7.1 Concept', 21, 'section7-1', toc_sub),
    toc_line('7.2 Décomposition économique', 22, 'section7-2', toc_sub),
    toc_line('7.3 Résultats yield-stacked', 23, 'section7-3', toc_sub),
    toc_line('7.4 Waterfall : du théorique au réaliste', 23, 'section7-4', toc_sub),
    toc_line('<b>8. Risques et analyse de sensibilité</b>', 24, 'section8', toc_main),
    toc_line('8.1 Risques de la position delta-neutre', 24, 'section8-1', toc_sub),
    toc_line('8.2 Risques du yield stacking', 24, 'section8-2', toc_sub),
    toc_line('8.3 Sensibilité au levier', 25, 'section8-3', toc_sub),
    toc_line('8.4 Sensibilité au taux d\'emprunt', 25, 'section8-4', toc_sub),
    toc_line('8.5 Allocation du capital', 26, 'section8-5', toc_sub),
    toc_line('<b>9. Discussion</b>', 26, 'section9', toc_main),
    toc_line('9.1 Interprétation des résultats', 26, 'section9-1', toc_sub),
    toc_line('9.2 Limites de l\'étude', 27, 'section9-2', toc_sub),
    toc_line('9.3 Comparaison avec la littérature', 27, 'section9-3', toc_sub),
    toc_line('9.4 Généralisabilité', 28, 'section9-4', toc_sub),
    toc_line('<b>10. Conclusion</b>', 28, 'section10', toc_main),
    toc_line('<b>Références</b>', 29, 'references', toc_main),
]

# Créer le tableau de la table des matières (2 colonnes)
toc_table = Table(toc_data, colWidths=[14*cm, 2*cm])
toc_table.setStyle(TableStyle([
    ('FONTNAME', (0, 0), (-1, -1), FONT_REGULAR),
    ('FONTSIZE', (0, 0), (-1, -1), 10),
    ('ALIGN', (0, 0), (0, -1), 'LEFT'),
    ('ALIGN', (1, 0), (1, -1), 'RIGHT'),
    ('VALIGN', (0, 0), (-1, -1), 'TOP'),
    ('TOPPADDING', (0, 0), (-1, -1), 1),
    ('BOTTOMPADDING', (0, 0), (-1, -1), 1),
    ('LEFTPADDING', (0, 0), (0, -1), 0),
    ('RIGHTPADDING', (1, 0), (1, -1), 0),
]))
story.append(toc_table)
story.append(PageBreak())

# =============================================================================
# PRÉAMBULE
# =============================================================================
story.append(Paragraph("Préambule", styles['AbstractTitle']))
story.append(Spacer(1, 0.3*cm))

story.append(Paragraph(
    "Le marché des contrats perpétuels (perpetual futures) constitue aujourd'hui l'épine dorsale des dérivés "
    "cryptomonnaies, représentant près de 78% du volume total depuis leur introduction par BitMEX en 2016. "
    "Contrairement aux futures traditionnels qui expirent à dates fixes, les perpetuals demeurent ouverts "
    "indéfiniment, soulevant ainsi une question centrale : comment maintenir l'alignement entre le prix du "
    "contrat dérivé et le prix spot de l'actif sous-jacent ? Sans mécanisme de convergence naturelle, le prix "
    "du perpetual pourrait théoriquement diverger significativement du spot, créant des distorsions de marché.",
    styles['FirstPara']
))

story.append(Paragraph(
    "La solution réside dans le funding rate, un mécanisme de paiement périodique (toutes les 8 heures sur "
    "Binance) échangé entre acheteurs (longs) et vendeurs (shorts). Lorsque la demande pour les positions "
    "longues excède celle des shorts, le prix du perpetual s'élève au-dessus du spot, générant un funding "
    "rate positif : les longs paient alors les shorts pour rééquilibrer le marché. Inversement, durant les "
    "marchés baissiers où les positions short dominent, le funding rate devient négatif. Ce mécanisme auto-régulateur "
    "maintient la convergence tout en créant une opportunité d'arbitrage structurelle.",
    styles['Body']
))

story.append(Paragraph(
    "L'arbitrage de funding rate consiste à construire une position delta-neutre en achetant l'actif au spot "
    "tout en vendant simultanément le perpetual correspondant. Cette combinaison isole le trader des mouvements "
    "directionnels du prix : si l'ETH s'apprécie de 10%, le gain de 10% sur la position spot est exactement "
    "compensé par la perte de 10% sur la position short au perpetual. Le profit provient exclusivement de "
    "l'encaissement du funding rate. Sur la période 2020-2026, ce taux moyen atteignait +14.14% annualisé "
    "pour l'ETH, suggérant un rendement théorique attractif comparable à celui d'obligations à haut rendement.",
    styles['Body']
))

story.append(Paragraph(
    "Toutefois, cette profitabilité brute doit être ajustée par le coût d'emprunt. Pour financer l'achat spot, "
    "le trader emprunte typiquement des USDT sur des plateformes DeFi comme Aave, supportant un taux variable "
    "qui s'établissait en moyenne à 5% sur la période. Le rendement net théorique s'établit donc autour de 9% "
    "annualisé (14.14% - 5%), avant prise en compte de la capital efficiency liée à l'effet de levier et des "
    "frais de transaction. Cette structure s'apparente économiquement à un carry trade classique : on emprunte "
    "à un taux pour investir dans un flux de rendement supérieur, en assumant le risque que ce différentiel "
    "s'inverse ou que les coûts d'emprunt explosent durant les périodes de stress.",
    styles['Body']
))

story.append(Paragraph(
    "La variabilité substantielle du funding rate, oscillant entre +30% durant le bull run de 2021 et -10% "
    "lors du crash de 2022, motive naturellement la question centrale de cette étude : peut-on améliorer "
    "les rendements par du market timing algorithmique, en n'investissant que durant les régimes de funding "
    "rate favorables ? Nous testons cette hypothèse en implémentant un Hidden Markov Model (HMM) à trois "
    "états latents, conçu pour détecter les régimes bull (funding rate élevé), neutre (modéré), et bear "
    "(négatif ou faible). La stratégie consiste à entrer en position uniquement lorsque le HMM identifie "
    "un régime bull, et à rester inactif autrement.",
    styles['Body']
))

story.append(Paragraph(
    "Nos résultats empiriques, validés sur 11 périodes out-of-sample via une méthodologie walk-forward rigoureuse, "
    "révèlent un constat contre-intuitif : le timing de marché par HMM détruit systématiquement de la valeur "
    "relative au simple buy-and-hold. Les tests statistiques avec correction Newey-West HAC pour autocorrélation "
    "montrent une sous-performance significative (t=-4.01, p<0.001). L'explication réside dans le lag de "
    "reconnaissance des régimes : lorsque le HMM détecte finalement qu'un régime bull est actif, le pic de "
    "funding rate est souvent déjà passé. Le coût d'opportunité de ne pas être investi durant les périodes "
    "de funding rate exceptionnellement élevées (parfois +25% durant quelques semaines) excède largement le "
    "bénéfice d'éviter les périodes négatives transitoires.",
    styles['Body']
))

story.append(Paragraph(
    "En revanche, nous identifions une source d'alpha robuste : le yield stacking. Cette approche consiste "
    "à substituer l'ETH spot par du stETH (ETH staké via le protocole Lido), ajoutant le rendement de staking "
    "Ethereum (~3% annualisé) au flux de funding rate. Contrairement au funding rate qui est scalé par la "
    "capital efficiency du levier, le staking yield s'applique à l'intégralité du collatéral, générant un "
    "rendement additionnel non corrélé aux cycles de marché. Cette stratégie, industrialisée par Ethena Labs "
    "avec près de 5 milliards de dollars de TVL en 2025, transforme le rendement net de +7.67% (buy-and-hold "
    "pur) à +11.17% annualisé, générant un excess return de +4.94% au-dessus des T-Bills après ajustement "
    "pour tous les coûts et risques.",
    styles['Body']
))

story.append(Paragraph(
    "Le reste de ce document détaille la méthodologie empirique (walk-forward validation, corrections statistiques "
    "Newey-West HAC et block bootstrap), présente les résultats chiffrés sur six années couvrant cinq cycles "
    "de marché distincts, analyse les mécanismes d'échec du timing HMM, et valide la robustesse du yield "
    "stacking comme seule stratégie d'amélioration significative des rendements.",
    styles['Body']
))

story.append(PageBreak())

# =============================================================================
# 1. INTRODUCTION
# =============================================================================
story.append(Paragraph('<a name="section1"/>1. Introduction', styles['SectionHeader']))

story.append(Paragraph(
    "Le marché des dérivés sur cryptomonnaies s'est imposé comme l'un des segments les plus "
    "dynamiques des marchés financiers mondiaux. Au cœur de cette transformation se trouve "
    "le contrat perpetual futures, une innovation introduite par BitMEX en 2016 (Hayes, 2016) "
    "qui représente aujourd'hui près de 78% du volume total des dérivés crypto. Contrairement "
    "aux futures traditionnels, les perpetuals n'expirent jamais et utilisent un mécanisme de "
    "funding rate pour maintenir l'alignement avec le prix spot.",
    styles['FirstPara']
))

story.append(Paragraph(
    "Ce mécanisme crée une opportunité théorique d'arbitrage : construire des positions delta-neutres "
    "qui capturent les paiements de funding tout en restant isolées des mouvements directionnels. "
    "Structurellement, cette stratégie s'apparente à un carry trade (Koijen et al., 2018) : on "
    "emprunte à un taux (borrow) pour capter un flux (funding rate). La littérature sur les carry "
    "trades FX montre que ces rendements compensent un risque de crash (Brunnermeier et al., 2009) "
    "et sont liés aux facteurs de risque macroéconomiques (Lustig & Verdelhan, 2007).",
    styles['Body']
))

story.append(Paragraph(
    "L'hypothèse centrale testée dans cet article est que les régimes de funding rate sont "
    "détectables par un Hidden Markov Model et exploitables via du market timing. L'hypothèse "
    "nulle est que le funding rate suit un processus suffisamment persistant pour que le "
    "buy-and-hold domine tout market timing, c'est-à-dire que le coût d'opportunité de la "
    "non-participation aux périodes de FR positif excède le gain d'évitement des périodes négatives.",
    styles['Body']
))

story.append(Paragraph(
    "Nos contributions sont les suivantes : (1) une analyse empirique sur six années couvrant "
    "cinq cycles de marché distincts, (2) une méthodologie corrigeant les biais de look-ahead "
    "(probabilités HMM forward-only) et d'autocorrélation (Newey-West HAC), (3) la démonstration "
    "que le timing HMM détruit de la valeur (t=-4.01, p<0.001), et (4) la validation empirique "
    "du yield stacking comme seule source d'alpha additionnelle (+4.94% excess return).",
    styles['Body']
))

# ---- 1.1 Définitions clés ----
story.append(Paragraph('<a name="section1-1"/>1.1 Définitions clés', styles['SubsectionHeader']))

story.append(Paragraph(
    "Cette section regroupe les définitions nécessaires à la compréhension de l'article, "
    "organisées en trois catégories.",
    styles['FirstPara']
))

# Style for definitions: one per paragraph, compact spacing
styles.add(ParagraphStyle(name='Def', fontSize=10, textColor=BLACK, alignment=TA_JUSTIFY,
           fontName=FONT_REGULAR, leading=14, spaceBefore=2, spaceAfter=2))

# --- A. Infrastructure crypto & DeFi ---
story.append(Paragraph("<b>A. Infrastructure crypto et DeFi</b>", styles['Body']))

for term, defn in [
    ("Perpetual futures (perps)",
     "Contrats dérivés sans date d'expiration, indexés sur le prix d'un actif sous-jacent. "
     "Introduits par BitMEX en 2016, ils représentent ~78% du volume des dérivés crypto. "
     "L'absence d'expiration est compensée par le mécanisme de funding rate."),
    ("Funding Rate (FR)",
     "Paiement périodique (toutes les 8h sur Binance) échangé entre acheteurs (longs) et "
     "vendeurs (shorts) d'un perpetual. Quand FR &gt; 0, les longs paient les shorts ; quand "
     "FR &lt; 0, l'inverse. Ce mécanisme ancre le prix du perpetual au prix spot."),
    ("Spot",
     "Marché où les actifs sont achetés et livrés immédiatement, par opposition aux marchés "
     "dérivés. Le prix spot est le prix de référence auquel le perpetual doit converger."),
    ("CEX / DEX",
     "Centralized Exchange (ex. Binance, OKX) : plateforme centralisée détenant les fonds "
     "des clients. Decentralized Exchange (ex. Hyperliquid, dYdX) : protocole pair-à-pair "
     "sur blockchain sans dépositaire central."),
    ("Stablecoin (USDT)",
     "Cryptomonnaie dont le prix est indexé sur une monnaie fiat (1 USDT ~ 1 USD). Sert de "
     "collatéral et d'unité de compte sur les marchés dérivés."),
    ("DeFi",
     "Decentralized Finance : ensemble de protocoles financiers déployés sur blockchain "
     "(prêt, emprunt, échange, staking) fonctionnant sans intermédiaire via des smart contracts."),
    ("Smart contract",
     "Programme autonome déployé sur une blockchain, exécutant automatiquement des règles "
     "financières prédéfinies. Risque de bug ou d'exploit (ex. Euler 197M$, Mango 114M$)."),
    ("Aave",
     "Protocole DeFi de prêt/emprunt sur Ethereum. Permet d'emprunter des USDT à taux "
     "variable, constituant le coût d'emprunt (borrow cost) de la stratégie étudiée."),
    ("Lido / stETH",
     "Lido est un protocole de liquid staking : l'utilisateur dépose de l'ETH et reçoit du "
     "stETH, un token représentant cet ETH staké qui génère un rendement (~2.8-3.5%/an). "
     "Le stETH reste liquide et utilisable comme collatéral."),
    ("Ethena / USDe",
     "Protocole émettant le stablecoin USDe via une position delta-neutre : collatéral en "
     "stETH + short perpetual. Il industrialise le yield stacking étudié dans cet article "
     "(~5 Mds$ de TVL en 2025)."),
    ("TVL",
     "Total Value Locked : valeur totale des actifs déposés dans un protocole DeFi, mesurant "
     "sa taille et la confiance qui lui est accordée."),
    ("Open interest",
     "Nombre total de contrats dérivés ouverts (non clôturés) à un instant donné. Un open "
     "interest élevé indique un marché liquide mais aussi un risque de liquidation en cascade."),
]:
    story.append(Paragraph(f"<b>{term}</b> - {defn}", styles['Def']))

# --- B. Concepts de trading et de finance ---
story.append(Paragraph("<b>B. Concepts de trading et de finance</b>", styles['Body']))

for term, defn in [
    ("Arbitrage",
     "Stratégie exploitant un écart de prix entre deux marchés ou instruments pour générer "
     "un profit sans risque théorique. En pratique, l'arbitrage de FR comporte des risques "
     "résiduels (basis, liquidation, contrepartie)."),
    ("Carry trade",
     "Stratégie consistant à emprunter à un taux bas pour investir dans un actif offrant un "
     "rendement supérieur. L'arbitrage de FR est structurellement un carry trade : on emprunte "
     "des USDT (coût ~4.5%/an) pour capter le funding rate. <b>Analogie FX :</b> Emprunter en "
     "JPY à 0.5% pour investir en AUD à 5% donne théoriquement +4.5%, mais le risque est que le "
     "JPY s'apprécie soudainement, effaçant tous les gains (JPY carry unwind de 1998)."),
    ("Delta-neutre",
     "Position dont la sensibilité nette au prix de l'actif sous-jacent est nulle. Obtenue "
     "ici en combinant un long spot (delta +1) et un short perpetual (delta -1). Seul le FR "
     "et les coûts déterminent le PnL. <b>Exemple :</b> Achetez 1 ETH à 4000$ au spot et vendez "
     "1 ETH à 4000$ au perpetual. Si l'ETH monte à 4400$ (+10%), vous gagnez +400$ au spot mais "
     "perdez -400$ au perpetual -&gt; PnL directionnel = 0. Vous encaissez uniquement le funding rate."),
    ("Yield stacking",
     "Superposition de sources de rendement sur un même collatéral : remplacer l'ETH spot par "
     "du stETH pour cumuler le staking yield (~3.5%/an) et le funding rate, améliorant la "
     "rentabilité nette de la position."),
    ("Levier (leverage)",
     "Ratio entre l'exposition notionnelle et le capital engagé. À levier 2x, 100$ de capital "
     "contrôlent 200$ de notionnel. Augmente les rendements mais aussi le risque de liquidation."),
    ("Capital efficiency",
     "Fraction du capital effectivement exposée au rendement : eta = L/(L+1) pour un levier L. "
     "À 1x, seulement 50% du capital est productif ; à 2x, 67%. Le rendement réaliste est "
     "le rendement théorique multiplié par eta. <b>Exemple :</b> Avec 10,000$ et levier 2x, vous "
     "empruntez 10,000$ supplémentaires pour acheter 5 ETH (20,000$). Mais 10,000$ restent bloqués "
     "en collatéral. Capital productif = 20,000$ sur un total de 30,000$ -&gt; eta = 67%. Si le FR est "
     "+14%, le rendement réaliste est 14% x 67% = 9.4%."),
    ("Liquidation",
     "Clôture forcée d'une position à effet de levier lorsque la marge tombe sous le seuil "
     "de maintenance. Se produit si le prix du sous-jacent dévie suffisamment (ex. ~50% à 2x). "
     "Peut déclencher des cascades sur le marché."),
    ("ADL",
     "Auto-deleveraging : mécanisme d'exchange réduisant de force les positions les plus "
     "profitables pour couvrir les pertes des positions liquidées, quand le fonds d'assurance "
     "est insuffisant."),
    ("Margin (marge)",
     "Collatéral déposé pour maintenir une position à effet de levier ouverte. La marge "
     "initiale est le dépôt requis à l'ouverture ; la marge de maintenance est le minimum "
     "pour éviter la liquidation."),
    ("Basis risk",
     "Risque lié à l'écart entre le prix spot et le prix du perpetual (la base). Cet écart "
     "fluctue et peut créer des pertes temporaires même sur une position théoriquement "
     "delta-neutre. Impact estimé : +/-1-3% sur un an."),
    ("Slippage",
     "Écart entre le prix théorique attendu d'un ordre et son prix réel d'exécution, dû à "
     "la profondeur limitée du carnet d'ordres. S'amplifie en période de volatilité et pour "
     "les ordres de grande taille."),
    ("PnL",
     "Profit and Loss : gain ou perte d'une position ou stratégie, exprimé en valeur absolue "
     "ou en pourcentage du capital engagé."),
    ("Sharpe ratio",
     "Rendement excédentaire annualisé divisé par la volatilité annualisée : "
     "SR = (r - r_f) / sigma. Mesure le rendement obtenu par unité de risque. "
     "Un Sharpe &gt; 1 est considéré bon, &gt; 2 excellent."),
    ("Maximum drawdown (MaxDD)",
     "Pire perte cumulative depuis un pic d'equity jusqu'au creux suivant. Mesure le risque "
     "extrême d'une stratégie."),
    ("Rebalancing",
     "Rééquilibrage périodique ou dynamique de la position pour maintenir la neutralité delta "
     "lorsque le prix du sous-jacent dévie. Chaque rebalancement engendre des frais de trading."),
]:
    story.append(Paragraph(f"<b>{term}</b> - {defn}", styles['Def']))

# --- C. Méthodes statistiques et machine learning ---
story.append(Paragraph("<b>C. Méthodes statistiques et machine learning</b>", styles['Body']))

for term, defn in [
    ("Hidden Markov Model (HMM)",
     "Modèle probabiliste à états latents (non observables) où les transitions entre états "
     "suivent une chaîne de Markov, et chaque état génère des observations selon une "
     "distribution propre. Utilisé ici pour détecter les régimes de funding rate "
     "(high, neutral, low)."),
    ("Régime",
     "État latent du marché identifié par le HMM, caractérisé par une distribution de FR "
     "distincte. L'hypothèse est que le marché oscille entre régimes (bullish/high FR, neutre, "
     "bearish/low FR) de manière non directement observable."),
    ("Autocorrélation (ACF)",
     "Corrélation d'une série temporelle avec ses propres valeurs passées à un décalage donné. "
     "ACF(1) = corrélation entre r_t et r_{t-1}. Une ACF élevée (0.42-0.53 pour le FR) indique "
     "une persistance des régimes et invalide l'hypothèse i.i.d."),
    ("Look-ahead bias",
     "Biais d'anticipation survenant quand un modèle utilise des informations futures non "
     "disponibles au moment de la décision. Corrigé ici par des probabilités filtrées "
     "forward-only (algorithme forward sans backward pass)."),
    ("Out-of-sample (OOS)",
     "Données non vues pendant l'entraînement du modèle. Seules les performances OOS sont "
     "valides pour évaluer le pouvoir prédictif réel d'une stratégie."),
    ("Walk-forward",
     "Méthode de validation temporelle : le modèle est entraîné sur une fenêtre passée "
     "croissante (expanding window), puis testé sur la fenêtre suivante, avec un gap entre "
     "train et test pour éviter la contamination par autocorrélation."),
    ("Grid search",
     "Exploration systématique d'un espace de paramètres (ici : 3 états x 5 seuils x 5 filtres "
     "x 5 durées = 375 combinaisons par actif) pour identifier la configuration optimale. "
     "Résultat in-sample, donc potentiellement surajusté."),
    ("Newey-West HAC",
     "Estimateur de variance robuste à l'hétéroscédasticité et à l'autocorrélation "
     "(Newey &amp; West, 1987). Produit des erreurs standard et des t-tests valides quand les "
     "résidus sont corrélés, ce qui est le cas pour les PnL de stratégies de FR."),
    ("Block bootstrap",
     "Rééchantillonnage par blocs circulaires (Politis &amp; Romano, 1994) préservant la "
     "structure d'autocorrélation de la série originale. Utilisé ici avec blocs de 63 périodes "
     "(21 jours) et 5 000 réplications pour construire des intervalles de confiance."),
    ("Durbin-Watson",
     "Statistique testant l'autocorrélation des résidus. DW ~ 2 indique l'absence "
     "d'autocorrélation ; DW &lt; 1 (comme 0.59 pour le PnL HMM ETH) signale une forte "
     "autocorrélation positive, réduisant la taille effective de l'échantillon."),
    ("Skewness / Kurtosis",
     "Skewness (asymétrie) mesure la dissymétrie de la distribution ; une valeur négative "
     "indique une queue gauche épaisse (risque de pertes extrêmes). Kurtosis (aplatissement) "
     "mesure l'épaisseur des queues ; une valeur &gt; 3 signale des queues plus lourdes qu'une "
     "gaussienne (ex. SOL : 179)."),
    ("Market timing",
     "Stratégie consistant à entrer et sortir de positions en fonction de signaux prédictifs, "
     "par opposition au buy-and-hold. Le coût d'opportunité de la non-participation est le "
     "risque principal de cette approche."),
    ("Buy-and-hold (B&amp;H)",
     "Stratégie passive consistant à maintenir la position ouverte en permanence, sans "
     "tentative de timing. Sert de benchmark pour évaluer la valeur ajoutée du HMM."),
]:
    story.append(Paragraph(f"<b>{term}</b> - {defn}", styles['Def']))

# =============================================================================
# 2. CONTEXTE DE MARCHÉ
# =============================================================================
story.append(Paragraph('<a name="section2"/>2. Contexte de marché', styles['SectionHeader']))

story.append(Paragraph(
    "Selon CoinGecko (2024), les dix plus grandes plateformes centralisées ont traité 58.5 "
    "trillions de dollars de volume sur les perpetual futures en 2024. Le tableau 1 résume "
    "les principales statistiques du marché.",
    styles['FirstPara']
))

story.append(Paragraph("Tableau 1 : Statistiques du marché des dérivés crypto (2024-2025)", styles['TableTitle']))
table1_data = [
    ["Indicateur", "Valeur", "Période", "Source"],
    ["Volume perpetual futures (Top 10 CEX)", "58.5 T$", "2024", "CoinGecko"],
    ["Volume quotidien moyen dérivés", "24.6 Mds$", "T3 2025", "AMINA Bank"],
    ["Open interest futures Bitcoin", "16.3 Mds$", "2025", "CoinGlass"],
    ["Part des perpetuals dans les dérivés", "78%", "2025", "AMINA Bank"],
]
story.append(create_table(table1_data, [5.5*cm, 2.8*cm, 2.2*cm, 3*cm]))
story.append(Paragraph("Note : T$ = trillions de dollars. Mds$ = milliards de dollars.", styles['TableNotes']))

story.append(Paragraph(
    "Binance domine avec 35.7% de part de marché. Le segment décentralisé progresse rapidement, "
    "avec Hyperliquid capturant 73% du volume DEX (AMINA Bank, 2025). Cette concentration pose "
    "des risques de contrepartie significatifs, comme l'a démontré l'effondrement de FTX en "
    "novembre 2022 (8 milliards de dollars de fonds clients perdus).",
    styles['Body']
))

# --- 2.2 Cycles de marché 2020-2026 ---
story.append(Paragraph('<a name="section2-2"/>2.2 Cycles de marché crypto 2020-2026', styles['SubsectionHeader']))

story.append(Paragraph(
    "Le funding rate n'est pas constant : il suit les cycles de marché crypto. Comprendre ces cycles "
    "est essentiel pour interpréter nos résultats. Les six années d'étude couvrent cinq phases distinctes :",
    styles['FirstPara']
))

story.append(Paragraph("Tableau 2 : Historique des funding rates par cycle de marché", styles['TableTitle']))
table2_cycles = [
    ["Période", "Événement clé", "FR ETH moyen", "Contexte du marché"],
    ["2020", "Post-COVID recovery", "~12%", "DeFi Summer, début du bull run, taux stables"],
    ["2021", "Bull run ATH", "+18-25%", "FOMO massif, longs dominants, pic historique"],
    ["2022", "Crash Luna/FTX", "-5% à +2%", "Longs liquidés, shorts dominants, crise"],
    ["2023", "Recovery", "~8%", "Retour progressif de la confiance"],
    ["2024-25", "Normalisation", "+3-4%", "FR < borrow, stratégie non profitable"],
]
story.append(create_table(table2_cycles, [2.2*cm, 3.5*cm, 2.8*cm, 5*cm], font_size=7.5))

story.append(Paragraph(
    "<b>Pourquoi ces variations ?</b> Le funding rate reflète le déséquilibre entre acheteurs (longs) "
    "et vendeurs (shorts) sur le marché perpetual. Durant un bull run (2021), tout le monde veut acheter "
    "avec levier -&gt; FR explose (+25%). Durant un crash (2022), les longs sont liquidés massivement -&gt; FR devient "
    "négatif (les shorts paient les longs pour maintenir l'équilibre).",
    styles['Body']
))

story.append(Paragraph(
    "<b>Implication pour l'étude :</b> Nos résultats sur 6 ans montrent un FR moyen de +14.14%, mais ce "
    "chiffre masque une hétérogénéité extrême. La période récente 2024-25 (+3.82%) est atypiquement basse, "
    "rendant la stratégie temporairement non profitable. Cela explique pourquoi le buy-and-hold sur 6 ans "
    "est rentable (+7.67% net) alors que la fenêtre récente ne l'est pas (-0.64% net).",
    styles['Body']
))

story.append(Paragraph(
    "<b>Lesson clé :</b> Le funding rate arbitrage est <u>cycliquement profitable</u>, pas <u>toujours "
    "profitable</u>. Durant les bull markets (2020-2021), les rendements sont exceptionnels (+15-20% net). "
    "Durant les marchés normalisés (2024-25), la stratégie devient marginale voire perdante. Le market timing "
    "par HMM tente de résoudre ce problème en détectant les cycles, mais échoue (section 6).",
    styles['Body']
))

# =============================================================================
# 3. REVUE DE LITTÉRATURE
# =============================================================================
story.append(Paragraph('<a name="section3"/>3. Revue de littérature', styles['SectionHeader']))

story.append(Paragraph('<a name="section3-1"/>3.1 Carry trades et primes de risque', styles['SubsectionHeader']))

story.append(Paragraph(
    "<b>Explication intuitive :</b> En finance classique, un carry trade consiste à emprunter dans une "
    "devise à faible taux d'intérêt (ex: JPY à 0.5%) pour investir dans une devise à haut rendement "
    "(ex: AUD à 5%). Le gain théorique est de 4.5% annualisé. Le risque : si le JPY s'apprécie soudainement "
    "(par exemple durant une crise), tous les gains sont effacés en quelques jours. C'est ce qui s'est "
    "produit lors du 'JPY carry unwind' de 1998 et 2007.",
    styles['FirstPara']
))

story.append(Paragraph(
    "Notre stratégie de funding rate arbitrage est structurellement identique : nous 'empruntons' via "
    "le borrow rate Aave (~5%) pour 'investir' dans le funding rate (~14%). Le risque est que le FR "
    "devienne négatif ou que les coûts d'emprunt explosent durant une crise (comme en mars 2020 où "
    "les taux Aave ont atteint 12-15%).",
    styles['Body']
))

story.append(Paragraph(
    "La littérature académique sur les carry trades FX est directement pertinente pour notre étude. "
    "Brunnermeier et al. (2009) montrent que les rendements du carry compensent un risque de crash : "
    "le carry FX fonctionne 90% du temps mais perd massivement durant les 10% restants (crashes). "
    "Lustig & Verdelhan (2007) et Lustig et al. (2011) démontrent que ces rendements sont liés aux "
    "facteurs de risque macroéconomiques, pas à de l'arbitrage pur. Koijen et al. (2018) généralisent "
    "ce 'carry factor' à toutes les classes d'actifs (actions, obligations, commodités). Burnside et al. "
    "(2011a, 2011b) montrent que les rendements du carry FX ne sont pas entièrement explicables par "
    "les peso problems (risques de catastrophes rares).",
    styles['Body']
))
 
story.append(Paragraph(
    "Le FR crypto est un carry trade émergent avec les mêmes risques structurels (crashes "
    "lors des unwinds, risque de contrepartie) mais sans le cadre institutionnel des marchés "
    "FX. Notre contribution est de documenter empiriquement que le rendement du FR est "
    "essentiellement une prime de risque, pas de l'alpha exploitable par du timing.",
    styles['Body']
))

story.append(Paragraph('<a name="section3-2"/>3.2 Modèles à changement de régime', styles['SubsectionHeader']))

story.append(Paragraph(
    "<b>Explication intuitive :</b> Un Hidden Markov Model (HMM) suppose que le marché alterne entre "
    "des 'régimes' ou 'états cachés' distincts. Pensez-y comme la météo : il peut faire 'soleil' "
    "(FR élevé, +20%), 'nuageux' (FR moyen, +5%), ou 'pluie' (FR négatif, -10%). On ne voit pas "
    "directement l'état du ciel (c'est caché), mais on l'infère en regardant les données récentes "
    "(les 'observations' : valeurs du FR des derniers jours).",
    styles['FirstPara']
))

story.append(Paragraph(
    "L'idée du market timing par HMM : entrer dans la stratégie quand le modèle détecte un régime 'soleil' "
    "(bull market avec FR élevé), et sortir quand il détecte un régime 'pluie' (bear market avec FR négatif). "
    "En théorie, cela devrait améliorer les rendements en évitant les périodes perdantes.",
    styles['Body']
))

story.append(Paragraph(
    "<b>Cependant, notre étude montre que cela échoue systématiquement.</b> Pourquoi ? Parce que les régimes "
    "sont reconnus trop tard : quand le HMM détecte enfin que nous sommes en 'pluie', le FR a déjà chuté. "
    "Et quand il détecte 'soleil', le pic de FR est souvent déjà passé. Le coût d'opportunité de ne PAS "
    "être investi durant les pics (+30% en 2021) excède largement le gain d'éviter les périodes négatives "
    "(-5% en 2022).",
    styles['Body']
))

story.append(Paragraph(
    "Les modèles HMM et regime-switching sont utilisés en finance depuis Hamilton (1989) qui les a appliqués "
    "aux récessions macroéconomiques. Ang & Bekaert (2002a, 2002b) les appliquent aux taux d'intérêt et à "
    "l'allocation internationale, montrant que les régimes existent mais sont difficiles à exploiter en "
    "temps réel. Guidolin & Timmermann (2007) étendent au cadre multivarié. Kim & Nelson (1999) fournissent "
    "le cadre méthodologique complet. Hardy (2001) les utilise en actuariat pour modéliser les rendements "
    "boursiers long terme.",
    styles['Body']
))

story.append(Paragraph(
    "Le FR crypto présente effectivement une structure de régime : autocorrélation forte (ACF 0.42-0.53), "
    "clusters visuels de FR positifs durant les bull runs et négatifs durant les crashes. Cela justifie "
    "théoriquement l'utilisation d'un HMM. Cependant, la littérature montre que les modèles de régime ne "
    "génèrent pas toujours d'alpha out-of-sample en raison du surajustement aux régimes passés. Nos résultats "
    "confirment empiriquement cette limite.",
    styles['Body']
))

story.append(Paragraph('<a name="section3-3"/>3.3 Microstructure des marchés crypto', styles['SubsectionHeader']))

story.append(Paragraph(
    "Makarov & Schoar (2020) documentent les opportunités d'arbitrage entre exchanges crypto "
    "et leur persistance. Liu & Tsyvinski (2021) caractérisent les facteurs de risque "
    "spécifiques aux cryptos. Alexander & Heck (2020) analysent spécifiquement les perpetual "
    "futures. La microstructure crypto diffère de TradFi : marchés 24/7, fragmentation, "
    "risque de contrepartie CEX. Le FR est un mécanisme unique sans équivalent direct en "
    "finance traditionnelle.",
    styles['FirstPara']
))

story.append(Paragraph('<a name="section3-4"/>3.4 Basis trading et DeFi', styles['SubsectionHeader']))

story.append(Paragraph(
    "Le basis trading classique (Cornell & French, 1983 ; Brennan & Schwartz, 1990) repose "
    "sur la convergence futures-spot à expiration. Les perpetuals n'ayant pas d'expiration, "
    "le FR remplace cette convergence. Werner et al. (2022) fournissent un cadre pour "
    "comprendre l'écosystème DeFi dans lequel s'inscrit le yield stacking.",
    styles['FirstPara']
))

# =============================================================================
# 4. MÉCANISME DE FUNDING RATE
# =============================================================================
story.append(Paragraph('<a name="section4"/>4. Mécanisme de funding rate', styles['SectionHeader']))

story.append(Paragraph('<a name="section4-1"/>4.1 Fondements théoriques', styles['SubsectionHeader']))

story.append(Paragraph(
    "Les perpetual futures n'ayant pas de date d'expiration, le funding rate sert de mécanisme "
    "de convergence vers le prix spot. Les paiements sont des transferts peer-to-peer entre "
    "traders ; la plateforme ne collecte pas ces paiements. Sur Binance, le funding est réglé "
    "toutes les 8 heures (00h, 08h, 16h UTC).",
    styles['FirstPara']
))

story.append(Paragraph("Paiement = Valeur Notionnelle x Funding Rate    (1)", styles['Equation']))

story.append(Paragraph("Tableau 2 : Mécanisme de funding rate", styles['TableTitle']))
table2_data = [
    ["Condition de marché", "Funding Rate", "Sens du paiement"],
    ["Prix Perp > Prix Spot", "Positif", "Longs paient Shorts"],
    ["Prix Perp < Prix Spot", "Négatif", "Shorts paient Longs"],
]
story.append(create_table(table2_data, [5*cm, 4*cm, 4.5*cm]))
story.append(Paragraph("Note : Le funding rate est généralement plafonné à +/-0.75% par période sur Binance.", styles['TableNotes']))

story.append(Paragraph('<a name="section4-2"/>4.2 Biais structurel du marché', styles['SubsectionHeader']))

story.append(Paragraph(
    "Théoriquement, le funding rate positif moyen reflète un biais long structurel du marché "
    "des perpetuals : les spéculateurs retail tendent à prendre des positions longues avec "
    "levier (demand for leverage), tandis que les market makers et arbitrageurs fournissent "
    "la contrepartie short. Ce déséquilibre offre-demande se traduit par un FR positif qui "
    "compense les shorts pour le risque de contrepartie et de liquidation. En période haussière "
    "(FOMO), ce biais s'amplifie ; en période bearish, il s'inverse lors des liquidation cascades.",
    styles['FirstPara']
))

story.append(Paragraph('<a name="section4-3"/>4.3 Anatomie d\'une position delta-neutre', styles['SubsectionHeader']))

story.append(Paragraph(
    "Le profit ou la perte (P&L) d'une position delta-neutre se décompose en cinq composantes. "
    "Expliquons-les une par une avec des exemples concrets :",
    styles['FirstPara']
))

story.append(Paragraph(
    "<b>1. PnL<sub>funding</sub></b> : Le gain principal de la stratégie. Toutes les 8 heures, vous recevez "
    "(ou payez) le funding rate si vous êtes short au perpetual. Sur une période de 8h, si le FR est +0.05%, "
    "vous gagnez 0.05% sur votre capital. Annualisé sur 365 jours (3 paiements par jour), cela donne : "
    "+0.05% x 3 x 365 = +54.75% (dans cet exemple extrême). <b>En pratique sur 2024-25</b>, le FR moyen sur "
    "ETH était +0.00349%/8h, soit +3.82% annualisé.",
    styles['Body']
))

story.append(Paragraph(
    "<b>2. PnL<sub>basis</sub></b> : La 'basis' est la différence entre le prix du perpetual et le prix spot. "
    "Si le perpetual ETH est à 4010$ et le spot à 4000$, la basis est +10$ (0.25%). Cette différence fluctue "
    "et peut créer des gains/pertes temporaires. En théorie, la basis converge vers zéro via le funding rate. "
    "<b>Impact typique :</b> +/-1-3% sur un an, principalement du bruit.",
    styles['Body']
))

story.append(Paragraph(
    "<b>3. PnL<sub>rebalancing</sub></b> : Si le prix d'ETH change significativement, votre position n'est plus "
    "parfaitement delta-neutre. Vous devez rééquilibrer : acheter ou vendre du spot pour restaurer la neutralité. "
    "Chaque rééquilibrage coûte en frais de trading. <b>Exemple :</b> Si l'ETH passe de 4000$ à 4400$ (+10%), "
    "vous devez vendre une fraction de votre spot long pour compenser. Frais : ~0.02% x taille du rebalancement. "
    "Sur un an, cela représente typiquement -0.15% à -0.30%.",
    styles['Body']
))

story.append(Paragraph(
    "<b>4. Cost<sub>borrow</sub></b> : Pour acheter l'ETH spot, vous devez emprunter de l'USDT sur Aave (ou une "
    "plateforme CeFi). Le taux d'emprunt Aave est variable. <b>Sur 1 an (2024-25)</b>, le taux moyen était de "
    "4.46% annualisé. C'est le coût principal de la stratégie. Sur 6 ans (2020-2026), le taux moyen était ~5%.",
    styles['Body']
))

story.append(Paragraph(
    "<b>5. Cost<sub>fees</sub></b> : Frais de trading sur Binance. En maker (limit orders), le taux est 0.02% "
    "par trade. Chaque entrée/sortie de position coûte donc 0.04% (2 trades : achat spot + vente perpetual). "
    "Les rebalancements ajoutent des frais supplémentaires. <b>Impact typique :</b> -0.10% à -0.20% annualisé.",
    styles['Body']
))

story.append(Paragraph(
    "<b>Équation complète :</b>",
    styles['SubsectionHeader']
))

story.append(Paragraph(
    "PnL = PnL<sub>funding</sub> + PnL<sub>basis</sub> + PnL<sub>rebalancing</sub> - Cost<sub>borrow</sub> - Cost<sub>fees</sub>    (2)",
    styles['Equation']
))

story.append(Paragraph(
    "<b>Application numérique sur 1 an (2024-25, ETH) :</b>",
    styles['SubsectionHeader']
))

story.append(Paragraph(
    "- PnL<sub>funding</sub> = +3.82% (FR moyen annualisé)  \n"
    "- PnL<sub>basis</sub> ~ 0% (converge sur longue période)  \n"
    "- PnL<sub>rebalancing</sub> ~ -0.15% (coût de rééquilibrage)  \n"
    "- Cost<sub>borrow</sub> = -4.46% (Aave USDT variable)  \n"
    "- Cost<sub>fees</sub> ~ -0.10% (frais de trading)  \n"
    "-&gt; <b>PnL net = +3.82% - 4.46% - 0.25% = -0.89%</b>",
    styles['Body']
))

story.append(Paragraph(
    "La stratégie est perdante sur cette période car le funding rate (+3.82%) est inférieur au coût d'emprunt "
    "(4.46%). C'est pourquoi nous testons le yield stacking (section 7) qui ajoute le rendement de staking stETH "
    "(+2.77%) pour compenser.",
    styles['Body']
))

story.append(Paragraph("Tableau 3 : Anatomie complète de la position", styles['TableTitle']))
table3_data = [
    ["Composante", "Position", "Risque", "Rendement", "Notes"],
    ["Spot ETH", "Long", "Delta +1", "0%", "Financé par emprunt"],
    ["Perp ETH", "Short", "Delta -1", "+FR si positif", "Margin requise"],
    ["Emprunt USDT", "Passif", "Taux variable", "-Borrow rate", "Aave ou CeFi"],
    ["Position nette", "Neutre", "Basis, liquidation", "FR - Borrow", "Simplification"],
    ["Avec stETH", "Long", "Smart contract", "FR+Staking-Borrow", "Yield stacking"],
]
story.append(create_table(table3_data, [2.5*cm, 2*cm, 2.8*cm, 3*cm, 3.2*cm], font_size=7))
story.append(Paragraph("Note : FR = Funding Rate. La dernière ligne représente la stratégie yield-stacked.", styles['TableNotes']))


# =============================================================================
# 5. MÉTHODOLOGIE
# =============================================================================
story.append(Paragraph('<a name="section5"/>5. Méthodologie', styles['SectionHeader']))

story.append(Paragraph('<a name="section5-1"/>5.1 Données', styles['SubsectionHeader']))

story.append(Paragraph(
    "Notre analyse porte sur deux horizons : (1) une période récente d'un an (540 observations, "
    "février 2025 à février 2026) pour l'analyse détaillée des régimes HMM, et (2) une période "
    "étendue de six ans (3,639 observations pour ETH/BTC, 3,190 pour SOL) pour la validation "
    "walk-forward. Les données proviennent de Binance (funding rates, klines 8h), DeFi Llama "
    "(Aave borrow rates, Lido stETH yield).",
    styles['FirstPara']
))

story.append(Paragraph("Tableau 4 : Statistiques descriptives des funding rates", styles['TableTitle']))
table4_data = [
    ["Métrique", "ETH (1 an)", "BTC (1 an)", "SOL (1 an)", "ETH (6 ans)"],
    ["N observations", "540", "540", "540", "3,639"],
    ["FR mean (ann.)", "+3.82%", "+4.53%", "-0.51%", "+14.14%"],
    ["FR median (ann.)", "+4.10%", "+4.96%", "+2.35%", "-"],
    ["Std dev (ann.)", "0.17%", "0.14%", "0.58%", "0.84%"],
    ["Skewness", "-1.81", "-0.75", "-11.32", "-"],
    ["Kurtosis", "9.11", "0.86", "179.03", "-"],
    ["Min (par 8h)", "-0.0365%", "-0.0135%", "-0.3028%", "-"],
    ["Max (par 8h)", "+0.0100%", "+0.0100%", "+0.0100%", "-"],
    ["ACF lag-1", "0.42", "0.53", "0.48", "-"],
    ["P(FR > 0)", "79.4%", "84.3%", "59.8%", "89.4%"],
    ["P(FR > borrow)", "44.8%", "49.6%", "36.3%", "73.3%"],
]
story.append(create_table(table4_data, [3.2*cm, 2.3*cm, 2.3*cm, 2.3*cm, 2.4*cm], font_size=7))
story.append(Paragraph("Sources : Binance, Aave. L'autocorrélation élevée (ACF 0.42-0.53) justifie Newey-West HAC.", styles['TableNotes']))

add_figure(story, 'fig1_distributions.png',
    "Figure 1. Distributions des funding rates (ETH, BTC, SOL). Les lignes pointillées représentent "
    "le coût d'emprunt par période et la moyenne du FR. La non-normalité (queues lourdes, skew négatif) "
    "justifie l'utilisation de méthodes non-paramétriques.")

story.append(Paragraph("Tableau 5 : Données DeFi (DeFi Llama)", styles['TableTitle']))
table5_data = [
    ["Source", "Mean", "Min", "Max"],
    ["stETH yield (Lido)", "2.77%", "2.28%", "7.35%"],
    ["Aave USDT borrow (variable)", "4.46%", "2.28%", "12.16%"],
    ["Corrélation FR vs Borrow", "0.273", "-", "-"],
]
story.append(create_table(table5_data, [5*cm, 2.8*cm, 2.5*cm, 2.5*cm], font_size=8))
story.append(Paragraph("Note : La corrélation positive (0.27) implique que le borrow est élevé quand le FR l'est aussi.", styles['TableNotes']))

story.append(Paragraph('<a name="section5-2"/>5.2 Spécification du Hidden Markov Model', styles['SubsectionHeader']))

story.append(Paragraph(
    "<b>Explication intuitive :</b> Un Hidden Markov Model (HMM) suppose que le marché alterne entre des "
    "'régimes' ou 'états cachés'. Imaginez la météo : il peut faire 'soleil' (régime bull avec FR élevé, +20%), "
    "'nuageux' (régime neutre avec FR moyen, +5%), ou 'pluie' (régime bear avec FR négatif, -10%). On ne voit "
    "pas directement l'état du ciel - c'est caché - mais on l'infère en regardant les observations récentes "
    "(les valeurs du FR des derniers jours).",
    styles['FirstPara']
))

story.append(Paragraph(
    "<b>Pourquoi 3 états ?</b> C'est un choix méthodologique standard. Trop peu d'états (2) ne capture pas "
    "la nuance entre bull/neutre/bear. Trop d'états (4+) surrajuste les données passées (overfitting). Nous "
    "testons également 2 et 4 états en analyse de robustesse (section 8.2).",
    styles['Body']
))

story.append(Paragraph(
    "<b>Les 3 composantes mathématiques du HMM :</b>",
    styles['SubsectionHeader']
))

story.append(Paragraph(
    "1. <b>Probabilités de transition</b> (matrice A) : Quelle est la chance de passer de 'soleil' à 'pluie' "
    "demain ? Par exemple, a<sub>11</sub> = 0.85 signifie que si aujourd'hui est 'soleil', il y a 85% de chance "
    "que demain soit aussi 'soleil' (persistance des régimes).",
    styles['Body']
))

story.append(Paragraph(
    "2. <b>Distribution des FR par état</b> (moyennes mu et covariances Sum) : En état 'soleil', le FR suit une "
    "loi normale avec moyenne mu<sub>1</sub> = +20% et faible variance. En état 'pluie', mu<sub>3</sub> = -10% "
    "avec variance plus élevée (volatilité accrue durant les crashes).",
    styles['Body']
))

story.append(Paragraph(
    "3. <b>Probabilités initiales</b> (vecteur pi) : Quel est l'état probable au jour 1 de l'analyse ? "
    "Par exemple, pi = (0.5, 0.3, 0.2) signifie 50% de chance d'être en 'soleil' au départ.",
    styles['Body']
))

story.append(Paragraph(
    "<b>Formalisation mathématique :</b> Soit S<sub>t</sub> in {1, 2, 3} l'état latent à la période t, et "
    "x<sub>t</sub> = (x<sub>t,1</sub>, x<sub>t,2</sub>, x<sub>t,3</sub>)' le vecteur d'observations "
    "(3 features : FR lag-1, volatilité, moyenne mobile). Le HMM est défini par :",
    styles['Body']
))

story.append(Paragraph("P(S<sub>t</sub> = j | S<sub>t-1</sub> = i) = a<sub>ij</sub>    (matrice de transition A)    (3)", styles['Equation']))

story.append(Paragraph(
    "<b>Explication de l'équation (3) :</b> Cette équation définit les <b>probabilités de transition</b> entre états. "
    "a<sub>ij</sub> est la probabilité de passer de l'état i (hier) à l'état j (aujourd'hui). Par exemple, a<sub>12</sub> = 0.15 "
    "signifie qu'il y a 15% de chance de passer de l'état 1 (bull) à l'état 2 (neutre) en une période de 8h.",
    styles['FirstPara']
))

story.append(Paragraph(
    "<b>Forme de la matrice A :</b> C'est une matrice 3x3 où chaque ligne i représente les probabilités de transition "
    "depuis l'état i, et chaque colonne j les transitions vers l'état j. Exemple numérique typique pour ETH :  \n"
    "A = [ 0.85   0.12   0.03 ]  \n"
    "    | 0.10   0.75   0.15 |  \n"
    "    [ 0.05   0.20   0.75 ]  \n"
    "Interprétation ligne 1 : Si on est en état 1 (bull), il y a 85% de chance de rester en bull, 12% de passer en neutre, "
    "3% de passer en bear. La somme de chaque ligne vaut 1 (probabilités totales).",
    styles['Body']
))

story.append(Paragraph(
    "<b>Contraintes :</b> (i) a<sub>ij</sub> &gt;= 0 pour tout i,j. (ii) Sum<sub>j=1</sub><sup>3</sup> a<sub>ij</sub> = 1 pour tout i "
    "(les probabilités sortant d'un état doivent sommer à 1). (iii) Les termes diagonaux (a<sub>11</sub>, a<sub>22</sub>, a<sub>33</sub>) "
    "sont généralement élevés (>0.7), car les régimes ont de la <b>persistance</b> : un marché bull reste bull plusieurs périodes.",
    styles['Body']
))

story.append(Spacer(1, 0.2*cm))

story.append(Paragraph("x<sub>t</sub> | S<sub>t</sub> = j ~ N(mu<sub>j</sub>, Sum<sub>j</sub>),    j = 1, 2, 3    (4)", styles['Equation']))

story.append(Paragraph(
    "<b>Explication de l'équation (4) :</b> Cette équation définit la <b>distribution des observations</b> conditionnellement "
    "à l'état caché. Si on est dans l'état j, alors le vecteur de features x<sub>t</sub> = (FR lag-1, volatilité, moyenne mobile) "
    "suit une loi normale multivariée avec moyenne mu<sub>j</sub> et matrice de covariance Sum<sub>j</sub>.",
    styles['FirstPara']
))

story.append(Paragraph(
    "<b>Forme des paramètres :</b>  \n"
    "- <b>mu<sub>j</sub> in R<sup>3</sup></b> : Vecteur de moyennes pour l'état j. Exemple pour état 1 (bull) :  \n"
    "  mu<sub>1</sub> = [ +1.2 ]  (FR lag-1 élevé, z-score +1.2 écarts-types)  \n"
    "              | +0.5 |  (volatilité modérée)  \n"
    "              [ +0.8 ]  (moyenne mobile positive)  \n"
    "- <b>Sum<sub>j</sub> in R<sup>3x3</sup></b> : Matrice de covariance 3x3 (covariance pleine, pas diagonale). Elle capture "
    "les corrélations entre features. Par exemple, si sigma<sub>12</sub> > 0, cela signifie que FR élevé et volatilité élevée "
    "vont ensemble dans l'état j.",
    styles['Body']
))

story.append(Paragraph(
    "<b>Exemple numérique :</b> Supposons qu'on observe x<sub>t</sub> = (+1.5, +0.3, +1.0) [z-scores]. Le HMM calcule la "
    "vraisemblance de cette observation pour chaque état :  \n"
    "- État 1 (bull, mu<sub>1</sub> ~ (+1.2, +0.5, +0.8)) : L(x<sub>t</sub> | S<sub>t</sub>=1) = f<sub>N</sub>(x<sub>t</sub>; mu<sub>1</sub>, Sum<sub>1</sub>) ~ 0.12 (haute vraisemblance)  \n"
    "- État 2 (neutre, mu<sub>2</sub> ~ (0, 0, 0)) : L(x<sub>t</sub> | S<sub>t</sub>=2) ~ 0.05 (faible)  \n"
    "- État 3 (bear, mu<sub>3</sub> ~ (-1.2, +1.5, -0.8)) : L(x<sub>t</sub> | S<sub>t</sub>=3) ~ 0.01 (très faible)  \n"
    "Conclusion : x<sub>t</sub> est plus compatible avec l'état 1 (bull). Le filtrage forward utilisera ces vraisemblances "
    "combinées aux probabilités de transition pour inférer P(S<sub>t</sub>=j | x<sub>1:t</sub>).",
    styles['Body']
))

story.append(Paragraph(
    "avec mu<sub>j</sub> in R<sup>3</sup> et Sum<sub>j</sub> in R<sup>3x3</sup> (covariance pleine). Les paramètres theta = {A, pi, {mu<sub>j</sub>, Sum<sub>j</sub>}} "
    "sont estimés par l'algorithme EM (Baum et al., 1970).",
    styles['Body']
))

story.append(Paragraph("Tableau 6 : Features du HMM", styles['TableTitle']))
table6_data = [
    ["Feature", "Formule", "Fenêtre"],
    ["fr_lag1_z", "fundingRate.shift(1) -&gt; z-score expanding", "Instantané (lag-1)"],
    ["fr_vol7_z", "fr_lag1.rolling(21).std() -&gt; z-score", "7 jours (21 périodes)"],
    ["fr_sma21_z", "fr_lag1.rolling(63).mean() -&gt; z-score", "21 jours (63 périodes)"],
]
story.append(create_table(table6_data, [3*cm, 6.5*cm, 4*cm], font_size=8))
story.append(Paragraph("Note : Tous les features utilisent shift(1) pour éviter le look-ahead bias.", styles['TableNotes']))

story.append(Paragraph('<a name="section5-3"/>5.3 Probabilités filtrées (forward-only)', styles['SubsectionHeader']))

story.append(Paragraph(
    "<b>Pourquoi 'forward-only' ?</b> En finance, utiliser l'algorithme forward-backward standard de HMM "
    "est du <b>cheating</b> : il regarde dans le futur pour 'lisser' les probabilités d'états. C'est comme "
    "prédire la météo d'aujourd'hui en regardant la météo de demain - facile en backtesting, impossible en "
    "trading réel ! En backtesting, cela génère des rendements irréalistes car le modèle 'sait' déjà ce qui "
    "va se passer.",
    styles['FirstPara']
))

story.append(Paragraph(
    "<b>Notre approche honnête :</b> Nous utilisons uniquement le <b>forward pass</b> (algorithme de filtrage). "
    "À chaque période t, nous estimons l'état en regardant uniquement les données jusqu'à t-1. C'est la seule "
    "approche honnête pour évaluer une stratégie de trading : le modèle prend ses décisions avec l'information "
    "disponible à ce moment-là, pas avec le recul.",
    styles['Body']
))

story.append(Paragraph(
    "<b>Formalisation mathématique :</b> La fonction standard predict_proba() de hmmlearn utilise l'algorithme "
    "forward-backward (smoothing) qui regarde dans le futur. Nous implémentons manuellement l'algorithme "
    "forward-only. La probabilité filtrée alpha<sub>t</sub>(j) = P(S<sub>t</sub> = j | x<sub>1:t</sub>) est calculée par :",
    styles['Body']
))

story.append(Paragraph("alpha<sub>1</sub>(j) = pi<sub>j</sub> * b<sub>j</sub>(x<sub>1</sub>) / Sum<sub>k</sub> pi<sub>k</sub> * b<sub>k</sub>(x<sub>1</sub>)    (5)", styles['Equation']))
story.append(Paragraph("alpha<sub>t</sub>(j) = b<sub>j</sub>(x<sub>t</sub>) * Sum<sub>i</sub> alpha<sub>t-1</sub>(i) * a<sub>ij</sub> / Z<sub>t</sub>,    t &gt;= 2    (6)", styles['Equation']))

story.append(Paragraph(
    "où b<sub>j</sub>(x<sub>t</sub>) = N(x<sub>t</sub>; mu<sub>j</sub>, Sum<sub>j</sub>) et Z<sub>t</sub> est la constante de normalisation. Cette récursion "
    "n'utilise que les observations passées x<sub>1:t</sub>, éliminant le look-ahead bias.",
    styles['Body']
))

story.append(Paragraph('<a name="section5-4"/>5.4 Validation walk-forward', styles['SubsectionHeader']))

story.append(Paragraph("Tableau 7 : Configuration walk-forward", styles['TableTitle']))
table7_data = [
    ["Paramètre", "Valeur"],
    ["Train minimum", "540 périodes (180 jours)"],
    ["Test window", "270 périodes (90 jours)"],
    ["Gap train-test", "63 périodes (21 jours)"],
    ["Type de fenêtre", "Expanding (train commence à t=0)"],
    ["Ré-entraînement", "HMM ré-entraîné à chaque fold"],
    ["N folds ETH/BTC", "11 folds, 2,970 périodes OOS (~5 ans)"],
    ["N folds SOL", "9 folds, 2,430 périodes OOS (~3.6 ans)"],
]
story.append(create_table(table7_data, [4.5*cm, 9*cm], font_size=8))
story.append(Paragraph("Note : Le gap de 21 jours est crucial pour éviter la contamination par autocorrélation.", styles['TableNotes']))

story.append(Paragraph('<a name="section5-5"/>5.5 Tests statistiques', styles['SubsectionHeader']))

story.append(Paragraph(
    "<b>Le problème de l'autocorrélation :</b> Le funding rate d'aujourd'hui prédit celui de demain. "
    "L'autocorrélation lag-1 (ACF) est de 0.42 pour ETH : si le FR est positif aujourd'hui, il y a 42% de "
    "chance supplémentaire qu'il soit positif demain. Cela viole l'hypothèse standard des tests statistiques "
    "qui suppose que chaque observation est indépendante (i.i.d.).",
    styles['FirstPara']
))

story.append(Paragraph(
    "<b>Conséquence :</b> Les tests t-test classiques sont trop optimistes. Ils sous-estiment les erreurs "
    "standard et surestiment la significativité des résultats. Exemple : sans correction, un t-test pourrait "
    "dire 't=2.5, p=0.02' (significatif à 5%). Avec la correction Newey-West HAC (Heteroskedasticity and "
    "Autocorrelation Consistent), il devient 't=1.8, p=0.08' (non significatif).",
    styles['Body']
))

story.append(Paragraph(
    "<b>Solution Newey-West HAC :</b> Ajuster les erreurs standard pour tenir compte de la dépendance temporelle. "
    "L'estimateur pondère les autocovariances avec un noyau de Bartlett qui décroît linéairement. Le lag maximum "
    "L=63 (21 jours) est choisi pour capturer la persistance du FR.",
    styles['Body']
))

story.append(Paragraph(
    "<b>Formalisation mathématique :</b> Soit {r<sub>t</sub>} la série de PnL. L'estimateur de la variance "
    "robuste à l'autocorrélation est (Newey & West, 1987) :",
    styles['Body']
))

story.append(Paragraph("V<sub>NW</sub>(r-bar) = gamma-hat<sub>0</sub> + 2 Sum<sub>l=1</sub><sup>L</sup> (1 - l/(L+1)) gamma-hat<sub>l</sub>    (7)", styles['Equation']))

story.append(Paragraph(
    "<b>Explication de fond :</b> La variance standard d'une moyenne (sigma<sup>2</sup>/T) suppose que les observations sont indépendantes. "
    "Mais si r<sub>t</sub> et r<sub>t+1</sub> sont corrélés (autocorrélation), cette formule sous-estime la vraie variance. "
    "Newey-West corrige cela en ajoutant des termes d'autocovariance pondérés. Plus l'autocorrélation est forte, plus la "
    "variance corrigée augmente, et donc plus la statistique de test diminue (résultats moins significatifs).",
    styles['FirstPara']
))

story.append(Paragraph(
    "<b>Explication de forme (décomposition terme par terme) :</b>",
    styles['Body']
))

story.append(Paragraph(
    "- <b>V<sub>NW</sub>(r-bar)</b> : Variance de la moyenne r-bar = (1/T) Sum r<sub>t</sub>, corrigée pour l'autocorrélation. "
    "C'est cette variance qui sera utilisée pour calculer l'erreur standard dans le t-test.",
    styles['Body']
))

story.append(Paragraph(
    "- <b>gamma-hat<sub>0</sub></b> : Variance échantillonnale (lag 0), c'est-à-dire gamma-hat<sub>0</sub> = (1/T) Sum (r<sub>t</sub> - r-bar)<sup>2</sup>. "
    "C'est le terme 'classique' qu'on retrouverait dans une variance standard. Pour ETH sur 2024-25, gamma-hat<sub>0</sub> ~ 0.0012 "
    "(variance journalière des PnL).",
    styles['Body']
))

story.append(Paragraph(
    "- <b>gamma-hat<sub>l</sub></b> : Autocovariance à lag l, définie comme gamma-hat<sub>l</sub> = (1/T) Sum<sub>t=l+1</sub><sup>T</sup> "
    "(r<sub>t</sub> - r-bar)(r<sub>t-l</sub> - r-bar). Cela mesure la corrélation entre r<sub>t</sub> et r<sub>t-l</sub>. "
    "Par exemple, gamma-hat<sub>1</sub> mesure si le PnL d'aujourd'hui prédit celui de demain. Pour ETH, gamma-hat<sub>1</sub> ~ 0.0005 (positif, "
    "ce qui indique une persistance).",
    styles['Body']
))

story.append(Paragraph(
    "- <b>(1 - l/(L+1))</b> : <b>Noyau de Bartlett</b>, un système de pondération qui décroît linéairement. À lag l=0, le poids "
    "est 1 (100%). À lag l=L, le poids est 0 (0%). Exemple avec L=63 :  \n"
    "  - l=1 : poids = 1 - 1/64 ~ 0.984 (98.4%)  \n"
    "  - l=21 : poids = 1 - 21/64 ~ 0.672 (67.2%)  \n"
    "  - l=63 : poids = 1 - 63/64 ~ 0.016 (1.6%)  \n"
    "Ce noyau réduit l'influence des autocorrélations lointaines (qui sont moins fiables car estimées sur moins de données).",
    styles['Body']
))

story.append(Paragraph(
    "- <b>L=63</b> : Lag maximum (21 jours x 3 périodes/jour = 63 périodes de 8h). Ce choix capture la persistance du FR "
    "jusqu'à 3 semaines. Théoriquement, L devrait croître avec T (taille de l'échantillon). Une règle empirique est "
    "L ~ T<sup>1/4</sup>. Avec T~1095 (1 an), cela donne L ~ 5.7 jours, mais nous utilisons 21 jours pour être conservateurs.",
    styles['Body']
))

story.append(Paragraph(
    "- <b>Sum<sub>l=1</sub><sup>L</sup></b> : Somme sur tous les lags de 1 à 63. Le facteur 2 devant la somme vient du fait "
    "que gamma-hat<sub>l</sub> = gamma-hat<sub>-l</sub> (symétrie des autocovariances). On ne calcule que les lags positifs et on multiplie par 2.",
    styles['Body']
))

story.append(Paragraph(
    "- <b>t = r-bar / sqrt(V<sub>NW</sub> / T)</b> : Statistique de test robuste. Si V<sub>NW</sub> > sigma<sup>2</sup>/T (cas typique avec autocorrélation), "
    "alors l'erreur standard sqrt(V<sub>NW</sub>/T) augmente, et la statistique t diminue. Exemple : Sans correction, t=3.2 (p=0.001). "
    "Avec Newey-West, t=2.1 (p=0.04). La significativité reste, mais est moins extrême.",
    styles['Body']
))

story.append(Paragraph(
    "<b>Durbin-Watson (DW) :</b> Test complémentaire d'autocorrélation. DW ~ 2(1 - rho-hat<sub>1</sub>) où rho-hat<sub>1</sub> est la "
    "corrélation lag-1. DW=2 implique aucune autocorrélation. DW<2 implique autocorrélation positive. Pour ETH, DW=0.59, "
    "ce qui donne rho-hat<sub>1</sub> ~ 1 - 0.59/2 = 0.71 (forte persistance, confirmant la nécessité de Newey-West).",
    styles['Body']
))

story.append(Paragraph(
    "<b>Block Bootstrap.</b> Bootstrap avec blocs circulaires de 63 périodes (Politis & Romano, "
    "1994), 5,000 réplications, intervalles de confiance par méthode percentile. La série "
    "bootstrappée inclut les périodes inactives (zeros) pour refléter le coût d'opportunité.",
    styles['Body']
))

story.append(Paragraph('<a name="section5-6"/>5.6 Équations du backtest', styles['SubsectionHeader']))

story.append(Paragraph("PnL<sub>t</sub> = sigma<sub>t</sub> x (FR<sub>t</sub> + stk<sub>t</sub> - b/(3x365)) - 1<sub>|Deltasigma<sub>t</sub>| &gt; 0</sub> x c<sub>RT</sub>/2    (8)", styles['Equation']))

story.append(Paragraph(
    "<b>Explication de fond :</b> Cette équation calcule le profit/perte à chaque période de 8 heures. "
    "Elle combine les revenus (funding rate + staking) et les coûts (emprunt + frais de trading). "
    "Le terme sigma<sub>t</sub> agit comme un interrupteur on/off : si le modèle dit 'investir' (sigma<sub>t</sub>=1), "
    "on encaisse tous les flux ; si 'ne pas investir' (sigma<sub>t</sub>=0), le PnL est zéro.",
    styles['FirstPara']
))

story.append(Paragraph(
    "<b>Explication de forme (décomposition terme par terme) :</b>",
    styles['Body']
))

story.append(Paragraph(
    "- <b>sigma<sub>t</sub></b> : Signal binaire in {0, 1}. Si sigma<sub>t</sub>=1, la position est active (long spot + short perpetual). "
    "Si sigma<sub>t</sub>=0, on reste cash (aucune exposition). Le HMM calcule ce signal en fonction des probabilités d'états filtrées.",
    styles['Body']
))

story.append(Paragraph(
    "- <b>FR<sub>t</sub></b> : Funding rate de la période t (8h). Par exemple, si FR<sub>t</sub>=+0.01%, cela signifie "
    "que les longs paient 0.01% aux shorts. Sur 1 an (365 jours x 3 périodes/jour = 1095 périodes), un FR constant de "
    "+0.01% donne (1.0001)<sup>1095</sup> - 1 ~ +11.5% annualisé.",
    styles['Body']
))

story.append(Paragraph(
    "- <b>stk<sub>t</sub></b> : Rendement du staking stETH pour la période t (8h). Le taux annuel de staking ETH est ~2.77%. "
    "Par période de 8h : 2.77% / 1095 ~ 0.0025%. Ce terme est 0 pour BTC et SOL qui n'ont pas de yield stacking.",
    styles['Body']
))

story.append(Paragraph(
    "- <b>b/(3x365)</b> : Coût d'emprunt par période. Si b=5% annuel, alors par période de 8h : 5% / (3x365) = 5% / 1095 "
    "~ 0.00457%. Ce coût est payé pour emprunter l'USDT sur Aave afin d'acheter le spot. Notez que b varie dans le temps "
    "(4.46% en moyenne sur 2024-25).",
    styles['Body']
))

story.append(Paragraph(
    "- <b>1<sub>|Deltasigma<sub>t</sub>| > 0</sub></b> : Fonction indicatrice qui vaut 1 si le signal change (Deltasigma<sub>t</sub> != 0), "
    "0 sinon. Par exemple, si sigma<sub>t-1</sub>=0 et sigma<sub>t</sub>=1, alors |Deltasigma<sub>t</sub>|=1 et on paie les frais de trading. "
    "Si le signal reste constant, |Deltasigma<sub>t</sub>|=0 et aucun frais n'est payé.",
    styles['Body']
))

story.append(Paragraph(
    "- <b>c<sub>RT</sub>/2</b> : Demi-coût aller-retour. Le coût complet d'un aller-retour (entrée + sortie) est c<sub>RT</sub>=0.12% "
    "(2x maker fee de 0.06%). On divise par 2 car chaque transition (0-&gt;1 ou 1-&gt;0) ne représente qu'un seul trade (soit entrée, soit sortie). "
    "Exemple : Si on passe de cash à investi (sigma: 0-&gt;1), on paie 0.06% pour acheter spot + vendre perpetual. Si on reste investi, pas de frais.",
    styles['Body']
))

story.append(Paragraph(
    "<b>Exemple numérique concret :</b> Supposons sigma<sub>t</sub>=1 (position active), FR<sub>t</sub>=+0.01%, stk<sub>t</sub>=0.0025%, "
    "b=5% (donc b/(3x365)=0.00457%), et aucun changement de signal (Deltasigma<sub>t</sub>=0). Alors :  \n"
    "PnL<sub>t</sub> = 1 x (0.01% + 0.0025% - 0.00457%) - 0 x 0.06% = 1 x 0.00793% = <b>+0.00793%</b>  \n"
    "Sur 1 an (1095 périodes), cela donne environ : (1.0000793)<sup>1095</sup> - 1 ~ +8.8% annualisé.",
    styles['Body']
))

story.append(Paragraph("eta = L/(L+1),    r<sub>réaliste</sub> = r<sub>théorique</sub> x eta + r<sub>staking</sub>    (9)", styles['Equation']))

story.append(Paragraph(
    "<b>Explication de fond :</b> Cette équation capture le concept de <b>capital efficiency</b> : quand on utilise "
    "du levier, une partie du capital est 'bloquée' en collatéral et ne génère pas de funding rate. La première formule "
    "(eta = L/(L+1)) calcule la fraction du capital réellement 'productive'. La deuxième formule ajuste le rendement "
    "théorique pour refléter cette inefficience, puis ajoute le rendement du staking qui, lui, s'applique à tout le collatéral.",
    styles['FirstPara']
))

story.append(Paragraph(
    "<b>Explication de forme (décomposition mathématique) :</b>",
    styles['Body']
))

story.append(Paragraph(
    "- <b>L</b> : Levier utilisé. Par exemple, L=2 signifie qu'avec 10,000$ de capital, on emprunte 10,000$ supplémentaires "
    "pour avoir une exposition totale de 20,000$. Le capital initial (10,000$) sert de collatéral pour le prêt.",
    styles['Body']
))

story.append(Paragraph(
    "- <b>eta = L/(L+1)</b> : Coefficient de capital efficiency. Avec L=2 : eta = 2/3 ~ 0.667 (66.7%). Cela signifie que "
    "seulement 66.7% du capital total (capital initial + emprunté) génère du funding rate, car 33.3% est immobilisé en collatéral. "
    "Cas limite : Si L=1 (pas de levier), eta=1/2=0.5 (50% efficient). Si L-&gt;infinity, eta-&gt;1 (100% efficient, mais risque de liquidation extrême).",
    styles['Body']
))

story.append(Paragraph(
    "- <b>r<sub>théorique</sub></b> : Rendement brut avant ajustement pour le levier. Par exemple, si le FR moyen est +14.14% "
    "et le coût d'emprunt -5%, alors r<sub>théorique</sub> = 14.14% - 5% = 9.14%.",
    styles['Body']
))

story.append(Paragraph(
    "- <b>r<sub>théorique</sub> x eta</b> : Rendement ajusté pour l'inefficience du capital. Avec r<sub>théorique</sub>=9.14% "
    "et eta=0.667 : 9.14% x 0.667 = 6.10%. Ce facteur réduit le rendement car une partie du capital ne travaille pas.",
    styles['Body']
))

story.append(Paragraph(
    "- <b>r<sub>staking</sub></b> : Rendement du staking (2.77% pour stETH). <b>Point clé :</b> Ce terme n'est PAS multiplié "
    "par eta car il s'applique à <u>tout</u> le collatéral spot, pas seulement la partie 'productive'. Si vous détenez 5 stETH "
    "en collatéral, les 5 stETH génèrent du staking, indépendamment du levier utilisé.",
    styles['Body']
))

story.append(Paragraph(
    "<b>Exemple numérique concret :</b> Supposons L=2, r<sub>théorique</sub>=9.14%, r<sub>staking</sub>=2.77%.  \n"
    "1. Calcul de eta : eta = 2 / (2+1) = 2/3 ~ 0.667  \n"
    "2. Rendement ajusté : 9.14% x 0.667 = 6.10%  \n"
    "3. Ajout du staking : 6.10% + 2.77% = <b>8.87% réaliste</b>  \n"
    "Sans levier (L=1) : eta=0.5 -&gt; 9.14% x 0.5 + 2.77% = 7.34% (moins bon car moins efficient).  \n"
    "Avec levier élevé (L=4) : eta=0.8 -&gt; 9.14% x 0.8 + 2.77% = 10.08% (meilleur, mais risque de liquidation accru).",
    styles['Body']
))

story.append(Paragraph("MaxDD = min<sub>t</sub> (Equity<sub>t</sub> / max<sub>s&lt;=t</sub> Equity<sub>s</sub> - 1)    (10)", styles['Equation']))

story.append(Paragraph(
    "<b>Explication de fond :</b> Le Maximum Drawdown (MaxDD) mesure la <b>pire perte cumulée</b> subie depuis le pic "
    "historique le plus élevé. C'est une métrique de risque cruciale en finance : un investisseur qui achète au sommet et "
    "vend au creux perd exactement MaxDD%. Par exemple, MaxDD = -25% signifie qu'à un moment donné, le portefeuille a "
    "perdu 25% depuis son plus haut niveau. C'est plus informatif que la volatilité (qui est symétrique) car il capture "
    "le risque de queue (tail risk) et la douleur psychologique de l'investisseur.",
    styles['FirstPara']
))

story.append(Paragraph(
    "<b>Explication de forme (décomposition mathématique) :</b>",
    styles['Body']
))

story.append(Paragraph(
    "- <b>Equity<sub>t</sub></b> : Valeur du portefeuille à la période t. Par exemple, si on commence avec 10,000$ et que "
    "Equity<sub>10</sub> = 10,500$, on a gagné +5%. Equity évolue au fil du temps selon les PnL cumulés.",
    styles['Body']
))

story.append(Paragraph(
    "- <b>max<sub>s&lt;=t</sub> Equity<sub>s</sub></b> : <b>High-water mark</b> (pic historique) jusqu'à la période t. "
    "C'est le maximum de l'equity observé entre le début (s=0) et maintenant (s=t). Par exemple, si Equity a été "
    "[10000, 10500, 10300, 10700, 10200], alors à t=4, max<sub>s&lt;=4</sub> Equity<sub>s</sub> = 10700$ (le pic était à s=3).",
    styles['Body']
))

story.append(Paragraph(
    "- <b>Equity<sub>t</sub> / max<sub>s&lt;=t</sub> Equity<sub>s</sub> - 1</b> : <b>Drawdown actuel</b> à la période t. "
    "C'est la perte en % depuis le pic historique. Si Equity<sub>t</sub> = 9500$ et le pic était 10700$, alors "
    "DD<sub>t</sub> = 9500/10700 - 1 = -11.2%. Si le portefeuille est à un nouveau sommet, DD<sub>t</sub> = 0%.",
    styles['Body']
))

story.append(Paragraph(
    "- <b>min<sub>t</sub></b> : Minimum sur toute la période d'analyse. On prend le drawdown le plus négatif (la pire perte). "
    "Si les drawdowns observés sont [0%, -5%, -11.2%, -3%, -8%, 0%], alors MaxDD = min{...} = -11.2%.",
    styles['Body']
))

story.append(Paragraph(
    "<b>Exemple numérique concret :</b> Supposons une série de equity :  \n"
    "t=0 : 10,000$ (départ, high-water mark = 10,000$, DD = 0%)  \n"
    "t=1 : 10,500$ (nouveau pic, HWM = 10,500$, DD = 0%)  \n"
    "t=2 : 10,200$ (baisse, HWM = 10,500$, DD = 10,200/10,500 - 1 = -2.86%)  \n"
    "t=3 : 9,800$ (continue de baisser, HWM = 10,500$, DD = 9,800/10,500 - 1 = -6.67%)  \n"
    "t=4 : 10,100$ (rebond partiel, HWM = 10,500$, DD = 10,100/10,500 - 1 = -3.81%)  \n"
    "t=5 : 10,600$ (nouveau pic, HWM = 10,600$, DD = 0%)  \n"
    "-&gt; <b>MaxDD = min{0%, 0%, -2.86%, -6.67%, -3.81%, 0%} = -6.67%</b>  \n"
    "Interprétation : Un investisseur qui aurait acheté au sommet (t=1, 10,500$) et vendu au creux (t=3, 9,800$) aurait "
    "perdu 6.67%. C'est le pire scénario historique.",
    styles['Body']
))

story.append(Paragraph(
    "<b>Importance pour le trading :</b> MaxDD est souvent plus important que le rendement pour évaluer une stratégie. "
    "Une stratégie avec +50% de rendement mais -40% de MaxDD peut être psychologiquement insoutenable (l'investisseur panic-sell "
    "au creux). Une stratégie avec +20% de rendement et -5% de MaxDD est préférable pour la plupart des investisseurs. "
    "Le ratio de Calmar (rendement annualisé / |MaxDD|) est une métrique de performance ajustée au risque de drawdown.",
    styles['Body']
))

story.append(Paragraph(
    "<b>Reproductibilité.</b> Le code source complet (notebook Jupyter, ~89 cellules) ainsi que "
    "les données en cache sont disponibles sur demande. Les données brutes sont publiquement "
    "accessibles via les API Binance et DeFi Llama. Random_state=42 pour tous les modèles.",
    styles['Body']
))


# =============================================================================
# 6. RÉSULTATS EMPIRIQUES
# =============================================================================
story.append(Paragraph('<a name="section6"/>6. Résultats empiriques', styles['SectionHeader']))

story.append(Paragraph('<a name="section6-1"/>6.1 Analyse sur un an (2025-2026)', styles['SubsectionHeader']))

story.append(Paragraph(
    "<b>Anticipation des résultats :</b> La période 2024-25 est atypique (voir section 2.2). Le funding rate "
    "moyen sur ETH (+3.82%) est inférieur au coût d'emprunt Aave (~4.46%). On s'attend donc à ce que "
    "<u>toutes les stratégies soient perdantes</u> avant yield stacking. La question n'est pas 'est-ce profitable ?' "
    "mais plutôt : 'le HMM peut-il réduire les pertes en évitant les périodes de FR négatif ?'",
    styles['FirstPara']
))

story.append(Paragraph(
    "<b>Voyons les chiffres :</b> Le constat est que toutes les stratégies sont effectivement perdantes. "
    "Le buy-and-hold (naïve) perd -1.09% annualisé. Les stratégies HMM réduisent légèrement les pertes "
    "(-0.13% à -0.42%) en restant inactives 70-97% du temps, mais ne génèrent pas d'alpha positif.",
    styles['Body']
))

add_figure(story, 'fig2_fr_vs_borrow.png',
    "Figure 2. Le problème fondamental : le FR moyen annualisé est inférieur au coût d'emprunt "
    "pour les trois actifs sur la fenêtre récente (2025-2026), rendant la stratégie naïve non profitable.")

story.append(Paragraph("Tableau 8 : Performance des stratégies (1 an, ETH)", styles['TableTitle']))
table8_data = [
    ["Stratégie", "Ret% ann.", "Sharpe", "MaxDD%", "Win%", "Actif%"],
    ["S1. Naive (B&H)", "-1.09%", "-6.14", "-0.49%", "47%", "100%"],
    ["S4. HMM P>0.8", "-0.13%", "-0.69", "-0.16%", "63%", "29%"],
    ["S5. HMM + FR>1x", "-0.42%", "-1.87", "-0.19%", "63%", "25%"],
    ["S6. HMM + FR>2x", "-0.17%", "-1.35", "-0.08%", "76%", "3%"],
]
story.append(create_table(table8_data, [3.5*cm, 2.2*cm, 1.8*cm, 2*cm, 1.8*cm, 2*cm], font_size=8))
story.append(Paragraph("Note : Toutes les stratégies sont négatives. Le HMM réduit les pertes mais ne génère pas d'alpha.", styles['TableNotes']))

story.append(Paragraph(
    "<b>Test Newey-West HAC :</b> ETH t=-1.73, p=0.96 ; BTC t=-1.57, p=0.94 ; SOL t=-2.33, p=0.99. "
    "Les p-values élevées (>0.5) avec t négatif indiquent que les rendements sont "
    "significativement négatifs, pas simplement non-significatifs.",
    styles['Body']
))

story.append(Paragraph('<a name="section6-2"/>6.2 États HMM identifiés', styles['SubsectionHeader']))

story.append(Paragraph("Tableau 9 : États HMM identifiés (ETH, train 70%)", styles['TableTitle']))
table9_data = [
    ["État", "Label", "FR mean (ann.)", "% du temps", "Durée moy."],
    ["State 2", "low_fr", "+3.55%", "58.0%", "115 périodes"],
    ["State 1", "neutral", "+5.99%", "21.0%", "1 période"],
    ["State 0", "high_fr", "+6.20%", "21.0%", "1 période"],
]
story.append(create_table(table9_data, [2*cm, 2.5*cm, 3*cm, 2.5*cm, 3.5*cm], font_size=8))
story.append(Paragraph("Note : La faible durée des états neutral/high_fr suggère une structure dégénérée.", styles['TableNotes']))

story.append(Paragraph(
    "Les matrices de transition révèlent une structure dégénérée sur un an de données. "
    "Pour ETH, les états neutral et high_fr ont des moyennes très proches (+5.99% vs +6.20%), "
    "suggérant que le HMM peine à distinguer trois régimes distincts sur cette période.",
    styles['Body']
))

add_figure(story, 'fig3_hmm_regimes.png',
    "Figure 3. Détection de régimes HMM (ETH, BTC, SOL). Panneaux supérieurs : funding rates "
    "avec coloration par état latent. Panneaux inférieurs : probabilités filtrées forward-only "
    "par état. L'état dominant (low_fr) occupe 58% du temps.")

story.append(Paragraph('<a name="section6-3"/>6.3 Walk-forward out-of-sample (6 ans)', styles['SubsectionHeader']))

story.append(Paragraph(
    "<b>Question centrale :</b> Sur la période étendue 2020-2026, le funding rate moyen est +14.14% et le "
    "buy-and-hold génère +7.67% net (après borrow). Le HMM peut-il améliorer ce rendement en 'timant le marché' ? "
    "Notre hypothèse nulle est que <b>non</b> : les régimes sont détectés trop tard (lag de reconnaissance), "
    "et le coût d'opportunité de ne PAS être investi durant les pics de FR (+25% en 2021) excède le gain "
    "d'éviter les périodes négatives (-5% en 2022).",
    styles['FirstPara']
))

story.append(Paragraph(
    "<b>Méthodologie du test :</b> Nous utilisons un t-test apparié sur 11 folds out-of-sample (walk-forward). "
    "Chaque fold compare le rendement du HMM vs buy-and-hold sur la même période de 90 jours. Si le t-statistic "
    "est négatif (t < 0), cela signifie que le HMM sous-performe systématiquement le buy-and-hold. Un p-value "
    "< 0.001 indique que cette sous-performance est hautement significative, pas due au hasard.",
    styles['Body']
))

story.append(Paragraph("Tableau 10 : Résultats walk-forward OOS (6 ans)", styles['TableTitle']))
table10_data = [
    ["Métrique", "ETH", "BTC", "SOL"],
    ["B&H Ret. ann.", "+7.67%", "+6.87%", "-1.64%"],
    ["B&H Sharpe", "9.39", "10.84", "-0.95"],
    ["B&H MaxDD", "-1.68%", "-0.60%", "-10.68%"],
    ["HMM Ret. ann.", "+4.68%", "+4.39%", "-2.40%"],
    ["HMM Sharpe", "5.73", "6.79", "-1.44"],
    ["HMM vs B&H t-test", "t=-4.01***", "t=-4.06***", "t=-0.54"],
    ["HMM temps actif", "15.4%", "19.0%", "28.3%"],
    ["HMM > B&H folds", "1/11", "2/11", "4/9"],
]
story.append(create_table(table10_data, [4*cm, 3*cm, 3*cm, 3*cm], font_size=8))
story.append(Paragraph("Note : *** p&lt;0.001. Le HMM est significativement pire que B&H pour ETH et BTC.", styles['TableNotes']))

add_figure(story, 'fig4_hmm_equity.png',
    "Figure 4. Equity curves cumulées OOS (ETH, BTC, SOL). Le buy-and-hold (bleu) domine "
    "systématiquement le HMM (orange) pour ETH et BTC. SOL est négatif pour les deux stratégies.")

story.append(Paragraph('<a name="section6-4"/>6.4 Performance par cycle de marché', styles['SubsectionHeader']))

story.append(Paragraph("Tableau 11 : Décomposition annuelle ETH (walk-forward OOS)", styles['TableTitle']))
table11_data = [
    ["Année", "Contexte", "B&H", "HMM", "Yield-Stacked B&H"],
    ["2021", "Bull run", "+38.39%", "+33.59%", "+41.89%"],
    ["2022", "Bear market", "-5.01%", "-3.78%", "-1.51%"],
    ["2023", "Recovery", "+3.51%", "+0.56%", "+7.01%"],
    ["2024", "New cycle", "+8.16%", "+2.45%", "+11.66%"],
    ["2025", "Partiel", "+0.21%", "-0.08%", "+3.71%"],
]
story.append(create_table(table11_data, [1.8*cm, 2.8*cm, 2.5*cm, 2.5*cm, 3.8*cm], font_size=8))
story.append(Paragraph("Note : Le HMM ne surperforme le B&H dans aucune année complète.", styles['TableNotes']))

story.append(Paragraph(
    "Le buy-and-hold est profitable dans 3/5 années (2022 et 2025 sont négatives). L'année "
    "2021 (+38%) tire massivement la moyenne vers le haut. Le yield-stacked est profitable "
    "dans 4/5 années, limitant la perte à seulement -1.51% en 2022 contre -5.01% pour le FR pur.",
    styles['Body']
))

story.append(Paragraph('<a name="section6-5"/>6.5 Grid search exploratoire', styles['SubsectionHeader']))

story.append(Paragraph("Tableau 12 : Résultats grid search (in-sample)", styles['TableTitle']))
table12_data = [
    ["Actif", "Combinaisons testées", "Profitables", "Taux"],
    ["ETH", "195", "0", "0%"],
    ["BTC", "175", "0", "0%"],
    ["SOL", "219", "0", "0%"],
]
story.append(create_table(table12_data, [3*cm, 4*cm, 3*cm, 3*cm], font_size=8))
story.append(Paragraph("Note : Le grid search explore 375 combinaisons théoriques par actif (3 états x 5 seuils x 5 filtres x 5 hold). Sur 589 combinaisons valides (3 actifs), 0% sont profitables.", styles['TableNotes']))

story.append(Paragraph('<a name="section6-6"/>6.6 Validation bootstrap', styles['SubsectionHeader']))

story.append(Paragraph("Tableau 13 : Bootstrap étendu (walk-forward OOS)", styles['TableTitle']))
table13_data = [
    ["Actif", "Années OOS", "Mean boot.", "IC 95% inf", "IC 95% sup", "P(ret<0)"],
    ["ETH", "5.0", "+3.53%", "+0.03%", "+8.42%", "2.4%"],
    ["BTC", "5.0", "+3.58%", "+0.52%", "+7.65%", "0.7%"],
    ["SOL", "3.6", "-2.35%", "-7.70%", "+2.36%", "82.1%"],
]
story.append(create_table(table13_data, [2*cm, 2*cm, 2.3*cm, 2.3*cm, 2.3*cm, 2*cm], font_size=8))
story.append(Paragraph("Note : Block bootstrap avec blocs de 63 périodes, 5,000 réplications.", styles['TableNotes']))

add_figure(story, 'fig6_walkforward_summary.png',
    "Figure 5. Synthèse walk-forward étendue (6 ans, 11 folds). (a) Equity curves OOS B&H vs HMM "
    "multi-actifs ; (b) rendements annuels HMM par cycle ; (c) taux de victoire par fold ; "
    "(d) ETH yield-stacking multi-années.")

# =============================================================================
# 7. YIELD STACKING
# =============================================================================
story.append(Paragraph('<a name="section7"/>7. Yield stacking : le modèle Ethena', styles['SectionHeader']))

story.append(Paragraph('<a name="section7-1"/>7.1 Concept', styles['SubsectionHeader']))

story.append(Paragraph(
    "<b>L'idée en une phrase :</b> Au lieu d'acheter de l'ETH normal (qui ne rapporte rien en lui-même), "
    "achetez du stETH - de l'ETH 'staké' sur le protocole Lido - qui rapporte ~2.77%/an en récompenses "
    "de staking Ethereum. Ce rendement s'ajoute 'gratuitement' au funding rate arbitrage.",
    styles['FirstPara']
))

story.append(Paragraph(
    "<b>Pourquoi c'est puissant :</b> Le staking yield n'est PAS réduit par la capital efficiency (section 1.1). "
    "Votre collatéral ENTIER (stETH) génère ce rendement, même si vous utilisez du levier pour le funding rate. "
    "C'est l'équivalent de toucher des dividendes sur une action tout en faisant de l'arbitrage avec cette même action.",
    styles['Body']
))

story.append(Paragraph(
    "<b>Exemple concret (6 ans 2020-2026) :</b>",
    styles['SubsectionHeader']
))

story.append(Paragraph(
    "- <b>Stratégie classique (FR pur)</b> : Acheter 1 ETH spot (4000$) + short perpetual  \n"
    "  -&gt; FR +14.14% - Borrow -5% = <b>+9.14% net théorique</b>  \n"
    "  -&gt; Après capital efficiency 67% : +9.14% x 67% = <b>+6.09% réaliste</b>",
    styles['Body']
))

story.append(Paragraph(
    "- <b>Yield stacking</b> : Acheter 1 stETH (4000$) + short perpetual  \n"
    "  -&gt; FR +14.14% + Staking +3.5% - Borrow -5% = <b>+12.64% net théorique</b>  \n"
    "  -&gt; FR seul scalé par eta=67% : +14.14% x 67% = +9.47%  \n"
    "  -&gt; Staking NON scalé (collatéral entier) : +3.5%  \n"
    "  -&gt; Total après capital efficiency : +9.47% - 5% (borrow) + 3.5% (staking) = <b>+7.97% réaliste</b>",
    styles['Body']
))

story.append(Paragraph(
    "Le yield stacking ajoute +3.5% 'gratuitement'. C'est la seule source d'alpha additionnelle validée "
    "empiriquement. Ethena Labs industrialise ce modèle avec ~5 milliards de TVL en 2025.",
    styles['Body']
))

story.append(Paragraph(
    "<b>Limitation :</b> Cette approche est exclusivement applicable à ETH. BTC et SOL n'ont pas d'équivalent "
    "liquid staking mature avec la même liquidité et sécurité que Lido stETH.",
    styles['Body']
))

story.append(Paragraph("<b>Formalisation :</b>", styles['SubsectionHeader']))

story.append(Paragraph("PnL Net = Funding Rate + Staking Yield - Coût d'Emprunt    (11)", styles['Equation']))

story.append(Paragraph('<a name="section7-2"/>7.2 Décomposition économique', styles['SubsectionHeader']))

story.append(Paragraph("Tableau 14 : Décomposition économique (ETH)", styles['TableTitle']))
table14_data = [
    ["Composante", "1 an (2024-25)", "6 ans (2020-25)"],
    ["FR mean", "+3.82%", "+14.14%"],
    ["stETH yield", "+2.77%", "~3.5%"],
    ["Borrow (Aave var.)", "-4.46%", "~5.00%"],
    ["Net FR pur", "-0.65%", "+9.14%"],
    ["Net yield-stacked", "+2.12%", "+12.64%"],
]
story.append(create_table(table14_data, [4*cm, 4*cm, 4.5*cm], font_size=8))
story.append(Paragraph("Sources : Binance, Lido Finance, Aave Protocol, DeFi Llama.", styles['TableNotes']))

story.append(Paragraph('<a name="section7-3"/>7.3 Résultats yield-stacked', styles['SubsectionHeader']))

story.append(Paragraph("Tableau 15 : Performance yield-stacked (6 ans OOS, ETH)", styles['TableTitle']))
table15_data = [
    ["Stratégie", "Ret. ann.", "Sharpe", "MaxDD", "Win%"],
    ["Pure FR B&H", "+7.67%", "9.39", "-1.68%", "70%"],
    ["Pure FR HMM", "+4.68%", "5.73", "-1.56%", "83%"],
    ["Yield-Stacked B&H", "+11.17%", "13.68", "-0.93%", "84%"],
    ["Yield-Stacked HMM", "+5.20%", "6.24", "-1.24%", "85%"],
]
story.append(create_table(table15_data, [4*cm, 2.3*cm, 2*cm, 2*cm, 2*cm], font_size=8))
story.append(Paragraph("Note : Le yield-stacked B&H domine toutes les autres stratégies.", styles['TableNotes']))

story.append(Paragraph('<a name="section7-4"/>7.4 Waterfall : du théorique au réaliste', styles['SubsectionHeader']))

story.append(Paragraph("Tableau 16 : Waterfall théorique -&gt; réaliste (ETH, 6 ans)", styles['TableTitle']))
table16_data = [
    ["Étape", "FR Pur", "Yield-Stacked"],
    ["1. FR moyen", "+14.14%", "+14.14%"],
    ["2. - Coût emprunt", "-5.00%", "-5.00%"],
    ["3. + stETH yield", "-", "+3.50%"],
    ["= Théorique net", "+9.14%", "+12.64%"],
    ["4. x Cap. eff. (67%)", "x0.67", "FR seul scalé"],
    ["= Après cap. eff.", "+6.09%", "+9.59%"],
    ["5. - Rebalancement", "-0.15%", "-0.15%"],
    ["= Net réaliste", "+5.94%", "+9.44%"],
    ["6. - T-Bills (4.5%)", "-4.50%", "-4.50%"],
    ["= Excess return", "+1.44%", "+4.94%"],
]
story.append(create_table(table16_data, [4.5*cm, 4*cm, 4*cm], font_size=8))
story.append(Paragraph("Note : Le staking n'est PAS scalé par la capital efficiency (collatéral entier).", styles['TableNotes']))

add_figure(story, 'fig5_yield_stacking.png',
    "Figure 6. Yield stacking (ETH, 6 ans OOS). (a) Equity curves comparées FR pur vs yield-stacked ; "
    "(b) décomposition des sources de rendement ; (c) waterfall du théorique au réaliste ; "
    "(d) comparaison cross-asset.")

# =============================================================================
# 8. RISQUES ET ANALYSE DE SENSIBILITÉ
# =============================================================================
story.append(Paragraph('<a name="section8"/>8. Risques et analyse de sensibilité', styles['SectionHeader']))

story.append(Paragraph('<a name="section8-1"/>8.1 Risques de la position delta-neutre', styles['SubsectionHeader']))

story.append(Paragraph(
    "<b>Basis risk.</b> Le P&L du basis = basis_entrée - basis_sortie. Impact estimé : +/-1-3% "
    "sur un an. <b>Liquidation risk.</b> À levier 2x, liquidation si le prix monte de ~50%. "
    "En janvier 2021, ETH +60% a causé des margin calls à 3x. <b>Contrepartie.</b> FTX "
    "(novembre 2022) : 8 milliards de dollars perdus. <b>ADL.</b> Auto-deleveraging lors des "
    "crashes majeurs quand le fonds d'assurance est insuffisant.",
    styles['FirstPara']
))

story.append(Paragraph('<a name="section8-2"/>8.2 Risques du yield stacking', styles['SubsectionHeader']))

story.append(Paragraph(
    "<b>stETH depeg.</b> Juin 2022 : stETH/ETH = 0.93 (7% de discount). <b>Smart contract "
    "risk.</b> Estimation ~1-2%/an (Euler 197M$, Mango 114M$). <b>Variabilité staking yield.</b> "
    "Post-merge 5-6%, 2024-2025 ~3-3.5%, tendance décroissante.",
    styles['FirstPara']
))

story.append(Paragraph('<a name="section8-3"/>8.3 Sensibilité au levier', styles['SubsectionHeader']))

story.append(Paragraph("Tableau 17 : Sensibilité au levier (ETH, 6 ans, B&H)", styles['TableTitle']))
table17_data = [
    ["Levier", "Cap. Eff.", "Ret% ann.", "Sharpe", "MaxDD%", "Rebal/an", "Liquidation"],
    ["1.0x", "50%", "+4.28%", "9.92", "-1.03%", "3.0", "Non"],
    ["1.5x", "60%", "+4.70%", "8.67", "-1.42%", "6.3", "Non"],
    ["2.0x", "67%", "+4.31%", "6.61", "-2.24%", "12.6", "Non"],
    ["3.0x", "75%", "-2.98%", "-0.22", "-25.71%", "14.8", "Oui"],
    ["5.0x", "83%", "-2.45%", "-0.27", "-18.21%", "15.8", "Oui"],
]
story.append(create_table(table17_data, [1.8*cm, 1.8*cm, 2.2*cm, 1.8*cm, 2.2*cm, 1.8*cm, 2*cm], font_size=7))
story.append(Paragraph("Note : 2x est le sweet spot. Au-delà, le risque de liquidation domine.", styles['TableNotes']))

story.append(Paragraph('<a name="section8-4"/>8.4 Sensibilité au taux d\'emprunt', styles['SubsectionHeader']))

story.append(Paragraph("Tableau 18 : Sensibilité au taux d'emprunt (Variable natif vs Fixe hypothétique)", styles['TableTitle']))
table18_data = [
    ["Hypothèse", "Ret% ann.", "Sharpe", "MaxDD%"],
    ["Variable Aave natif (mean 4.46%)", "-0.21%", "-1.08", "-0.20%"],
    ["Fixe 5.0% (Worst-case)", "-0.13%", "-0.69", "-0.16%"],
    ["Delta", "-0.08%", "-", "-"],
]
story.append(create_table(table18_data, [5*cm, 2.8*cm, 2.5*cm, 2.5*cm], font_size=8))
story.append(Paragraph("Note : Le modèle utilise nativement le taux variable. Ce dernier est paradoxalement pire (malgré une moyenne plus faible de 4.46%) car il co-varie positivement avec le FR (rho=0.27) aux pires moments.", styles['TableNotes']))

story.append(Paragraph('<a name="section8-5"/>8.5 Allocation du capital', styles['SubsectionHeader']))

story.append(Paragraph("Tableau 19 : Allocation du capital (exemple 100K$, levier 2x)", styles['TableTitle']))
table19_data = [
    ["Poste", "Montant", "Rendement", "Notes"],
    ["Collatéral spot (stETH)", "50K$", "stETH yield", "Jambe long"],
    ["Marge perp (short)", "25K$", "FR collecté", "Marge initiale 50%"],
    ["Buffer de marge", "15K$", "0%", "Protection liquidation"],
    ["Réserve trésorerie", "10K$", "0%", "Rebalancing, gas"],
    ["TOTAL", "100K$", "", "67% au travail"],
]
story.append(create_table(table19_data, [4*cm, 2.5*cm, 2.5*cm, 4.5*cm], font_size=8))
story.append(Paragraph("Note : Avec 67% de capital productif, le rendement affiché doit être ajusté.", styles['TableNotes']))

# =============================================================================
# 9. DISCUSSION
# =============================================================================
story.append(Paragraph('<a name="section9"/>9. Discussion', styles['SectionHeader']))

story.append(Paragraph('<a name="section9-1"/>9.1 Interprétation des résultats', styles['SubsectionHeader']))

story.append(Paragraph(
    "Pourquoi le HMM détruit-il de la valeur ? Trois mécanismes expliquent ce résultat "
    "contre-intuitif.",
    styles['FirstPara']
))

story.append(Paragraph(
    "<b>Coût d'opportunité du timing.</b> Le HMM n'est actif que 15-19% du temps (ETH/BTC). "
    "Or le FR est positif 79-84% du temps. Le gain d'évitement des pertes (~20% du temps) "
    "ne compense pas le manque à gagner sur les ~65% de périodes profitables que le HMM rate.",
    styles['Body']
))

story.append(Paragraph(
    "<b>Dégradation des probabilités filtrées.</b> Les probabilités forward-only sont plus "
    "bruitées que les probabilités smoothed. Le seuil strict P>0.8 exclut de nombreuses "
    "périodes où le FR est positif mais où la confiance du HMM est insuffisante (0.5-0.8).",
    styles['Body']
))

story.append(Paragraph(
    "<b>Persistance du FR.</b> L'autocorrélation élevée (ACF lag-1 = 0.42-0.53) signifie que "
    "le FR ne change pas de signe fréquemment. Un buy-and-hold capte cette persistance "
    "naturellement, tandis que le market timing tente de prédire des transitions rares et "
    "imprévisibles. Ce résultat est cohérent avec Burnside et al. (2011) : le rendement du "
    "carry est une prime de risque, pas de l'alpha exploitable par du timing.",
    styles['Body']
))

story.append(Paragraph('<a name="section9-2"/>9.2 Limites de l\'étude', styles['SubsectionHeader']))

story.append(Paragraph(
    "(1) <b>Échantillon unique</b> : données exclusivement Binance. (2) <b>Pas de slippage</b> : "
    "frais forfaitaires sans impact de marché. (3) <b>Taux d'emprunt DeFI proxy</b> : l'utilisation "
    "des taux historiques Aave USDT implique que la liquidité d'emprunt serait suffisante pour scaler la stratégie sans faire exploser les taux. (4) <b>Modèle unique</b> : seul "
    "le HMM gaussien a été testé ; LSTM ou XGBoost pourraient différer. (5) <b>stETH depeg</b> : "
    "le risque de depeg (0.93 en juin 2022) n'est pas pleinement modélisé. (6) <b>Taille "
    "d'échantillon effective</b> : avec DW=0.53-0.60, l'échantillon effectif est bien inférieur "
    "aux 3,639 observations nominales.",
    styles['FirstPara']
))

story.append(Paragraph('<a name="section9-3"/>9.3 Comparaison avec la littérature', styles['SubsectionHeader']))

story.append(Paragraph(
    "Nos résultats sont cohérents avec : Koijen et al. (2018) sur le carry comme facteur de "
    "risque ; Brunnermeier et al. (2009) sur les currency crashes (équivalent des liquidation "
    "cascades crypto) ; Makarov & Schoar (2020) sur la compression des opportunités d'arbitrage "
    "crypto avec l'institutionnalisation (FR de 14% en 2020-2021 -&gt; 4% en 2025).",
    styles['FirstPara']
))

story.append(Paragraph('<a name="section9-4"/>9.4 Généralisabilité', styles['SubsectionHeader']))

story.append(Paragraph(
    "<b>Temporelle.</b> Le bull run 2021 (+38%) tire la moyenne vers le haut. Sans 2021, le "
    "rendement serait significativement plus faible. La fenêtre récente 2025-2026 suggère une "
    "normalisation du FR vers des niveaux proches du borrow. <b>Cross-exchange.</b> À vérifier "
    "sur OKX, Bybit. <b>Cross-asset.</b> SOL montre que l'arbitrage ne fonctionne pas "
    "universellement ; seuls les actifs à FR structurellement positif (ETH, BTC) sont viables.",
    styles['FirstPara']
))

# =============================================================================
# 10. CONCLUSION
# =============================================================================
story.append(Paragraph('<a name="section10"/>10. Conclusion', styles['SectionHeader']))

story.append(Paragraph(
    "Cette étude apporte trois contributions principales, validées par une méthodologie "
    "rigoureuse corrigeant les biais de look-ahead et d'autocorrélation.",
    styles['FirstPara']
))

story.append(Paragraph(
    "<b>Premièrement</b>, le funding rate arbitrage est un carry trade cyclique, pas une "
    "stratégie d'alpha. Sur six ans, le buy-and-hold génère +7.67%/an sur ETH (Sharpe 9.39), "
    "mais avec une variance considérable : +38% en 2021, -5% en 2022.",
    styles['Body']
))

story.append(Paragraph(
    "<b>Deuxièmement</b>, le timing de marché par HMM détruit de la valeur (t=-4.01, p<0.001). "
    "Le grid search confirme : 0% des 589 combinaisons sont profitables. Le timing réduit "
    "l'exposition aux périodes positives plus qu'il n'évite les pertes.",
    styles['Body']
))

story.append(Paragraph(
    "<b>Troisièmement</b>, le yield stacking est la seule source d'alpha additionnelle. "
    "L'ajout du stETH yield transforme le rendement de +7.67% en +11.17% (Sharpe 13.68), "
    "générant un excess return de +4.94% au-dessus des T-Bills. Ethena Labs valide ce modèle "
    "à grande échelle (~5 milliards de TVL).",
    styles['Body']
))


# =============================================================================
# RÉFÉRENCES
# =============================================================================
story.append(Paragraph('<a name="references"/>Références', styles['SectionHeader']))

references = [
    "[1] Brunnermeier, M.K., Nagel, S., & Pedersen, L.H. (2009). <link href='https://doi.org/10.1086/593088' color='blue'><u>Carry Trades and Currency Crashes</u></link>. <i>NBER Macroeconomics Annual</i>, 23, 313-347.",
    "[2] Burnside, C., Eichenbaum, M., & Rebelo, S. (2011). <link href='https://doi.org/10.1146/annurev-financial-102710-144850' color='blue'><u>Carry Trade and Momentum in Currency Markets</u></link>. <i>Annual Review of Financial Economics</i>, 3, 511-535.",
    "[3] Burnside, C., Eichenbaum, M., Kleshchelski, I., & Rebelo, S. (2011). <link href='https://doi.org/10.1093/rfs/hhq138' color='blue'><u>Do Peso Problems Explain the Returns to the Carry Trade?</u></link> <i>Review of Financial Studies</i>, 24(3), 853-891.",
    "[4] Koijen, R.S.J., Moskowitz, T.J., Pedersen, L.H., & Vrugt, E.B. (2018). <link href='https://doi.org/10.1016/j.jfineco.2017.11.002' color='blue'><u>Carry</u></link>. <i>Journal of Financial Economics</i>, 127(2), 197-225.",
    "[5] Lustig, H., & Verdelhan, A. (2007). <link href='https://doi.org/10.1257/aer.97.1.89' color='blue'><u>The Cross Section of Foreign Currency Risk Premia</u></link>. <i>American Economic Review</i>, 97(1), 89-117.",
    "[6] Lustig, H., Roussanov, N., & Verdelhan, A. (2011). <link href='https://doi.org/10.1093/rfs/hhr068' color='blue'><u>Common Risk Factors in Currency Markets</u></link>. <i>Review of Financial Studies</i>, 24(11), 3731-3777.",
    "[7] Ang, A., & Bekaert, G. (2002). <link href='https://doi.org/10.1198/073500102317351930' color='blue'><u>Regime Switches in Interest Rates</u></link>. <i>Journal of Business & Economic Statistics</i>, 20(2), 163-182.",
    "[8] Ang, A., & Bekaert, G. (2002). <link href='https://doi.org/10.1093/rfs/15.4.1137' color='blue'><u>International Asset Allocation With Regime Shifts</u></link>. <i>Review of Financial Studies</i>, 15(4), 1137-1187.",
    "[9] Baum, L.E., Petrie, T., Soules, G., & Weiss, N. (1970). <link href='https://doi.org/10.1214/aoms/1177697196' color='blue'><u>A Maximization Technique in HMMs</u></link>. <i>Annals of Mathematical Statistics</i>, 41(1), 164-171.",
    "[10] Guidolin, M., & Timmermann, A. (2007). <link href='https://doi.org/10.1016/j.jedc.2006.09.006' color='blue'><u>Asset Allocation Under Multivariate Regime Switching</u></link>. <i>Journal of Economic Dynamics and Control</i>, 31(11), 3503-3544.",
    "[11] Hamilton, J.D. (1989). <link href='https://doi.org/10.2307/1912559' color='blue'><u>A New Approach to Nonstationary Time Series</u></link>. <i>Econometrica</i>, 57(2), 357-384.",
    "[12] Hardy, M.R. (2001). <link href='https://doi.org/10.1080/10920277.2001.10595984' color='blue'><u>A Regime-Switching Model of Long-Term Stock Returns</u></link>. <i>North American Actuarial Journal</i>, 5(2), 41-53.",
    "[13] Kim, C.-J., & Nelson, C.R. (1999). <i>State-Space Models with Regime Switching</i>. MIT Press.",
    "[14] Rabiner, L.R. (1989). <link href='https://doi.org/10.1109/5.18626' color='blue'><u>A Tutorial on Hidden Markov Models</u></link>. <i>Proceedings of the IEEE</i>, 77(2), 257-286.",
    "[15] Alexander, C., & Heck, D.F. (2020). Crypto-Currency Perpetual Futures. Working paper, University of Sussex.",
    "[16] Liu, Y., & Tsyvinski, A. (2021). <link href='https://doi.org/10.1093/rfs/hhaa113' color='blue'><u>Risks and Returns of Cryptocurrency</u></link>. <i>Review of Financial Studies</i>, 34(6), 2689-2727.",
    "[17] Makarov, I., & Schoar, A. (2020). <link href='https://doi.org/10.1016/j.jfineco.2019.07.001' color='blue'><u>Trading and Arbitrage in Cryptocurrency Markets</u></link>. <i>Journal of Financial Economics</i>, 135(2), 293-319.",
    "[18] Newey, W.K., & West, K.D. (1987). <link href='https://doi.org/10.2307/1913610' color='blue'><u>A Simple, Positive Semi-definite, Heteroskedasticity and Autocorrelation Consistent Covariance Matrix</u></link>. <i>Econometrica</i>, 55(3), 703-708.",
    "[19] Politis, D.N., & Romano, J.P. (1994). <link href='https://doi.org/10.1080/01621459.1994.10476870' color='blue'><u>The Stationary Bootstrap</u></link>. <i>Journal of the American Statistical Association</i>, 89(428), 1303-1313.",
    "[20] Cornell, B., & French, K.R. (1983). <link href='https://doi.org/10.1002/fut.3990030102' color='blue'><u>The Pricing of Stock Index Futures</u></link>. <i>Journal of Futures Markets</i>, 3(1), 1-14.",
    "[21] Brennan, M.J., & Schwartz, E.S. (1990). <link href='https://doi.org/10.1086/296491' color='blue'><u>Arbitrage in Stock Index Futures</u></link>. <i>Journal of Business</i>, 63(1), S7-S31.",
    "[22] Werner, S.M., Perez, D., Gudgeon, L., Klages-Mundt, A., Harz, D., & Knottenbelt, W.J. (2022). <link href='https://arxiv.org/abs/2101.08778' color='blue'><u>SoK: Decentralized Finance (DeFi)</u></link>. <i>arXiv:2101.08778</i>.",
    "[23] Hayes, A. (2016). <link href='https://www.bitmex.com/app/perpetualContractsGuide' color='blue'><u>BitMEX Perpetual Swap</u></link>. Technical Documentation.",
    "[24] CoinGecko (2024). <link href='https://www.coingecko.com/en/publications/reports' color='blue'><u>Annual Crypto Industry Report 2024</u></link>.",
    "[25] AMINA Bank (2025). <link href='https://www.aminabank.com/research' color='blue'><u>Crypto Market Structure Report, Q3 2025</u></link>.",
    "[26] CoinGlass (2025). <link href='https://www.coinglass.com/pro/futures/BTC' color='blue'><u>Bitcoin Futures Open Interest Data</u></link>.",
    "[27] Ethena Labs (2024). <link href='https://ethena.fi/documents' color='blue'><u>USDe: Internet Bond</u></link>. Whitepaper.",
    "[28] Lido Finance (2024). <link href='https://docs.lido.fi' color='blue'><u>stETH Liquid Staking Protocol</u></link>. Documentation.",
]

ref_style = ParagraphStyle(name='Reference', fontSize=8.5, textColor=BLACK, fontName=FONT_REGULAR,
                           leading=12, spaceBefore=2, spaceAfter=2, leftIndent=0.8*cm, firstLineIndent=-0.8*cm)

for ref in references:
    story.append(Paragraph(ref, ref_style))

# =============================================================================
# BUILD PDF AVEC NUMÉROS DE PAGE
# =============================================================================

def add_page_number(canvas, doc):
    """Ajoute le numéro de page en bas de chaque page"""
    page_num = canvas.getPageNumber()
    text = f"{page_num}"
    canvas.saveState()
    canvas.setFont(FONT_REGULAR, 9)
    canvas.drawCentredString(10.5*cm, 1.5*cm, text)
    canvas.restoreState()

doc.build(story, onFirstPage=add_page_number, onLaterPages=add_page_number)
print("PDF généré avec succès !")
