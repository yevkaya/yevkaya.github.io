"""Turkish and German texts of the parts of Fig. 1 that the script writes while the figure runs (chapter and step titles,
running text, class names).  Static texts of the card and of the detailed view are ordinary page text and are translated
by tools/i18n.py; the entries for them are in i18n_page.py.
Short labels have every word capitalised, running text is ordinary prose; symbols and numbers are the same in all languages.
The vocabulary follows the rest of the site: bağ / Link, sıçratma / Quench, hoplama / Hüpfen, hapsetme-benzeri / confinementartig.
SVG: lettering inside the graphics of the detailed view, replaced by the script (keys are the English text of the <text> nodes).
DEC: decimal sign; the texts below are written with a point and converted here, the script formats its own numbers with it."""
I = lambda x: f'<i>{x}</i>'
L = lambda k: f'<i>ℓ</i><sub>{k}</sub>'
m, t, g, Q = I('m'), I('t'), I('g'), I('Q')
QB = '<span class="f1c-bar"><i>Q</i></span>'
PC, P1 = '<i>P</i><sub>conn</sub>', '<i>P</i><sub>1ff</sub>'
TH = '<i>t</i><sub>h</sub>'
ORDER = ["vac", "ins", "gs", "bulk", "j8", "j2", "j1", "tube", "gs4", "quench", "b28", "b1", "pairs", "wd", "ret"]

UI = {
 "tr": dict(
  PH=[["Vakum", f"Kaynak Yok · {I('κ')} &gt; 0 İçin Çizildi"], ["Statik Yükler", f"{m} = 0.5’te Taban Durumu"],
      ["Akı Tüpü", f"Oluşum Rampası · {m}({t}) = 0.5 + 3.5&#8201;{t}/4"], ["Akı Tüpü", f"Referans · {m} = 4’te Taban Durumu"],
      ["Sicim Kopması", f"Kopma Sıçratması · {m}: 4 → 0.5"], ["Sicim Kopması", f"Pencerenin Sonu · {t} = 2"], ["Vakum", "Kaynaklar Kaldırıldı"]],
  CHN=["01 Vakum", "02 Statik Yükler", "03 Akı Tüpü", "04 Sicim Kopması", "↺ Vakum"], STEPF="Adım {i} / {n}",
  CLS={"conn": "Bağlı", "1ff": "Bir Akısız Uç", "2ff": "İki Akısız Uç", "0ff": "Bağlı Değil, Akısız Uç Yok"},
  TXT=dict(playing="Oynuyor", paused="Durdu", pause="Zaman evrimini duraklat", play="Zaman evrimini oynat", vac="Vakum", gs="Taban Durumu",
           nodrawn="Vakum · Kaynak Yok", nosrc="Kaynak Yok", conn="bağlı", gss="TD"),
  DEC=",",
  SVG={"GLUEBALL CLUSTER": "GLUEBALL KÜMESİ", "Ring Resonance · κ > 0": "Halka Rezonansı · κ > 0",
       "Flux Tube Formed": "Akı Tüpü Oluştu", "CONFINEMENT-LIKE STRING": "HAPSETME-BENZERİ SİCİM",
       "String Broken": "Sicim Koptu", "SCREENING-LIKE REGIME": "PERDELEME-BENZERİ REJİM",
       "MATTER CLUSTERS": "MADDE KÜMELERİ", "q q̄ Colour Singlets": "q q̄ Renk Singletleri",
       "Pair At The Junction": "Kavşakta Çift", "One Link Of Flux": "Bir Akı Bağı", "Annihilation · −δ₁": "Yok Oluş · −δ₁", "Creation · +δ₁": "Oluşum · +δ₁",
       "String · 3g²/2": "Sicim · 3g²/2", "One Pair · 2m + 3g²/8": "Tek Çift · 2m + 3g²/8", "Two Pairs · 4m": "İki Çift · 4m"},
  ST=dict(
   vac=["Glueball Rezonansı", "Her renk yükü eşlenmiş durumda. Bir altıgenin çevresindeki altı singlet, iki örtü arasında gidip gelir: plaket teriminin sürdüğü bir glueball kümesi, yanında iki madde kümesi."],
   ins=["Kaynaklar Yerleştirildi", f"İki klasik kaynak, {I('q')}<sup>3</sup> = ±1, yamanın iki ucuna yerleştirilir. Bu başka bir Gauss sektörü seçer; bir zaman adımı değildir."],
   gs=["Giydirilmiş Taban Durumu", f"{m} = 0.5’te taban durumu. Hafif çiftler kaynakları giydirir ve akı onları nadiren birleştirir: {PC} = 0.029; 0.64 ağırlıkla tam olarak bir kaynak akı taşımaz."],
   bulk=["Hacim Çiftleri Yok Oluyor", f"Kütle artmaya başlar ve her kuark–antikuark çifti artık 2{m} tutar. Koridorun dışındaki çiftler önce yok olur."],
   j8=[f"Çift Yok Oluşu · {L(8)}", "İki singlet kümesi arasındaki kuark ile antikuark bağ üzerinde karşılaşır ve yok olur. Kümeler kaynaşır, sicim bir bağ kazanır."],
   j2=[f"Çift Yok Oluşu · {L(2)}", f"Aynı adım bir sonraki kavşakta: sicim {QB} tarafından {Q} yönüne büyür. Her kaynaşma 2{m} kütle enerjisini 3{g}²/8 elektrik enerjisiyle takas eder."],
   j1=[f"Çift Yok Oluşu · {L(1)}", f"Son çift, o ana dek akı taşımayan {Q} kaynağının yanında yok olur. Artık kaynakları kesintisiz tek bir singlet zinciri birleştirir."],
   tube=["Akı Tüpü Oluştu", f"Kesintisiz tek bir singlet zinciri {Q} ile {QB} kaynaklarını birbirine bağlıyor: hapsetme-benzeri bir sicim. Kesin rampada bağlı sınıf {t} = 4 anında 0.477 değerine ulaşır."],
   gs4=[f"{m} = 4’te Taban Durumu", f"Sıçratmanın başlangıç durumu: {m} = 4 için taban durumu, hapsetme-benzeri sicim tam ağırlıkta, {PC} = 0.932. Sıçratma rampanın sonundan değil, buradan başlar."],
   quench=["Kütle Sıçratması", f"{t} = 0 anında kütle 0.5 değerine düşer. Bir çift artık neredeyse bir akı bağının serbest bıraktığı kadar tutar; hoplama, {TH} = 1 {I('J')}, sicim üzerinde çift yaratabilir."],
   b28=[f"Çift Oluşumu · {L(2)}, {L(8)}", "Vakumdan iki kuark–antikuark çifti koridor bağları üzerinde ortaya çıkar ve zinciri renksiz üç parçaya böler. Kaynaklar artık bağlı değildir."],
   b1=[f"Çift Oluşumu · {L(1)}", f"{Q} kaynağının yanında üçüncü bir vakum çifti oluşur. Kuarkı kaynak köşesinde kalır: {Q} akısız kalır; kesin sıçratmanın baskın sonucu budur ({t} = 1.75 anında {P1} = 0.594)."],
   pairs=["Perdeleme-Benzeri Rejim", f"Vakum kuarkları kaynakları giydirir ve bağlı akı geri dönmez: {t} = 20 anına kadar {PC} = 0.04–0.13. Bu, hafif maddeyle perdelemedir; termal deconfinement değildir."],
   wd=["Kaynaklar Kaldırıldı", "Kaynaklar yeniden çıkarılır; yama vakum sektörüne döner."],
   ret=["Vakum Geri Geldi", "Glueball kümesi eskisi gibi rezonansa girer."])),
 "de": dict(
  PH=[["Vakuum", f"Keine Quellen · Gezeichnet Für {I('κ')} &gt; 0"], ["Statische Ladungen", f"Grundzustand Bei {m} = 0.5"],
      ["Flussschlauch", f"Formationsrampe · {m}({t}) = 0.5 + 3.5&#8201;{t}/4"], ["Flussschlauch", f"Referenz · Grundzustand Bei {m} = 4"],
      ["String-Breaking", f"Breaking-Quench · {m}: 4 → 0.5"], ["String-Breaking", f"Ende Des Fensters · {t} = 2"], ["Vakuum", "Quellen Entfernt"]],
  CHN=["01 Vakuum", "02 Statische Ladungen", "03 Flussschlauch", "04 String-Breaking", "↺ Vakuum"], STEPF="Schritt {i} Von {n}",
  CLS={"conn": "Verbunden", "1ff": "Ein Flussfreier Endpunkt", "2ff": "Zwei Flussfreie Endpunkte", "0ff": "Getrennt, Keiner Flussfrei"},
  TXT=dict(playing="Läuft", paused="Pausiert", pause="Zeitentwicklung anhalten", play="Zeitentwicklung abspielen", vac="Vakuum", gs="Grundzustand",
           nodrawn="Vakuum · Keine Quellen", nosrc="Keine Quellen", conn="verbunden", gss="GZ"),
  DEC=",",
  SVG={"GLUEBALL CLUSTER": "GLUEBALL-CLUSTER", "Ring Resonance · κ > 0": "Ringresonanz · κ > 0",
       "Flux Tube Formed": "Flussschlauch Gebildet", "CONFINEMENT-LIKE STRING": "CONFINEMENTARTIGER STRING",
       "String Broken": "String Gebrochen", "SCREENING-LIKE REGIME": "ABSCHIRMUNGSARTIGES REGIME",
       "MATTER CLUSTERS": "MATERIE-CLUSTER", "q q̄ Colour Singlets": "q q̄ Farbsinguletts",
       "Pair At The Junction": "Paar An Der Nahtstelle", "One Link Of Flux": "Ein Fluss-Link", "Annihilation · −δ₁": "Vernichtung · −δ₁", "Creation · +δ₁": "Erzeugung · +δ₁",
       "String · 3g²/2": "String · 3g²/2", "One Pair · 2m + 3g²/8": "Ein Paar · 2m + 3g²/8", "Two Pairs · 4m": "Zwei Paare · 4m"},
  ST=dict(
   vac=["Glueball-Resonanz", "Jede Farbladung ist gepaart. Sechs Singuletts um ein Sechseck wechseln zwischen seinen zwei Überdeckungen: ein Glueball-Cluster, getrieben vom Plakettenterm, neben zwei Materie-Clustern."],
   ins=["Quellen Gesetzt", f"Zwei klassische Quellen, {I('q')}<sup>3</sup> = ±1, werden an die beiden Enden des Patches gesetzt. Das wählt einen anderen Gauß-Sektor; es ist kein Zeitschritt."],
   gs=["Bekleideter Grundzustand", f"Grundzustand bei {m} = 0.5. Leichte Paare bekleiden die Quellen, und Fluss verbindet sie selten: {PC} = 0.029; mit Gewicht 0.64 trägt genau eine Quelle keinen Fluss."],
   bulk=["Bulk-Paare Vernichten Sich", f"Die Masse beginnt zu steigen, und jedes Quark-Antiquark-Paar kostet nun 2{m}. Die Paare abseits des Korridors vernichten sich zuerst."],
   j8=[f"Paarvernichtung · {L(8)}", "Quark und Antiquark zwischen zwei Singulett-Clustern treffen sich auf dem Link und vernichten sich. Die Cluster verschmelzen, der String gewinnt einen Link."],
   j2=[f"Paarvernichtung · {L(2)}", f"Derselbe Schritt eine Nahtstelle weiter: Der String wächst von {QB} auf {Q} zu. Jede Verschmelzung tauscht 2{m} Massenenergie gegen 3{g}²/8 elektrische Energie."],
   j1=[f"Paarvernichtung · {L(1)}", f"Das letzte Paar vernichtet sich neben {Q}, das bis dahin keinen Fluss trug. Von hier an verbindet eine durchgehende Kette von Singuletts die Quellen."],
   tube=["Flussschlauch Gebildet", f"Eine durchgehende Kette von Singuletts bindet nun {Q} und {QB}: ein confinementartiger String. In der exakten Rampe erreicht die verbundene Klasse 0.477 bei {t} = 4."],
   gs4=[f"Grundzustand Bei {m} = 4", f"Ausgangszustand des Quenchs: der Grundzustand bei {m} = 4, der confinementartige String mit vollem Gewicht, {PC} = 0.932. Der Quench startet hier, nicht am Ende der Rampe."],
   quench=["Massen-Quench", f"Bei {t} = 0 fällt die Masse auf 0.5. Ein Paar kostet nun fast genau so viel, wie ein Fluss-Link freisetzt, und das Hüpfen, {TH} = 1 {I('J')}, kann Paare auf dem String erzeugen."],
   b28=[f"Paarerzeugung · {L(2)}, {L(8)}", "Zwei Quark-Antiquark-Paare treten auf Korridor-Links aus dem Vakuum und zerschneiden die Kette in drei farbneutrale Stücke. Die Quellen sind nicht mehr verbunden."],
   b1=[f"Paarerzeugung · {L(1)}", f"Neben {Q} entsteht ein drittes Vakuumpaar. Sein Quark bleibt auf dem Quellvertex: {Q} bleibt ohne Fluss, das führende Ergebnis des exakten Quenchs ({P1} = 0.594 bei {t} = 1.75)."],
   pairs=["Abschirmungsartiges Regime", f"Vakuumquarks bekleiden die Quellen, und der verbundene Fluss bleibt aus: {PC} = 0.04–0.13 bis {t} = 20. Das ist Abschirmung durch leichte Materie, kein thermisches Deconfinement."],
   wd=["Quellen Entfernt", "Die Quellen werden wieder entfernt; der Patch kehrt in den Vakuumsektor zurück."],
   ret=["Vakuum Wiederhergestellt", "Der Glueball-Cluster resoniert wie zuvor."])),
}
import re


def _dec(x, sign):
    """decimal sign of the language in running text (never inside tags or entities)"""
    if isinstance(x, str): return "".join(p if p.startswith("<") else re.sub(r"(?<=\d)\.(?=\d)", sign, p) for p in re.split(r"(<[^>]+>)", x))
    if isinstance(x, list): return [_dec(v, sign) for v in x]
    if isinstance(x, dict): return {k: _dec(v, sign) for k, v in x.items()}
    return x


for lang, d in UI.items():
    for part in ("PH", "ST"): d[part] = _dec(d[part], d["DEC"])
    assert len(d["PH"]) == 7 and len(d["CHN"]) == 5 and sorted(d["ST"]) == sorted(ORDER) and sorted(d["CLS"]) == ["0ff", "1ff", "2ff", "conn"], lang
