Tekstiline Tetris (2x2 ruuduga)

See on lihtne tekstipõhine (konsoolirakendus) Tetrise-laadne mäng, mis on kirjutatud Pythonis.

Projekti kirjeldus:

Mänguväli on 10x15 ruutu (laius x kõrgus).
Langev kuju on alati 2x2 ruut, mis koosneb täidetud ruutudest ("@").
Kui kuju ei saa enam alla minna, lukustatakse see väljale.
Pärast lukustamist kontrollitakse, kas mõni rida on täielikult täidetud kui jah, kustutatakse need read ja lisatakse tühjad read ülevalt.

Eesmärk:
Täita vähemalt üks terve rida (10 järjestikust "@"), mille peale mäng võidab ja lõpeb.
Mäng lõpeb ka kaotusega, kui uus kuju ei mahu enam väljale (väli on "täis").

See on minimalistlik versioon.

Kuidas mängida:
1. Käivita skript: "python tetris.py"
2. Konsoolis näed mänguvälja, kus langev kuju on märgitud "@" ja lukustatud ruudud "#".
3. Sisesta käsud:
     'a' - liiguta vasakule
     'd' - liiguta paremale
     's' - kiirenda alla
     'q' - lõpeta mäng
4. Proovi paigutada 2x2 ruudud nii, et moodustuks vähemalt üks täielik horisontaalne rida; siis võidad!

Failide struktuur:
Peamine kood on jagatud moodulitesse (kuju.py, vali.py ,mang.py)
