/**
 * StillWave Zen: вставка переводов названия и описания.
 * Добавляет только те языки, которых у видео ещё нет.
 * Английское название, описание и теги остаются прежними.
 */
var CHANNEL = 'UC188FjOT6tivjPOPfZ69s7Q';
var SAME = { pt: ['pt', 'pt-BR'], he: ['he', 'iw'], id: ['id', 'in'] };
var NAMES = { ja: 'японский', es: 'испанский', pt: 'португальский', ko: 'корейский', de: 'немецкий',
  fr: 'французский', ru: 'русский', id: 'индонезийский', pl: 'польский', he: 'иврит', uk: 'украинский' };

// 1. Только смотрит, ничего не меняет
function step1_check() {
  checkChannel_();
  for (var key in VIDEOS) {
    var v = getVideo_(VIDEOS[key].id), miss = missing_(v, VIDEOS[key].texts);
    Logger.log('🎬 ' + v.snippet.title);
    Logger.log('   Уже стоят (коды): ' + (Object.keys(v.localizations || {}).join(', ') || 'ничего'));
    Logger.log(miss.length ? '   Не хватает: ' + miss.map(name_).join(', ') : '   Все 11 языков уже стоят');
  }
  Logger.log('✅ Проверка закончена, ничего не менял.');
}

// 2. Вставляет переводы
function step2_musashi() { addTranslations_('MUSASHI'); }
function step3_potter() { addTranslations_('POTTER'); }

function addTranslations_(key) {
  checkChannel_();
  var texts = VIDEOS[key].texts, v = getVideo_(VIDEOS[key].id), miss = missing_(v, texts);
  Logger.log('🎬 ' + v.snippet.title);
  if (!miss.length) { Logger.log('✅ Все 11 языков уже стоят, менять нечего.'); return; }

  // YouTube принимает переводы, только если у видео указан язык названия.
  var body = { id: v.id, localizations: {} }, parts = 'localizations', s = v.snippet;
  if (!s.defaultLanguage) {
    parts = 'snippet,localizations';
    body.snippet = { title: s.title, description: s.description, categoryId: s.categoryId, defaultLanguage: 'en' };
    if (s.tags) body.snippet.tags = s.tags;
    if (s.defaultAudioLanguage) body.snippet.defaultAudioLanguage = s.defaultAudioLanguage;
  }
  var old = v.localizations || {};
  for (var c in old) body.localizations[c] = old[c];
  miss.forEach(function (c) {
    body.localizations[c === 'pt' ? 'pt-BR' : c] = { title: texts[c][0], description: texts[c][1] };
  });
  var answer = YouTube.Videos.update(body, parts);
  Logger.log('Ответ YouTube, языки: ' + (Object.keys((answer && answer.localizations) || {}).join(', ') || 'не указаны'));

  // Перечитываем видео с YouTube и сверяем
  var now = getVideo_(v.id), left = missing_(now, texts);
  for (var i = 0; i < 8 && left.length; i++) { // YouTube обновляет данные не сразу
    Utilities.sleep(5000);
    now = getVideo_(v.id); left = missing_(now, texts);
  }
  var same = now.snippet.title === s.title && now.snippet.description === s.description &&
    (now.snippet.tags || []).slice().sort().join('|') === (s.tags || []).slice().sort().join('|');
  var done = miss.filter(function (c) { return left.indexOf(c) < 0; });
  Logger.log('Добавлено: ' + (done.map(name_).join(', ') || 'ничего'));
  if (left.length) Logger.log('⚠️ YouTube пока не показывает: ' + left.map(name_).join(', '));
  Logger.log(same ? 'Английские тексты и теги прежние.' : '⚠️ Английские тексты или теги отличаются, проверьте в Studio.');
  Logger.log(left.length || !same ? '⚠️ Пришлите снимок этого окна Claude.' : '✅ Готово.');
}

function checkChannel_() {
  var r = YouTube.Channels.list('snippet', { mine: true }), list = (r && r.items) || [];
  if (!list.some(function (c) { return c.id === CHANNEL; }))
    throw new Error('Это не канал StillWave Zen. Открыт: ' +
      (list.map(function (c) { return c.snippet.title; }).join(', ') || 'аккаунт без канала') + '. Ничего не менял.');
}
function getVideo_(id) {
  var r = YouTube.Videos.list('snippet,localizations', { id: id });
  if (!r.items || !r.items.length) throw new Error('Не нашёл видео ' + id + '. Ничего не менял.');
  return r.items[0];
}
function missing_(v, texts) {
  var have = Object.keys(v.localizations || {});
  return Object.keys(texts).filter(function (c) {
    return !(SAME[c] || [c]).some(function (x) { return have.indexOf(x) >= 0; });
  });
}
function name_(c) { return NAMES[c] || c; }

// Тексты переводов

var VIDEOS = {
 "MUSASHI": {
  "id": "s3Lx5k_mCGs",
  "texts": {
   "ja": [
    "集中できる音楽｜宮本武蔵の瞑想BGM（3時間）尺八・琴・滝の音｜作業用・勉強用・睡眠用",
    "宮本武蔵は晩年、熊本の霊巌洞にこもり「五輪書」を書きました。その水の巻にあるのが「心を水になす」という言葉です。\n\n尺八と琴のゆっくりした音楽に、遠くの滝の音を重ねた3時間。作業、勉強、瞑想、眠る前に。ボーカルはありません。\n\n毎週、新しい和の禅音楽を公開しています。よろしければチャンネル登録をお願いします。\n\n#作業用BGM #宮本武蔵 #zenmusic #samuraimusic"
   ],
   "es": [
    "Música para concentrarse — Miyamoto Musashi tras la cascada | 3H para estudiar, meditar y dormir",
    "Al final de su vida, Miyamoto Musashi se fue a vivir a una cueva y allí escribió El libro de los cinco anillos. Pedía una mente como el agua.\n\nTres horas de flauta shakuhachi y koto, muy lentas, con una cascada a lo lejos. Para trabajar, estudiar, meditar o dormir. Sin voces.\n\nCada semana hay música zen japonesa nueva. Suscríbete si quieres escuchar la próxima.\n\n#musicaparaestudiar #musicazen #samuraimusic #zenmusic"
   ],
   "pt": [
    "Música para concentração — Miyamoto Musashi atrás da cachoeira | 3H para estudar, meditar e dormir",
    "No fim da vida, Miyamoto Musashi foi morar numa caverna e escreveu ali O Livro dos Cinco Anéis. Ele queria uma mente como a água.\n\nTrês horas de flauta shakuhachi e koto, bem lentas, com uma cachoeira ao longe. Para trabalhar, estudar, meditar ou dormir. Sem vocais.\n\nToda semana tem música zen japonesa nova. Inscreva-se se quiser ouvir a próxima.\n\n#musicaparaestudar #musicazen #samuraimusic #zenmusic"
   ],
   "ko": [
    "집중 음악 — 폭포 뒤의 미야모토 무사시 | 3시간 공부, 명상, 수면",
    "미야모토 무사시는 말년에 동굴에 들어가 오륜서를 썼습니다. 그는 마음을 물처럼 만들라고 했습니다.\n\n느린 샤쿠하치와 고토 소리에 멀리서 들리는 폭포 소리를 더한 3시간입니다. 일할 때, 공부할 때, 명상할 때, 잠들기 전에 틀어 두세요. 보컬은 없습니다.\n\n매주 새로운 일본 선 음악이 올라옵니다. 다음 음악도 듣고 싶다면 구독해 주세요.\n\n#집중음악 #명상음악 #samuraimusic #zenmusic"
   ],
   "de": [
    "Konzentrationsmusik — Miyamoto Musashi hinter dem Wasserfall | 3 Std. zum Lernen & Einschlafen",
    "Am Ende seines Lebens zog Miyamoto Musashi in eine Höhle und schrieb dort Das Buch der fünf Ringe. Der Geist, meinte er, soll wie Wasser sein.\n\nDrei Stunden langsame Shakuhachi-Flöte und Koto, weit hinten ein Wasserfall. Zum Arbeiten, Lernen, Meditieren oder Einschlafen. Ohne Gesang.\n\nJede Woche gibt es hier neue japanische Zen-Musik. Abonniere den Kanal, wenn du die nächste hören möchtest.\n\n#Konzentrationsmusik #Meditationsmusik #samuraimusic #zenmusic"
   ],
   "fr": [
    "Musique de concentration — Miyamoto Musashi derrière la cascade | 3H pour étudier et dormir",
    "À la fin de sa vie, Miyamoto Musashi s'est installé dans une grotte et y a écrit Le Livre des cinq anneaux. Il voulait un esprit pareil à l'eau.\n\nTrois heures de flûte shakuhachi et de koto, très lentes, avec une cascade au loin. Pour travailler, étudier, méditer ou s'endormir. Sans voix.\n\nIl y a de la nouvelle musique zen japonaise chaque semaine. Abonnez-vous si vous voulez entendre la prochaine.\n\n#musiquedeconcentration #musiquezen #samuraimusic #zenmusic"
   ],
   "ru": [
    "Музыка для концентрации — Миямото Мусаси за водопадом | 3 часа для работы, медитации и сна",
    "В конце жизни Миямото Мусаси поселился в пещере и написал там «Книгу пяти колец». Ум, считал он, должен быть как вода.\n\nТри часа медленной флейты сякухати и кото, а где-то вдалеке шумит водопад. Для работы, учёбы, медитации или сна. Без вокала.\n\nКаждую неделю здесь выходит новая японская дзен-музыка. Подпишитесь, если хотите услышать следующую.\n\n#музыкадляконцентрации #медитация #samuraimusic #zenmusic"
   ],
   "id": [
    "Musik fokus — Miyamoto Musashi di balik air terjun | 3 Jam untuk belajar, meditasi & tidur",
    "Di akhir hidupnya, Miyamoto Musashi tinggal di sebuah gua dan menulis Kitab Lima Cincin di sana. Menurutnya, pikiran harus seperti air.\n\nTiga jam seruling shakuhachi dan koto yang pelan, dengan suara air terjun di kejauhan. Untuk bekerja, belajar, meditasi, atau tidur. Tanpa vokal.\n\nSetiap minggu ada musik zen Jepang baru di sini. Subscribe kalau ingin mendengar yang berikutnya.\n\n#musikfokus #musikmeditasi #samuraimusic #zenmusic"
   ],
   "pl": [
    "Muzyka do koncentracji — Miyamoto Musashi za wodospadem | 3 godz. do nauki, medytacji i snu",
    "Pod koniec życia Miyamoto Musashi zamieszkał w jaskini i napisał tam Księgę pięciu kręgów. Umysł, uważał, powinien być jak woda.\n\nTrzy godziny powolnego fletu shakuhachi i koto, a gdzieś daleko szumi wodospad. Do pracy, nauki, medytacji albo snu. Bez wokalu.\n\nCo tydzień pojawia się tu nowa japońska muzyka zen. Zasubskrybuj, jeśli chcesz usłyszeć następną.\n\n#muzykadonauki #muzykarelaksacyjna #samuraimusic #zenmusic"
   ],
   "he": [
    "מוזיקה לריכוז — מיאמוטו מוסאשי מאחורי המפל | 3 שעות ללימודים, מדיטציה ושינה",
    "בסוף חייו עבר מיאמוטו מוסאשי לגור במערה, ושם כתב את ספר חמש הטבעות. המחשבה, כך האמין, צריכה להיות כמו מים.\n\nשלוש שעות של חליל שאקוהאצ'י וקוטו בקצב איטי, ומרחוק נשמע מפל. לעבודה, ללימודים, למדיטציה או לשינה. בלי שירה.\n\nבכל שבוע עולה כאן מוזיקת זן יפנית חדשה. הירשמו לערוץ אם תרצו לשמוע את הבאה.\n\n#מוזיקהלריכוז #מדיטציה #samuraimusic #zenmusic"
   ],
   "uk": [
    "Музика для концентрації — Міямото Мусасі за водоспадом | 3 години для роботи, медитації та сну",
    "Наприкінці життя Міямото Мусасі оселився в печері й написав там «Книгу п'яти кілець». Розум, вважав він, має бути як вода.\n\nТри години повільної флейти сякухаті й кото, а десь удалині шумить водоспад. Для роботи, навчання, медитації чи сну. Без вокалу.\n\nЩотижня тут виходить нова японська дзен-музика. Підпишіться, якщо хочете почути наступну.\n\n#музикадляконцентрації #медитація #samuraimusic #zenmusic"
   ]
  }
 },
 "POTTER": {
  "id": "0eoeOxXeTkQ",
  "texts": {
   "ja": [
    "眠れる禅の物語 金継ぎ職人と八つ目のかけら|大人のための睡眠朗読(英語)1時間",
    "冬の信楽。年老いた陶工のもとに、七つに割れた茶色の鉢が届きます。かけらは八つあるはずでした。最後のひとつは、どこへ行ったのでしょう。\n\n静かな声だけで語る、約1時間の大人のための眠りの物語です。音楽はありません。3分ほどで画面はほとんど暗くなるので、枕元に置いたままでも大丈夫です。朗読は英語、英語字幕付きです。\n\n毎週新しい物語を公開しています。チャンネル登録をお願いします。\n\n#睡眠用 #金継ぎ #sleepstory #zenstories"
   ],
   "es": [
    "Cuento Zen para Dormir | El Alfarero y el Kintsugi (1 Hora, en Inglés)",
    "Una noche de invierno, a un viejo alfarero japonés le traen un cuenco roto en siete pedazos. Deberían ser ocho. ¿Dónde está el que falta?\n\nEs un cuento para adultos de una hora, con una sola voz tranquila y sin música. A los tres minutos la pantalla se queda casi a oscuras, así que puedes dejarlo puesto junto a la cama. La narración está en inglés, con subtítulos en inglés.\n\nHay un cuento nuevo cada semana. Suscríbete si quieres escuchar el siguiente.\n\n#cuentosparadormir #kintsugi #sleepstory #zenstories"
   ],
   "pt": [
    "História Zen para Dormir | O Ceramista e o Kintsugi (1 Hora, em Inglês)",
    "Numa noite de inverno, um velho ceramista japonês recebe uma tigela quebrada em sete pedaços. Deveriam ser oito. Onde foi parar o último?\n\nÉ uma história para adultos, com uma hora de duração, uma única voz calma e nenhuma música. Depois de uns três minutos a tela fica quase escura, então dá para deixar ao lado da cama. A narração é em inglês, com legendas em inglês.\n\nTem história nova toda semana. Se inscreva para ouvir a próxima.\n\n#historiasparadormir #kintsugi #sleepstory #zenstories"
   ],
   "ko": [
    "잠들기 전 듣는 젠 이야기 | 킨츠기 도공과 여덟 번째 조각 (영어 낭독, 1시간)",
    "어느 겨울밤, 일본의 늙은 도공에게 일곱 조각으로 깨진 그릇이 찾아옵니다. 원래는 여덟 조각이어야 했습니다. 마지막 조각은 어디로 갔을까요?\n\n차분한 목소리 하나로 들려주는 한 시간짜리 어른들을 위한 수면 동화입니다. 음악은 없습니다. 3분쯤 지나면 화면이 거의 어두워지니 머리맡에 켜 두셔도 됩니다. 낭독은 영어이고 영어 자막이 있습니다.\n\n매주 새 이야기를 올립니다. 다음 이야기도 듣고 싶다면 구독해 주세요.\n\n#수면동화 #킨츠기 #sleepstory #zenstories"
   ],
   "de": [
    "Zen Geschichte zum Einschlafen | Der Töpfer und das Kintsugi (1 Std., Englisch)",
    "In einer Winternacht bekommt ein alter japanischer Töpfer eine Schale gebracht, die in sieben Stücke zerbrochen ist. Es müssten acht sein. Wo ist das letzte geblieben?\n\nEine Einschlafgeschichte für Erwachsene, eine Stunde lang, mit einer ruhigen Stimme und ohne Musik. Nach etwa drei Minuten wird das Bild fast dunkel, du kannst sie also neben dem Bett laufen lassen. Erzählt wird auf Englisch, mit englischen Untertiteln.\n\nJede Woche kommt eine neue Geschichte. Abonniere den Kanal, wenn du die nächste hören möchtest.\n\n#einschlafgeschichten #kintsugi #sleepstory #zenstories"
   ],
   "fr": [
    "Histoire Zen pour Dormir | Le Potier et le Kintsugi (1 Heure, en Anglais)",
    "Un soir d'hiver, on apporte à un vieux potier japonais un bol cassé en sept morceaux. Il devrait y en avoir huit. Où est passé le dernier ?\n\nC'est une histoire pour adultes d'une heure, avec une seule voix calme et sans musique. Au bout de trois minutes environ, l'écran devient presque noir : vous pouvez la laisser tourner près du lit. La narration est en anglais, avec des sous-titres anglais.\n\nIl y a une nouvelle histoire chaque semaine. Abonnez-vous pour écouter la prochaine.\n\n#histoirepourdormir #kintsugi #sleepstory #zenstories"
   ],
   "ru": [
    "Дзен-история для сна | Гончар, который чинил разбитое (1 час, на английском)",
    "Зимним вечером старому японскому гончару приносят чашу, разбитую на семь кусков. Должно быть восемь. Куда делся последний?\n\nЭто история на ночь для взрослых, она идёт час. Один спокойный голос, без музыки. Минуты через три экран почти гаснет, так что видео можно оставить включённым у кровати. Рассказ на английском, есть английские субтитры.\n\nНовая история выходит каждую неделю. Подпишитесь, если хотите услышать следующую.\n\n#историидлясна #кинцуги #sleepstory #zenstories"
   ],
   "id": [
    "Cerita Zen Pengantar Tidur | Pembuat Tembikar dan Kintsugi (1 Jam, Bahasa Inggris)",
    "Pada suatu malam musim dingin, seorang pembuat tembikar tua di Jepang menerima mangkuk yang pecah menjadi tujuh keping. Seharusnya ada delapan. Ke mana keping yang terakhir?\n\nIni cerita pengantar tidur untuk orang dewasa, satu jam, dengan satu suara yang tenang dan tanpa musik. Setelah sekitar tiga menit layar menjadi hampir gelap, jadi bisa dibiarkan menyala di samping tempat tidur. Narasinya berbahasa Inggris, dengan subtitle bahasa Inggris.\n\nAda cerita baru setiap minggu. Subscribe kalau ingin mendengar yang berikutnya.\n\n#ceritapengantartidur #kintsugi #sleepstory #zenstories"
   ],
   "he": [
    "סיפור זן לשינה | הקדר שתיקן את השבור (שעה, באנגלית)",
    "בערב חורף אחד מביאים לקדר יפני זקן קערה שנשברה לשבעה חלקים. היו צריכים להיות שמונה. לאן נעלם החלק האחרון?\n\nזה סיפור לפני השינה למבוגרים, באורך שעה, עם קול אחד רגוע ובלי מוזיקה. אחרי בערך שלוש דקות המסך כמעט נחשך, אז אפשר להשאיר אותו דולק ליד המיטה. הקריינות באנגלית, עם כתוביות באנגלית.\n\nסיפור חדש עולה בכל שבוע. הירשמו לערוץ אם תרצו לשמוע את הבא.\n\n#סיפוריםלשינה #קינצוגי #sleepstory #zenstories"
   ],
   "pl": [
    "Opowieść Zen na Dobranoc | Garncarz i Kintsugi (1 Godzina, po Angielsku)",
    "Pewnego zimowego wieczoru stary japoński garncarz dostaje miskę rozbitą na siedem kawałków. Powinno ich być osiem. Gdzie się podział ostatni?\n\nTo opowieść na dobranoc dla dorosłych. Trwa godzinę, jest w niej jeden spokojny głos i nie ma muzyki. Po około trzech minutach ekran robi się prawie ciemny, więc możesz zostawić ją włączoną przy łóżku. Narracja jest po angielsku, z angielskimi napisami.\n\nNowa opowieść pojawia się co tydzień. Zasubskrybuj, jeśli chcesz usłyszeć następną.\n\n#bajkinadobranoc #kintsugi #sleepstory #zenstories"
   ],
   "uk": [
    "Дзен-історія для сну | Гончар, який лагодив розбите (1 година, англійською)",
    "Зимового вечора старому японському гончареві приносять чашу, розбиту на сім шматків. Має бути вісім. Куди подівся останній?\n\nЦе історія на ніч для дорослих, вона триває годину. Один спокійний голос, без музики. Хвилини за три екран майже гасне, тож відео можна залишити ввімкненим біля ліжка. Розповідь англійською, є англійські субтитри.\n\nНова історія виходить щотижня. Підпишіться, якщо хочете почути наступну.\n\n#історіїдлясну #кінцугі #sleepstory #zenstories"
   ]
  }
 }
};
