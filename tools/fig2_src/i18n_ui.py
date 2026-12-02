"""Turkish and German texts that the script of Fig. 2 writes while it runs: per entry of the dictionary its title ({EQ} is the
double arrow), the name on the rail, the subtitle, the three steps (title, running text), the labels of the three live numbers,
the tag on the stage; the tooltip rows of the explorer; and the lettering inside the graphics (SVG), which the page translation
does not reach.  Formulas stay as they are; decimals use a comma."""

NUMS = [['<i>λ</i>', '<i>R</i> / <i>ℓ</i><sub>s</sub>', '<i>α</i>′ / <i>R</i>²'],
        None,
        ['<i>Δ</i>', '<i>m</i>²<i>R</i>²', '<i>ν</i> = |<i>Δ</i> − 2|'],
        ['<i>λ</i>', 'ln⟨<i>W</i>⟩', '⟨<i>n</i>⟩'],
        ['<i>T</i> / <i>T</i><sub>0</sub>', '<i>z</i><sub>h</sub> / <i>z</i><sub>h,0</sub>', '<i>s</i> / <i>N</i>²<i>T</i><sub>0</sub>³'],
        ['<i>ℓT</i>', '<i>z</i><sub>*</sub> / <i>z</i><sub>h</sub>', 'Δ<i>S</i> / <i>s</i>&#8201;Vol']]
F = dict(
    c1='<i>ℓ</i><sub>s</sub> / <i>R</i> = <i>λ</i><sup>−1/4</sup>', c2='<i>μ</i> ∝ 1 / <i>z</i>', c3='<i>m</i>²<i>R</i>² = <i>Δ</i>(<i>Δ</i> − 4)',
    c4='⟨<i>W</i>⟩ = 2<i>I</i><sub>1</sub>(√<i>λ</i>) / √<i>λ</i>', c5='<i>T</i> = 1 / π<i>z</i><sub>h</sub>',
    c6='<i>S</i><sub><i>A</i></sub> = Area(<i>γ</i><sub><i>A</i></sub>) / 4<i>G</i><sub>N</sub>',
    s5='<i>s</i> = (π²/2)<i>N</i>²<i>T</i>³ · <i>η</i> / <i>s</i> = 1/4π')
SUB = dict(
    c1='<i>g</i><sub>s</sub> = <i>λ</i> / 4π<i>N</i> → 0', c2='<i>ds</i>² = <i>R</i>²(<i>dz</i>² + <i>dx</i>²) / <i>z</i>²',
    c3='<i>K</i><sub><i>Δ</i></sub> ∝ (<i>z</i> / (<i>z</i>² + <i>x</i>²))<sup><i>Δ</i></sup>', c5='<i>f</i>(<i>z</i>) = 1 − <i>z</i>⁴ / <i>z</i><sub>h</sub>⁴')

UI = {
    "tr": {
        "CH": [
            {"t": "Bağlaşım{EQ}Eğrilik", "rail": "Bağlaşım", "sub": "Düzlemsel Limit · " + SUB['c1'],
             "beats": [
                 ["Zayıf Bağlaşım", "<i>λ</i> ≪ 1 için ayar teorisi Feynman diyagramlarıyla hesaplanır. Hacimde sicim, eğrilik yarıçapı kadar büyüktür, "
                  "<i>ℓ</i><sub>s</sub> / <i>R</i> = <i>λ</i><sup>−1/4</sup> &gt; 1: hiçbir geometriye güvenilemez."],
                 ["Hiçbir Taraf Basit Değil", "<i>λ</i> ∼ 1 civarında iki açılım da geçerliliğini yitirir. Buradaki kesin sonuçlar her bağlaşımda geçerli "
                  "yöntemlerden gelir: süpersimetrik lokalizasyon ve integrabilite."],
                 ["Klasik Kütleçekim", "<i>λ</i> ≫ 1 için sicim eğrilik yarıçapından çok daha küçüktür ve noktasal bir parçacık gibi hareket eder: "
                  "AdS<sub>5</sub> × S<sup>5</sup> üzerindeki klasik süperkütleçekim, güçlü bağlaşımlı ayar teorisini hesaplar; düzeltmeler "
                  "<i>λ</i><sup>−1/2</sup>’nin kuvvetleri biçimindedir."]],
             "tag": ["Sicim Uzunluğu", F['c1'], "Bir AdS Yarıçapına Göre Ölçekli Çizildi"], "nums": NUMS[0]},
            {"t": "Enerji{EQ}Derinlik", "rail": "Derinlik", "sub": "Saf AdS<sub>5</sub> · " + SUB['c2'],
             "beats": [
                 ["Morötesi", "Sınırın yakınında bükülme çarpanı <i>R</i>/<i>z</i> büyüktür: öz boyutu sabit bir hacim nesnesi, ayar teorisinin küçük ve "
                  "yüksek enerjili bir uyarılmasıdır."],
                 ["Aynı Top, Daha Büyük Görüntü", "Top öz yarıçapını, 0,6 <i>R</i>, korur ve her derinlikte döşemenin aynı birkaç hücresini kaplar. "
                  "Sınırdaki görüntüsü <i>z</i> ile büyür, enerjisi 1/<i>z</i> ile düşer."],
                 ["Kızılötesi", "Hacmin derinlerinde uzun mesafeler ve düşük enerjiler yatar. Radyal yön, ayar teorisinin enerji ölçeğidir: içeri doğru "
                  "ilerlemek, morötesinden kızılötesine akmaktır."]],
             "tag": ["Enerji Ölçeği", F['c2'], "Döşemenin Her Hücresi Aynı Öz Boyuttadır"],
             "nums": ['<i>z</i> / <i>z</i><sub>0</sub>', '<i>μ</i> / <i>μ</i><sub>0</sub>', 'Görüntü / <i>z</i><sub>0</sub>']},
            {"t": "Operatör{EQ}Alan", "rail": "Alanlar", "sub": "Skaler Alan · " + SUB['c3'],
             "beats": [
                 ["Alternatif Kuantumlama", "−4 ≤ <i>m</i>²<i>R</i>² &lt; −3 için alanın sınır yakınındaki iki düşüşü de normalize edilebilirdir ve "
                  "ikisinden biri kaynak rolünü üstlenebilir: unitarite sınırı <i>Δ</i> = 1’e kadar 1 ≤ <i>Δ</i> &lt; 2 boyutlarına izin verilir."],
                 ["BF Sınırının Üstünde", "AdS’de negatif bir kütle karesi, Breitenlohner–Freedman sınırına, <i>m</i>²<i>R</i>² = −4, kadar kararlıdır. "
                  "Kiral birincil operatörler Tr&#8201;<i>X</i><sup><i>k</i></sup> için <i>Δ</i> = <i>k</i>’dir; en hafifi, <i>Δ</i> = 2, tam olarak sınırın üzerindedir."],
                 ["Marjinal Ve İlgisiz", "<i>Δ</i> = 4’te alan kütlesizdir; Tr&#8201;<i>F</i>² ile eşleşen dilaton gibi. <i>Δ</i> büyüdükçe alan kaynağına "
                  "daha sıkı sarılır ve korelasyonlar 1/|<i>x</i>|<sup>2<i>Δ</i></sup> gibi düşer."]],
             "tag": ["Kütle ⟷ Boyut", F['c3'], "Sınır-Hacim Yayıcısının Eş-Değer Küreleri"], "nums": NUMS[2]},
            {"t": "Wilson Döngüsü{EQ}Sicim", "rail": "Wilson Döngüleri", "sub": "Dairesel Döngü · Her <i>λ</i>’da Kesin, <i>N</i> → ∞",
             "beats": [
                 ["Gökkuşağı Diyagramları", "Zayıf bağlaşımda döngü, uçları üzerinde biten gluon ve skaler yayıcılarla giydirilir. Daire için yalnızca "
                  "düzlemsel gökkuşağı diyagramları katkı verir: ⟨<i>W</i>⟩ = 1 + <i>λ</i>/8 + <i>λ</i>²/192 + …"],
                 ["Her Mertebeye Toplanmış", "Gökkuşakları, kesin çözülen Gauss tipi bir matris modeli oluşturur: ⟨<i>W</i>⟩ = 2<i>I</i><sub>1</sub>(√<i>λ</i>) / √<i>λ</i>. "
                  "Terimleri ortalamada ⟨<i>n</i>⟩ yayıcı taşır, büyük <i>λ</i>’da yaklaşık √<i>λ</i>/2: giderek daha çok kirişli diyagramlar diski doldurur."],
                 ["Sicim Dünya-Yaprağı", "Güçlü bağlaşımda döngü bir sicim dünya-yaprağını sınırlar: <i>x</i>² + <i>z</i>² = <i>a</i>² yarımküresi. "
                  "Düzenlileştirilmiş alanı ⟨<i>W</i>⟩ ≈ e<sup>√<i>λ</i></sup> verir; bu, kesin sonucun büyük-<i>λ</i> limitidir."]],
             "tag": ["Dairesel Döngü", F['c4'], "Kirişler: ⟨<i>n</i>⟩, Ortalama Yayıcı Sayısı"], "nums": NUMS[3]},
            {"t": "Sıcaklık{EQ}Ufuk", "rail": "Sıcaklık", "sub": "Düzlemsel Kara Bran · " + SUB['c5'],
             "beats": [
                 ["Hawking Sıcaklığı", "Sonlu sıcaklıkta hacim düzlemsel bir ufukta biter ve ufkun Hawking sıcaklığı ayar teorisinin sıcaklığıdır: "
                  "<i>T</i> = 1/π<i>z</i><sub>h</sub>. Plazma ne kadar sıcaksa ufuk sınıra o kadar yaklaşır."],
                 ["Entropi Alandır", "Entropi yoğunluğu, sınır hacmi başına ufuk alanının 4<i>G</i><sub>5</sub>’e bölümüdür: (<i>R</i>/<i>z</i><sub>h</sub>)³ / "
                  "4<i>G</i><sub>5</sub> = (π²/2)<i>N</i>²<i>T</i>³. Tabandaki hücrelerin öz boyutu sabittir; ufuk yükseldikçe daha çoğu sığar."],
                 ["Dörtte Üç", "Aynı alanlardan oluşan serbest bir gazın entropisi (2π²/3)<i>N</i>²<i>T</i>³’tür: güçlü bağlaşımlı plazma bunun ¾’ünü taşır. "
                  "Kayma viskozitesi <i>η</i>/<i>s</i> = 1/4π’dir, neredeyse mükemmel bir akışkanınki."]],
             "tag": ["Kara Bran", F['c5'], F['s5']], "nums": NUMS[4]},
            {"t": "Dolanıklık{EQ}Alan", "rail": "Dolanıklık", "sub": "<i>ℓ</i> Genişliğinde Şerit · <i>T</i> Sıcaklığında Kara Bran",
             "beats": [
                 ["Küçük Bölge", "Dar bir şerit kısa mesafeleri yoklar: minimal yüzeyi, geometrinin saf AdS<sub>5</sub> olduğu sınır yakınında kalır. "
                  "Sıcaklık yalnızca Δ<i>S</i> ∝ <i>ℓ</i>² ekler: dolanıklığın birinci yasası."],
                 ["Ufka Ulaşmak", "Şerit genişledikçe yüzey daha derine iner, <i>z</i><sub>*</sub> → <i>z</i><sub>h</sub>. Ufku asla geçmez: durağan bir "
                  "kara branda minimal yüzeyler dışarıda kalır."],
                 ["Hacim Yasası", "Geniş bir yüzey ufuk boyunca uzanır ve alanı genişlikle büyür: <i>S</i><sub><i>A</i></sub>’nın sıcaklıkla gelen kısmı "
                  "termal entropiye, <i>s</i>&#8201;Vol(<i>A</i>), yaklaşır."]],
             "tag": ["Ryu–Takayanagi", F['c6'], "AdS<sub>5</sub> Kara Branında Kesin Minimal Yüzey"], "nums": NUMS[5]}],
        "TIP": [[['<i>ℓ</i><sub>s</sub> / <i>R</i>'], ['<i>R</i> / <i>ℓ</i><sub>s</sub>']],
                [['<i>μ</i> / <i>μ</i><sub>0</sub>'], ['Görüntü / <i>z</i><sub>0</sub>']],
                [['<i>m</i>²<i>R</i>²'], ['<i>ν</i>']],
                [['Kesin'], ['Zayıf · <i>λ</i>/8'], ['Güçlü']],
                [['Ufuk'], ['Serbest Gaz'], ['Oran']],
                [['Δ<i>S</i> / <i>s</i>&#8201;Vol'], ['<i>z</i><sub>*</sub> / <i>z</i><sub>h</sub>']]],
        "STEPF": "Adım {i} / {n}",
        "TXT": {"playing": "Oynuyor", "paused": "Durdu", "pause": "Gezgini duraklat", "play": "Gezgini oynat"},
        "DEC": ",",
        "SVG": {"BOUNDARY ·": "SINIR ·", "BULK · STRINGS AND GRAVITY": "HACİM · SİCİMLER VE KÜTLEÇEKİM", "HORIZON ·": "UFUK ·",
                ") SYM · 3+1D": ") SYM · 3+1D", "AdS": "AdS",
                "No Closed Form": "Kapalı Formül Yok", "Weak Coupling": "Zayıf Bağlaşım", "Strong Coupling": "Güçlü Bağlaşım"},
    },
    "de": {
        "CH": [
            {"t": "Kopplung{EQ}Krümmung", "rail": "Kopplung", "sub": "Planarer Limes · " + SUB['c1'],
             "beats": [
                 ["Schwache Kopplung", "Für <i>λ</i> ≪ 1 wird die Eichtheorie mit Feynman-Diagrammen berechnet. Im Bulk ist der String so groß wie der "
                  "Krümmungsradius, <i>ℓ</i><sub>s</sub> / <i>R</i> = <i>λ</i><sup>−1/4</sup> &gt; 1: Keiner Geometrie ist zu trauen."],
                 ["Keine Seite Ist Einfach", "Um <i>λ</i> ∼ 1 versagen beide Entwicklungen. Exakte Ergebnisse kommen hier aus Methoden, die bei jeder Kopplung "
                  "gelten: supersymmetrische Lokalisierung und Integrabilität."],
                 ["Klassische Gravitation", "Für <i>λ</i> ≫ 1 ist der String viel kleiner als der Krümmungsradius und bewegt sich wie ein Punktteilchen: "
                  "Klassische Supergravitation auf AdS<sub>5</sub> × S<sup>5</sup> berechnet die stark gekoppelte Eichtheorie, mit Korrekturen in Potenzen "
                  "von <i>λ</i><sup>−1/2</sup>."]],
             "tag": ["Stringlänge", F['c1'], "Maßstabsgetreu Zu Einem AdS-Radius"], "nums": NUMS[0]},
            {"t": "Energie{EQ}Tiefe", "rail": "Tiefe", "sub": "Reines AdS<sub>5</sub> · " + SUB['c2'],
             "beats": [
                 ["Ultraviolett", "Nahe am Rand ist der Warp-Faktor <i>R</i>/<i>z</i> groß: Ein Bulk-Objekt fester Eigengröße ist eine kleine, "
                  "hochenergetische Anregung der Eichtheorie."],
                 ["Dieselbe Kugel, Größeres Bild", "Die Kugel behält ihren Eigenradius, 0,6 <i>R</i>, und bedeckt in jeder Tiefe dieselben wenigen Zellen "
                  "der Pflasterung. Ihr Bild auf dem Rand wächst wie <i>z</i>, ihre Energie fällt wie 1/<i>z</i>."],
                 ["Infrarot", "Tief im Bulk liegen große Abstände und niedrige Energien. Die radiale Richtung ist die Energieskala der Eichtheorie: "
                  "Der Weg nach innen führt vom Ultravioletten ins Infrarote."]],
             "tag": ["Energieskala", F['c2'], "Jede Zelle Der Pflasterung Hat Dieselbe Eigengröße"],
             "nums": ['<i>z</i> / <i>z</i><sub>0</sub>', '<i>μ</i> / <i>μ</i><sub>0</sub>', 'Bild / <i>z</i><sub>0</sub>']},
            {"t": "Operator{EQ}Feld", "rail": "Felder", "sub": "Skalarfeld · " + SUB['c3'],
             "beats": [
                 ["Alternative Quantisierung", "Für −4 ≤ <i>m</i>²<i>R</i>² &lt; −3 sind beide Randabfälle des Feldes normierbar, und jeder kann als "
                  "Quelle dienen: Dimensionen 1 ≤ <i>Δ</i> &lt; 2 sind erlaubt, bis hinab zur Unitaritätsschranke <i>Δ</i> = 1."],
                 ["Über Der BF-Schranke", "In AdS ist ein negatives Massenquadrat bis zur Breitenlohner-Freedman-Schranke stabil, <i>m</i>²<i>R</i>² = −4. "
                  "Die chiralen Primäroperatoren Tr&#8201;<i>X</i><sup><i>k</i></sup> haben <i>Δ</i> = <i>k</i>; der leichteste, <i>Δ</i> = 2, liegt genau auf der Schranke."],
                 ["Marginal Und Irrelevant", "Bei <i>Δ</i> = 4 ist das Feld masselos, wie das Dilaton, das zu Tr&#8201;<i>F</i>² gehört. Je größer <i>Δ</i>, "
                  "desto enger schmiegt sich das Feld an seine Quelle, und Korrelationen fallen wie 1/|<i>x</i>|<sup>2<i>Δ</i></sup> ab."]],
             "tag": ["Masse ⟷ Dimension", F['c3'], "Niveauflächen Des Bulk-Rand-Propagators"], "nums": NUMS[2]},
            {"t": "Wilson-Schleife{EQ}String", "rail": "Wilson-Schleifen", "sub": "Kreisförmige Schleife · Exakt Für Jedes <i>λ</i>, <i>N</i> → ∞",
             "beats": [
                 ["Regenbogendiagramme", "Bei schwacher Kopplung wird die Schleife von Gluon- und Skalarpropagatoren bekleidet, die auf ihr enden. "
                  "Für den Kreis tragen nur die planaren Regenbogendiagramme bei: ⟨<i>W</i>⟩ = 1 + <i>λ</i>/8 + <i>λ</i>²/192 + …"],
                 ["Zu Allen Ordnungen Summiert", "Die Regenbögen bilden ein Gaußsches Matrixmodell, das exakt gelöst ist: ⟨<i>W</i>⟩ = "
                  "2<i>I</i><sub>1</sub>(√<i>λ</i>) / √<i>λ</i>. Im Mittel tragen seine Terme ⟨<i>n</i>⟩ Propagatoren, etwa √<i>λ</i>/2 bei großem <i>λ</i>: "
                  "Diagramme mit immer mehr Sehnen füllen die Scheibe."],
                 ["Die String-Weltfläche", "Bei starker Kopplung berandet die Schleife eine String-Weltfläche, die Halbkugel <i>x</i>² + <i>z</i>² = <i>a</i>². "
                  "Ihre regularisierte Fläche ergibt ⟨<i>W</i>⟩ ≈ e<sup>√<i>λ</i></sup>, den Grenzwert des exakten Ergebnisses für großes <i>λ</i>."]],
             "tag": ["Kreisförmige Schleife", F['c4'], "Sehnen: ⟨<i>n</i>⟩, Die Mittlere Zahl Der Propagatoren"], "nums": NUMS[3]},
            {"t": "Temperatur{EQ}Horizont", "rail": "Temperatur", "sub": "Planare Schwarze Brane · " + SUB['c5'],
             "beats": [
                 ["Hawking-Temperatur", "Bei endlicher Temperatur endet der Bulk an einem planaren Horizont, und dessen Hawking-Temperatur ist die "
                  "Temperatur der Eichtheorie: <i>T</i> = 1/π<i>z</i><sub>h</sub>. Je heißer das Plasma, desto näher rückt der Horizont an den Rand."],
                 ["Entropie Ist Fläche", "Die Entropiedichte ist die Horizontfläche pro Randvolumen geteilt durch 4<i>G</i><sub>5</sub>: "
                  "(<i>R</i>/<i>z</i><sub>h</sub>)³ / 4<i>G</i><sub>5</sub> = (π²/2)<i>N</i>²<i>T</i>³. Die Zellen auf dem Boden haben eine feste Eigengröße; "
                  "je höher der Horizont steigt, desto mehr passen hinein."],
                 ["Drei Viertel", "Ein freies Gas derselben Felder hat (2π²/3)<i>N</i>²<i>T</i>³: Das stark gekoppelte Plasma trägt ¾ davon. "
                  "Seine Scherviskosität ist <i>η</i>/<i>s</i> = 1/4π, die einer nahezu perfekten Flüssigkeit."]],
             "tag": ["Schwarze Brane", F['c5'], F['s5']], "nums": NUMS[4]},
            {"t": "Verschränkung{EQ}Fläche", "rail": "Verschränkung", "sub": "Streifen Der Breite <i>ℓ</i> · Schwarze Brane Bei Temperatur <i>T</i>",
             "beats": [
                 ["Kleiner Bereich", "Ein schmaler Streifen tastet kurze Abstände ab: Seine Minimalfläche bleibt nahe am Rand, wo die Geometrie reines "
                  "AdS<sub>5</sub> ist. Die Temperatur fügt nur Δ<i>S</i> ∝ <i>ℓ</i>² hinzu, das erste Gesetz der Verschränkung."],
                 ["Den Horizont Erreichen", "Wird der Streifen breiter, reicht die Fläche tiefer, <i>z</i><sub>*</sub> → <i>z</i><sub>h</sub>. Sie überquert "
                  "den Horizont nie: In einer statischen schwarzen Brane bleiben Minimalflächen außerhalb."],
                 ["Volumengesetz", "Eine breite Fläche verläuft entlang des Horizonts, und ihr Inhalt wächst mit der Breite: Der durch die Temperatur "
                  "hinzukommende Teil von <i>S</i><sub><i>A</i></sub> nähert sich der thermischen Entropie <i>s</i>&#8201;Vol(<i>A</i>)."]],
             "tag": ["Ryu–Takayanagi", F['c6'], "Exakte Minimalfläche In Der Schwarzen AdS<sub>5</sub>-Brane"], "nums": NUMS[5]}],
        "TIP": [[['<i>ℓ</i><sub>s</sub> / <i>R</i>'], ['<i>R</i> / <i>ℓ</i><sub>s</sub>']],
                [['<i>μ</i> / <i>μ</i><sub>0</sub>'], ['Bild / <i>z</i><sub>0</sub>']],
                [['<i>m</i>²<i>R</i>²'], ['<i>ν</i>']],
                [['Exakt'], ['Schwach · <i>λ</i>/8'], ['Stark']],
                [['Horizont'], ['Freies Gas'], ['Verhältnis']],
                [['Δ<i>S</i> / <i>s</i>&#8201;Vol'], ['<i>z</i><sub>*</sub> / <i>z</i><sub>h</sub>']]],
        "STEPF": "Schritt {i} Von {n}",
        "TXT": {"playing": "Läuft", "paused": "Pausiert", "pause": "Explorer anhalten", "play": "Explorer abspielen"},
        "DEC": ",",
        "SVG": {"BOUNDARY ·": "RAND ·", "BULK · STRINGS AND GRAVITY": "BULK · STRINGS UND GRAVITATION", "HORIZON ·": "HORIZONT ·",
                ") SYM · 3+1D": ") SYM · 3+1D", "AdS": "AdS",
                "No Closed Form": "Keine Geschlossene Form", "Weak Coupling": "Schwache Kopplung", "Strong Coupling": "Starke Kopplung"},
    },
}
