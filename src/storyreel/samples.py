"""Original sample stories for ``storyreel demo`` (written for this project, free to use)."""

from .story import Story

SAMPLES = {
    "de": Story(
        title="Der Karton im Treppenhaus",
        hook="Im Treppenhaus stand ein Karton, auf dem jemand meine Hausnummer durchgestrichen hatte.",
        body=(
            "Darunter stand in Bleistift: eines nehmen, eines zurücklassen. Im Karton lagen eine Murmel, ein Stoffvogel "
            "und ein Kochbuch mit einem Zettel auf Seite zwölf. Auf dem Zettel hatte jemand das Rezept für Pfannkuchen "
            "halbiert und dazugeschrieben: Reicht für zwei, wenn einer schon gegessen hat. Ich nahm das Buch mit und "
            "legte am nächsten Morgen meinen alten Würfel in den Karton. Auf dem Heimweg hörte ich aus dem Erdgeschoss "
            "Gelächter. Zwei Nachbarn saßen auf der untersten Stufe und würfelten darum, wer den letzten Pfannkuchen bekommt. "
            "Sie rückten ein Stück zur Seite. Seitdem nehme ich freitags die Treppe."
        ),
        hashtags=["geschichte", "nachbarschaft", "pfannkuchen"],
        lang="de",
    ),
    "es": Story(
        title="La caja de la escalera",
        hook="Al salir de casa encontré una caja con un cartel que decía: llévate algo y deja otra cosa.",
        body=(
            "Dentro había una canica, un pájaro de tela y un libro de cocina. En la página doce alguien había escrito "
            "junto a la receta de las tortitas: para dos, si uno ya ha desayunado. Me llevé el libro y, a la mañana "
            "siguiente, dejé en la caja un dado que llevaba años en mi cajón. Al volver del trabajo oí risas en el "
            "portal. Dos vecinos estaban sentados en el último escalón, tirando el dado para ver quién se comía "
            "la última tortita. Cuando me vieron, se apartaron para hacerme sitio. Desde entonces, los viernes subo por la escalera."
        ),
        hashtags=["historias", "vecinos", "tortitas"],
        lang="es",
    ),
    "en": Story(
        title="My neighbor kept leaving notes on my door. Then I read the last one.",
        hook="For three weeks, someone left a yellow sticky note on my door every single morning.",
        body=(
            "The first one just said: your plant needs water. I laughed. I didn't even have a plant. "
            "The next day, there was a small cactus on my doormat, with a second note: now you do. "
            "Every morning after that, a new note. Close your window, it will rain. Rain came at noon. "
            "Your left tire is low. It was. I started to feel watched, so I put a tiny camera above the door. "
            "That night I checked the video. At five in the morning, the door across the hall opened, "
            "and an old man in slippers walked over, smiled at my door, and stuck a note on it. "
            "I knocked on his door that evening, ready to be angry. He opened it, and behind him, "
            "every wall was covered in sticky notes. Hundreds of them. He looked embarrassed and said: "
            "my wife used to do this for me for forty years. She passed in spring. I just didn't know who else to take care of. "
            "Now we have coffee every Sunday. And yes, the cactus is still alive."
        ),
        hashtags=["storytime", "wholesome", "neighbors"],
        lang="en",
    ),
    "tr": Story(
        title="Komşum her sabah kapıma not bırakıyordu. Sonra sonuncusunu okudum.",
        hook="Üç hafta boyunca biri her sabah kapıma sarı bir not yapıştırdı.",
        body=(
            "İlki sadece şunu diyordu: bitkinin suya ihtiyacı var. Güldüm. Benim bitkim bile yoktu. "
            "Ertesi gün paspasımın üstünde küçük bir kaktüs vardı, yanında da ikinci not: artık var. "
            "Ondan sonra her sabah yeni bir not. Pencereni kapat, yağmur yağacak. Öğlen yağmur yağdı. "
            "Sol arka lastiğin inik. İnikti. İzlendiğimi hissetmeye başladım ve kapının üstüne küçük bir kamera taktım. "
            "O gece kaydı açtım. Sabah beşte karşı dairenin kapısı açıldı, terlikli yaşlı bir adam çıktı, "
            "kapıma bakıp gülümsedi ve bir not yapıştırdı. "
            "O akşam kızgın bir şekilde kapısını çaldım. Kapıyı açtığında arkasındaki bütün duvarlar notlarla kaplıydı. "
            "Yüzlercesi. Mahcup bir şekilde dedi ki: eşim kırk yıl boyunca bunu benim için yaptı. Baharda kaybettim onu. "
            "Başka kime iyi bakacağımı bilemedim. "
            "Artık her pazar birlikte kahve içiyoruz. Ve evet, kaktüs hâlâ yaşıyor."
        ),
        hashtags=["hikaye", "komşu", "duygusal"],
        lang="tr",
    ),
}
