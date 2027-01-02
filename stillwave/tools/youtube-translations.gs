/**
 * StillWave Zen: вставка переводов названия и описания.
 * Ставит наши тексты на 11 языков. Машинные переводы на этих языках заменяет нашими.
 * Остальные языки, английское название, описание и теги остаются прежними.
 */
var CHANNEL = 'UC188FjOT6tivjPOPfZ69s7Q';
var SAME = { he: ['he', 'iw'], id: ['id', 'in'] };
var PUT = { pt: 'pt-BR' };
var NAMES = { ja: 'японский', es: 'испанский', pt: 'португальский', ko: 'корейский', de: 'немецкий',
  fr: 'французский', ru: 'русский', id: 'индонезийский', pl: 'польский', he: 'иврит', uk: 'украинский' };

// 1. Только смотрит, ничего не меняет
function step1_check() {
  checkChannel_();
  for (var key in VIDEOS) {
    var v = getVideo_(VIDEOS[key].id), p = plan_(v, VIDEOS[key].texts);
    Logger.log('🎬 ' + v.snippet.title);
    Logger.log('   Наши тексты стоят: ' + (11 - p.add.length - p.swap.length) + ' из 11');
    if (p.add.length) Logger.log('   Нужно добавить: ' + p.add.map(name_).join(', '));
    if (p.swap.length) Logger.log('   Стоит другой текст, заменю: ' + p.swap.map(name_).join(', '));
  }
  Logger.log('✅ Проверка закончена, ничего не менял.');
}

// Обходит все длинные видео канала и показывает, где нет переводов. Ничего не меняет
function step0_all_videos() {
  checkChannel_();
  var list = 'UU' + CHANNEL.slice(2), token, ids = [], seen = {}, all = [], langs = Object.keys(NAMES);
  do {
    var r = YouTube.PlaylistItems.list('contentDetails', { playlistId: list, maxResults: 50, pageToken: token });
    (r.items || []).forEach(function (x) {
      var id = x.contentDetails.videoId;
      if (!seen[id]) { seen[id] = 1; ids.push(id); }
    });
    token = r.nextPageToken;
  } while (token);
  for (var i = 0; i < ids.length; i += 50) {
    var q = YouTube.Videos.list('snippet,localizations,contentDetails,statistics', { id: ids.slice(i, i + 50).join(','), maxResults: 50 });
    (q.items || []).forEach(function (v) {
      if (seconds_(v.contentDetails.duration) <= 240) return; // короткие пропускаем
      var miss = langs.filter(function (l) { return !codes_(v.localizations || {}, l).length; });
      all.push({ id: v.id, title: v.snippet.title, views: Number((v.statistics || {}).viewCount || 0), miss: miss });
    });
  }
  all.sort(function (x, y) { return y.views - x.views; });
  var bad = all.filter(function (x) { return x.miss.length; });
  Logger.log('Длинных видео: ' + all.length + '. Все 11 языков есть у ' + (all.length - bad.length) + ', не хватает у ' + bad.length + '.');
  bad.forEach(function (x) {
    Logger.log(x.id + ' | ' + x.views + ' | нет: ' + (x.miss.length === 11 ? 'все' : x.miss.join(' ')) + ' | ' + x.title.slice(0, 60));
  });
  Logger.log('✅ Список закончен, ничего не менял.');
}
function seconds_(d) {
  var m = /^P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?$/.exec(d || '') || [];
  return (+m[1] || 0) * 86400 + (+m[2] || 0) * 3600 + (+m[3] || 0) * 60 + (+m[4] || 0);
}

// 2. Вставляют переводы
function step2_tea_house() { putTranslations_('TEA_HOUSE'); }
function step3_monk() { putTranslations_('MONK'); }
function step4_potter() { putTranslations_('POTTER'); }
function step5_musashi() { putTranslations_('MUSASHI'); }
function step6_shika() { putTranslations_('SHIKA'); }

function putTranslations_(key) {
  checkChannel_();
  var texts = VIDEOS[key].texts, v = getVideo_(VIDEOS[key].id), p = plan_(v, texts), todo = p.add.concat(p.swap);
  Logger.log('🎬 ' + v.snippet.title);
  if (!todo.length) { Logger.log('✅ Наши тексты уже стоят на всех 11 языках, менять нечего.'); return; }

  // YouTube принимает переводы, только если у видео указан язык названия.
  var body = { id: v.id, localizations: {} }, parts = 'localizations', s = v.snippet;
  if (!s.defaultLanguage) {
    parts = 'snippet,localizations';
    body.snippet = { title: s.title, description: s.description, categoryId: s.categoryId, defaultLanguage: 'en' };
    if (s.tags) body.snippet.tags = s.tags;
    if (s.defaultAudioLanguage) body.snippet.defaultAudioLanguage = s.defaultAudioLanguage;
  }
  var old = v.localizations || {}, c;
  for (c in old) body.localizations[c] = old[c];
  todo.forEach(function (l) {
    var text = { title: texts[l][0], description: texts[l][1] }, codes = codes_(old, l);
    codes.forEach(function (x) {
      if (!ours_(old[x], texts[l])) Logger.log('   Было (' + x + '): ' + old[x].title);
      body.localizations[x] = text;
    });
    if (!hasMain_(codes, l)) body.localizations[PUT[l] || l] = text;
  });
  YouTube.Videos.update(body, parts);

  // Перечитываем видео с YouTube и сверяем. YouTube обновляет данные не сразу.
  var now, q, left, i = 0;
  do {
    if (i) Utilities.sleep(5000);
    now = getVideo_(v.id); q = plan_(now, texts); left = q.add.concat(q.swap);
  } while (left.length && ++i < 9);
  var tags = function (x) { return (x.tags || []).slice().sort().join('|'); };
  var same = now.snippet.title === s.title && now.snippet.description === s.description && tags(now.snippet) === tags(s);
  var done = todo.filter(function (l) { return left.indexOf(l) < 0; });
  Logger.log('Поставлены наши тексты: ' + (done.map(name_).join(', ') || 'пока ничего'));
  if (left.length) Logger.log('⚠️ YouTube пока не показывает: ' + left.map(name_).join(', '));
  Logger.log(same ? 'Английские тексты и теги прежние.' : '⚠️ Английские тексты или теги отличаются, проверьте в Studio.');
  Logger.log(left.length || !same ? '⚠️ Пришлите снимок этого окна Claude.' : '✅ Готово.');
}

// Что добавить и что заменить
function plan_(v, texts) {
  var old = v.localizations || {}, r = { add: [], swap: [] };
  Object.keys(texts).forEach(function (l) {
    var codes = codes_(old, l);
    if (codes.some(function (x) { return !ours_(old[x], texts[l]); })) r.swap.push(l);
    else if (!hasMain_(codes, l)) r.add.push(l);
  });
  return r;
}
// Все варианты языка у видео: es, es-US, es-ES и так далее
function codes_(old, l) {
  var base = SAME[l] || [l];
  return Object.keys(old).filter(function (x) { return base.indexOf(x.split('-')[0]) >= 0; });
}
function hasMain_(codes, l) {
  var main = (SAME[l] || [l]).concat(PUT[l] || []);
  return codes.some(function (x) { return main.indexOf(x) >= 0; });
}
function ours_(have, text) {
  var f = function (x) { return String(x || '').replace(/\s+/g, ''); };
  return f(have.title) === f(text[0]) && f(have.description) === f(text[1]);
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
function name_(c) { return NAMES[c] || c; }

// Тексты переводов

var VIDEOS = {
 "TEA_HOUSE": {
  "id": "p7bLRxMcOW4",
  "texts": {
   "ja": [
    "眠れる仏教の物語 雨の夜、京都の茶屋で|大人のための睡眠朗読 1時間",
    "1760年代の京都。茶屋のおキクは、最後の客が帰ったあと、毎晩お茶をもう一杯いれて窓辺に置きます。三十年続けているのに、誰のための一杯なのか思い出せません。ある晩、新しく入った娘がそれを尋ねました。\n\n静かな声とやさしい雨音でお届けする、約1時間の大人のための眠りの物語です。音楽はありません。3分ほどで画面はほとんど暗くなるので、枕元に置いたままでも大丈夫です。元の朗読は英語で、日本語の自動吹き替えもあります。音声はプレーヤーの設定で切り替えられます。\n\n毎週新しい物語を公開しています。チャンネル登録をお願いします。\n\n#睡眠用 #雨音 #sleepstory #zenstories"
   ],
   "es": [
    "Cuento Budista para Dormir con Lluvia | La Taza que Nadie Vino a Buscar (1 Hora)",
    "Kioto, hacia 1760. Cada noche, cuando se va el último cliente, Okiku sirve una taza de té de más y la deja junto a la ventana. Lleva treinta años haciéndolo y ya no recuerda para quién es. Hasta que la chica nueva se lo pregunta.\n\nEs un cuento para adultos de una hora, con una sola voz tranquila y lluvia suave de fondo. No hay música. A los tres minutos la pantalla se queda casi a oscuras, así que puedes dejarlo puesto junto a la cama. La voz original es en inglés y también hay doblaje automático en español. Puedes cambiar el audio en los ajustes del reproductor.\n\nHay un cuento nuevo cada semana. Suscríbete si quieres escuchar el siguiente.\n\n#cuentosparadormir #lluviaparadormir #sleepstory #zenstories"
   ],
   "pt": [
    "História Budista para Dormir com Chuva | A Xícara que Ninguém Veio Buscar (1 Hora)",
    "Quioto, por volta de 1760. Toda noite, depois que o último cliente vai embora, Okiku serve uma xícara de chá a mais e a deixa perto da janela. Faz isso há trinta anos e já não lembra para quem é. Até que a moça nova pergunta.\n\nÉ uma história para adultos, com uma hora de duração, uma única voz calma e chuva leve ao fundo. Não tem música. Depois de uns três minutos a tela fica quase escura, então dá para deixar ao lado da cama. A voz original é em inglês e também tem dublagem automática em português. Dá para trocar o áudio nas configurações do player.\n\nTem história nova toda semana. Se inscreva para ouvir a próxima.\n\n#historiasparadormir #chuvaparadormir #sleepstory #zenstories"
   ],
   "ko": [
    "비 오는 밤 듣는 불교 수면 동화 | 아무도 찾지 않은 찻잔 (1시간)",
    "1760년대 교토의 작은 찻집. 오키쿠는 매일 밤 마지막 손님이 떠나면 차를 한 잔 더 따라 창가에 놓아둡니다. 삼십 년째 하는 일인데 누구를 위한 잔인지 기억나지 않습니다. 어느 날 새로 온 아이가 그걸 물어봅니다.\n\n차분한 목소리와 잔잔한 빗소리로 들려주는 한 시간짜리 어른들을 위한 수면 동화입니다. 음악은 없습니다. 3분쯤 지나면 화면이 거의 어두워지니 머리맡에 켜 두셔도 됩니다. 원래 목소리는 영어이고 한국어 자동 더빙도 있습니다. 플레이어 설정에서 오디오를 바꿀 수 있습니다.\n\n매주 새 이야기를 올립니다. 다음 이야기도 듣고 싶다면 구독해 주세요.\n\n#수면동화 #빗소리 #sleepstory #zenstories"
   ],
   "de": [
    "Buddhistische Einschlafgeschichte mit Regen | Die Tasse, die niemand abholte (1 Std.)",
    "Kyoto, um 1760. Jeden Abend, wenn der letzte Gast gegangen ist, schenkt Okiku eine Tasse Tee zu viel ein und stellt sie ans Fenster. Das macht sie seit dreißig Jahren und weiß nicht mehr, für wen. Dann fragt das neue Mädchen danach.\n\nEine Einschlafgeschichte für Erwachsene, eine Stunde lang, mit einer ruhigen Stimme und leisem Regen. Musik gibt es keine. Nach etwa drei Minuten wird das Bild fast dunkel, du kannst sie also neben dem Bett laufen lassen. Das Original ist auf Englisch, dazu gibt es eine automatische deutsche Tonspur. Umschalten kannst du in den Einstellungen des Players.\n\nJede Woche kommt eine neue Geschichte. Abonniere den Kanal, wenn du die nächste hören möchtest.\n\n#einschlafgeschichten #regengeräusche #sleepstory #zenstories"
   ],
   "fr": [
    "Histoire Bouddhiste pour Dormir, Pluie | La Tasse que Personne n'est Venu Boire (1 H)",
    "Kyoto, vers 1760. Chaque soir, quand le dernier client est parti, Okiku sert une tasse de thé de trop et la pose près de la fenêtre. Elle fait ça depuis trente ans et ne sait plus pour qui. Un soir, la nouvelle employée lui pose la question.\n\nC'est une histoire pour adultes d'une heure, avec une seule voix calme et une pluie légère. Il n'y a pas de musique. Au bout de trois minutes environ, l'écran devient presque noir : vous pouvez la laisser tourner près du lit. La voix d'origine est en anglais et il y a aussi un doublage automatique en français. Vous pouvez changer l'audio dans les réglages du lecteur.\n\nIl y a une nouvelle histoire chaque semaine. Abonnez-vous pour écouter la prochaine.\n\n#histoirepourdormir #bruitdepluie #sleepstory #zenstories"
   ],
   "ru": [
    "Буддийская история для сна под дождь | Чашка, за которой никто не пришёл (1 час)",
    "Киото, 1760-е годы. Каждый вечер, проводив последнего гостя, Окику наливает лишнюю чашку чая и ставит её у окна. Она делает так тридцать лет и уже не помнит, для кого. А потом об этом спрашивает новая помощница.\n\nЭто история на ночь для взрослых, она идёт час. Один спокойный голос и тихий дождь, музыки нет. Минуты через три экран почти гаснет, так что видео можно оставить включённым у кровати. В оригинале рассказ на английском, есть и автоматическая озвучка на русском. Переключить голос можно в настройках плеера.\n\nНовая история выходит каждую неделю. Подпишитесь, если хотите услышать следующую.\n\n#историидлясна #шумдождя #sleepstory #zenstories"
   ],
   "id": [
    "Cerita Buddhis Pengantar Tidur dengan Hujan | Cangkir yang Tak Pernah Diambil (1 Jam)",
    "Kyoto, sekitar tahun 1760. Setiap malam, setelah tamu terakhir pulang, Okiku menuang satu cangkir teh lagi dan menaruhnya di dekat jendela. Sudah tiga puluh tahun dia melakukannya dan dia tidak ingat lagi untuk siapa. Lalu gadis yang baru bekerja di sana bertanya.\n\nIni cerita pengantar tidur untuk orang dewasa, satu jam, dengan satu suara yang tenang dan hujan pelan. Tidak ada musik. Setelah sekitar tiga menit layar menjadi hampir gelap, jadi bisa dibiarkan menyala di samping tempat tidur. Suara aslinya bahasa Inggris, dan ada juga sulih suara otomatis bahasa Indonesia. Audionya bisa diganti di pengaturan pemutar.\n\nAda cerita baru setiap minggu. Subscribe kalau ingin mendengar yang berikutnya.\n\n#ceritapengantartidur #suarahujan #sleepstory #zenstories"
   ],
   "pl": [
    "Buddyjska Opowieść na Dobranoc z Deszczem | Czarka, po którą nikt nie przyszedł (1 godz.)",
    "Kioto, około 1760 roku. Co wieczór, gdy wyjdzie ostatni gość, Okiku nalewa o jedną czarkę herbaty za dużo i stawia ją przy oknie. Robi tak od trzydziestu lat i nie pamięta już, dla kogo. Aż pyta ją o to nowa pomocnica.\n\nTo opowieść na dobranoc dla dorosłych. Trwa godzinę, jest w niej jeden spokojny głos i cichy deszcz, a muzyki nie ma. Po około trzech minutach ekran robi się prawie ciemny, więc możesz zostawić ją włączoną przy łóżku. Oryginalny głos jest po angielsku, jest też automatyczny polski dubbing. Ścieżkę dźwiękową zmienisz w ustawieniach odtwarzacza.\n\nNowa opowieść pojawia się co tydzień. Zasubskrybuj, jeśli chcesz usłyszeć następną.\n\n#bajkinadobranoc #deszczdosnu #sleepstory #zenstories"
   ],
   "he": [
    "סיפור בודהיסטי לשינה עם גשם | הכוס שאיש לא בא לקחת (שעה)",
    "קיוטו, בסביבות 1760. בכל ערב, אחרי שאחרון האורחים הולך, אוקיקו מוזגת עוד כוס תה אחת ושמה אותה ליד החלון. היא עושה את זה כבר שלושים שנה ולא זוכרת בשביל מי. ואז העובדת החדשה שואלת.\n\nזה סיפור לפני השינה למבוגרים, באורך שעה, עם קול אחד רגוע וגשם שקט ברקע. אין מוזיקה. אחרי בערך שלוש דקות המסך כמעט נחשך, אז אפשר להשאיר אותו דולק ליד המיטה. הקול המקורי באנגלית, ויש גם דיבוב אוטומטי לעברית. אפשר להחליף את השמע בהגדרות הנגן.\n\nסיפור חדש עולה בכל שבוע. תירשמו לערוץ אם בא לכם לשמוע את הבא.\n\n#סיפוריםלשינה #גשםלשינה #sleepstory #zenstories"
   ],
   "uk": [
    "Буддійська історія для сну під дощ | Чашка, по яку ніхто не прийшов (1 година)",
    "Кіото, 1760-ті роки. Щовечора, провівши останнього гостя, Окіку наливає зайву чашку чаю й ставить її біля вікна. Вона робить так тридцять років і вже не пам'ятає, для кого. Аж ось про це питає нова помічниця.\n\nЦе історія на ніч для дорослих, вона триває годину. Один спокійний голос і тихий дощ, музики немає. Хвилини за три екран майже гасне, тож відео можна залишити ввімкненим біля ліжка. В оригіналі розповідь англійською, є й автоматична озвучка українською. Перемкнути голос можна в налаштуваннях плеєра.\n\nНова історія виходить щотижня. Підпишіться, якщо хочете почути наступну.\n\n#історіїдлясну #шумдощу #sleepstory #zenstories"
   ]
  }
 },
 "MONK": {
  "id": "kWwNaeWtcyM",
  "texts": {
   "ja": [
    "眠れる仏教の物語 眠れない僧|大人のための睡眠朗読(英語)1時間",
    "若い禅僧レンは、もう十九晩も眠っていません。老師は提灯を渡し、朝までにやり残したことがないか、寺を見回ってくるように言います。外にはもうひとり夜番がいるから、会ったらよろしく伝えてくれ、とも。\n\n静かな声だけで語る、約1時間の大人のための眠りの物語です。音楽はありません。3分ほどで画面はほとんど暗くなるので、枕元に置いたままでも大丈夫です。朗読は英語です。最後まで聴かなくてもかまいません。\n\n毎週新しい物語を公開しています。チャンネル登録をお願いします。\n\n#睡眠用 #禅 #sleepstory #zenstories"
   ],
   "es": [
    "Cuento Budista para Dormir | El Monje que No Podía Dormir (1 Hora, en Inglés)",
    "Ren, un joven monje zen, lleva diecinueve noches sin dormir. Su viejo maestro le da un farol y lo manda a recorrer el templo para ver qué queda por hacer antes del amanecer. Ahí fuera hay otro vigilante, le dice. Si lo encuentras, salúdalo de mi parte.\n\nEs un cuento para adultos de una hora, con una sola voz tranquila y sin música. A los tres minutos la pantalla se queda casi a oscuras, así que puedes dejarlo puesto junto a la cama. La narración está en inglés. No hace falta llegar al final.\n\nHay un cuento nuevo cada semana. Suscríbete si quieres escuchar el siguiente.\n\n#cuentosparadormir #budismo #sleepstory #zenstories"
   ],
   "pt": [
    "História Budista para Dormir | O Monge que Não Conseguia Dormir (1 Hora, em Inglês)",
    "Ren, um jovem monge zen, não dorme há dezenove noites. O velho mestre dá uma lanterna a ele e pede que dê uma volta pelo templo para ver o que ainda falta fazer antes do amanhecer. Lá fora há outro vigia, avisa ele. Se encontrar com ele, manda um abraço meu.\n\nÉ uma história para adultos, com uma hora de duração, uma única voz calma e nenhuma música. Depois de uns três minutos a tela fica quase escura, então dá para deixar ao lado da cama. A narração é em inglês. Não precisa chegar ao fim.\n\nTem história nova toda semana. Se inscreva para ouvir a próxima.\n\n#historiasparadormir #budismo #sleepstory #zenstories"
   ],
   "ko": [
    "잠들기 전 듣는 불교 수면 동화 | 잠들지 못한 스님 (영어 낭독, 1시간)",
    "젊은 선승 렌은 열아홉 밤째 잠을 이루지 못했습니다. 늙은 스승은 등불을 건네며 아침이 오기 전에 할 일이 남았는지 절을 둘러보라고 합니다. 밖에 야경꾼이 한 사람 더 있으니 만나거든 안부를 전해 달라고도 합니다.\n\n차분한 목소리 하나로 들려주는 한 시간짜리 어른들을 위한 수면 동화입니다. 음악은 없습니다. 3분쯤 지나면 화면이 거의 어두워지니 머리맡에 켜 두셔도 됩니다. 낭독은 영어입니다. 끝까지 듣지 않으셔도 괜찮습니다.\n\n매주 새 이야기를 올립니다. 다음 이야기도 듣고 싶다면 구독해 주세요.\n\n#수면동화 #불교 #sleepstory #zenstories"
   ],
   "de": [
    "Buddhistische Einschlafgeschichte | Der Mönch, der nicht schlafen konnte (1 Std., Englisch)",
    "Ren, ein junger Zen-Mönch, hat seit neunzehn Nächten nicht geschlafen. Sein alter Lehrer drückt ihm eine Laterne in die Hand und schickt ihn durch den Tempel. Er soll nachsehen, was bis zum Morgen noch zu tun ist. Da draußen ist noch ein Wächter, sagt er. Wenn du ihn triffst, grüß ihn von mir.\n\nEine Einschlafgeschichte für Erwachsene, eine Stunde lang, mit einer ruhigen Stimme und ohne Musik. Nach etwa drei Minuten wird das Bild fast dunkel, du kannst sie also neben dem Bett laufen lassen. Erzählt wird auf Englisch. Bis zum Ende musst du nicht wach bleiben.\n\nJede Woche kommt eine neue Geschichte. Abonniere den Kanal, wenn du die nächste hören möchtest.\n\n#einschlafgeschichten #buddhismus #sleepstory #zenstories"
   ],
   "fr": [
    "Histoire Bouddhiste pour Dormir | Le Moine qui ne Pouvait pas Dormir (1 Heure, en Anglais)",
    "Ren, un jeune moine zen, n'a pas dormi depuis dix-neuf nuits. Son vieux maître lui donne une lanterne et l'envoie faire le tour du temple pour voir ce qu'il reste à faire avant le matin. Il y a un autre veilleur dehors, ajoute-t-il. Si tu le croises, passe-lui le bonjour.\n\nC'est une histoire pour adultes d'une heure, avec une seule voix calme et sans musique. Au bout de trois minutes environ, l'écran devient presque noir : vous pouvez la laisser tourner près du lit. La narration est en anglais. Pas besoin d'aller jusqu'au bout.\n\nIl y a une nouvelle histoire chaque semaine. Abonnez-vous pour écouter la prochaine.\n\n#histoirepourdormir #bouddhisme #sleepstory #zenstories"
   ],
   "ru": [
    "Буддийская история для сна | Монах, который не мог заснуть (1 час, на английском)",
    "Молодой дзенский монах Рэн не спит уже девятнадцать ночей. Старый учитель даёт ему фонарь и отправляет обойти храм: посмотреть, что ещё нужно сделать до утра. Там ходит ещё один сторож, говорит он. Встретишь, передай от меня привет.\n\nЭто история на ночь для взрослых, она идёт час. Один спокойный голос, без музыки. Минуты через три экран почти гаснет, так что видео можно оставить включённым у кровати. Рассказ на английском. Дослушивать до конца не обязательно.\n\nНовая история выходит каждую неделю. Подпишитесь, если хотите услышать следующую.\n\n#историидлясна #буддизм #sleepstory #zenstories"
   ],
   "id": [
    "Cerita Buddhis Pengantar Tidur | Biksu yang Tak Bisa Tidur (1 Jam, Bahasa Inggris)",
    "Ren, seorang biksu Zen muda, sudah sembilan belas malam tidak tidur. Gurunya yang tua memberinya lentera dan menyuruhnya berkeliling kuil untuk melihat apa yang masih harus dikerjakan sebelum pagi. Di luar sana ada penjaga malam yang lain, katanya. Kalau ketemu, titip salam dariku.\n\nIni cerita pengantar tidur untuk orang dewasa, satu jam, dengan satu suara yang tenang dan tanpa musik. Setelah sekitar tiga menit layar menjadi hampir gelap, jadi bisa dibiarkan menyala di samping tempat tidur. Ceritanya dalam bahasa Inggris. Tidak perlu mendengarkan sampai selesai.\n\nAda cerita baru setiap minggu. Subscribe kalau ingin mendengar yang berikutnya.\n\n#ceritapengantartidur #buddhisme #sleepstory #zenstories"
   ],
   "pl": [
    "Buddyjska Opowieść na Dobranoc | Mnich, który nie mógł zasnąć (1 Godzina, po Angielsku)",
    "Ren, młody mnich zen, nie śpi już od dziewiętnastu nocy. Stary nauczyciel daje mu latarnię i każe obejść świątynię, żeby sprawdził, co jeszcze trzeba zrobić przed świtem. Jest tam jeszcze jeden stróż, mówi. Jeśli go spotkasz, pozdrów go ode mnie.\n\nTo opowieść na dobranoc dla dorosłych. Trwa godzinę, jest w niej jeden spokojny głos i nie ma muzyki. Po około trzech minutach ekran robi się prawie ciemny, więc możesz zostawić ją włączoną przy łóżku. Narracja jest po angielsku. Nie trzeba słuchać do końca.\n\nNowa opowieść pojawia się co tydzień. Zasubskrybuj, jeśli chcesz usłyszeć następną.\n\n#bajkinadobranoc #buddyzm #sleepstory #zenstories"
   ],
   "he": [
    "סיפור בודהיסטי לשינה | הנזיר שלא הצליח להירדם (שעה, באנגלית)",
    "רן, נזיר זן צעיר, לא ישן כבר תשעה עשר לילות. המורה הזקן שלו נותן לו פנס ושולח אותו להסתובב במקדש ולבדוק מה עוד צריך לעשות לפני הבוקר. יש שם בחוץ עוד שומר, הוא אומר. אם תפגוש אותו, תמסור לו ד״ש ממני.\n\nזה סיפור לפני השינה למבוגרים, באורך שעה, עם קול אחד רגוע ובלי מוזיקה. אחרי בערך שלוש דקות המסך כמעט נחשך, אז אפשר להשאיר אותו דולק ליד המיטה. הקריינות באנגלית. לא חייבים להגיע לסוף.\n\nסיפור חדש עולה בכל שבוע. תירשמו לערוץ אם בא לכם לשמוע את הבא.\n\n#סיפוריםלשינה #בודהיזם #sleepstory #zenstories"
   ],
   "uk": [
    "Буддійська історія для сну | Монах, який не міг заснути (1 година, англійською)",
    "Молодий дзенський монах Рен не спить уже дев'ятнадцять ночей. Старий учитель дає йому ліхтар і посилає обійти храм: подивитися, що ще треба зробити до ранку. Там ходить ще один сторож, каже він. Зустрінеш, передай від мене вітання.\n\nЦе історія на ніч для дорослих, вона триває годину. Один спокійний голос, без музики. Хвилини за три екран майже гасне, тож відео можна залишити ввімкненим біля ліжка. Розповідь англійською. Дослухати до кінця не обов'язково.\n\nНова історія виходить щотижня. Підпишіться, якщо хочете почути наступну.\n\n#історіїдлясну #буддизм #sleepstory #zenstories"
   ]
  }
 },
 "SHIKA": {
  "id": "Aip-RhENpnE",
  "texts": {
   "ja": [
    "侍の瞑想音楽｜初雪の鹿 SHIKA（3時間）尺八と琴｜作業用・勉強用・睡眠用",
    "初雪の杉林を、侍がひとりで歩いています。小川の向こうから、一頭の鹿がじっとこちらを見ています。侍は腰をおろし、ただ静かに待ちました。しばらくすると、鹿のほうからそばに来てくれました。\n\n尺八と琴のゆっくりした音楽を3時間。仕事や勉強のおともに、瞑想に、眠る前に。歌は入っていません。\n\n毎週、新しい和の禅音楽を公開しています。よかったらチャンネル登録してください。\n\n#作業用BGM #睡眠用BGM #samuraimusic #zenmusic"
   ],
   "es": [
    "Música samurái para concentrarse y dormir | El ciervo y la primera nieve — SHIKA (3 horas)",
    "Un samurái camina solo por un bosque de cedros con la primera nieve. Desde el otro lado del arroyo lo mira un ciervo. Él se sienta y se queda quieto, sin pedir nada. Al rato, el ciervo se acerca y se queda a su lado.\n\nTres horas de flauta shakuhachi y koto, muy tranquilas. Para trabajar, estudiar, meditar o dormir. Sin voces.\n\nCada semana hay música zen japonesa nueva. Suscríbete si quieres escuchar la próxima.\n\n#musicaparaestudiar #musicaparadormir #samuraimusic #zenmusic"
   ],
   "pt": [
    "Música samurai para foco e sono | O cervo e a primeira neve — SHIKA (3 horas)",
    "Um samurai caminha sozinho por uma floresta de cedros na primeira neve. Do outro lado do riacho, um cervo olha para ele. O samurai se senta e fica quieto, sem pedir nada. Depois de um tempo, o cervo chega perto e fica ao lado dele.\n\nTrês horas de flauta shakuhachi e koto, bem calmas. Para trabalhar, estudar, meditar ou dormir. Sem vocais.\n\nToda semana tem música zen japonesa nova. Se inscreva para ouvir a próxima.\n\n#musicaparaestudar #musicaparadormir #samuraimusic #zenmusic"
   ],
   "ko": [
    "사무라이 명상 음악 | 첫눈과 사슴 SHIKA (3시간) 집중, 공부, 수면",
    "첫눈이 내린 삼나무 숲을 사무라이가 혼자 걷고 있습니다. 개울 건너에서 사슴 한 마리가 그를 바라봅니다. 사무라이는 자리에 앉아 아무것도 바라지 않고 가만히 있습니다. 얼마 뒤 사슴이 다가와 곁에 섭니다.\n\n샤쿠하치와 고토로 만든 잔잔한 음악 3시간입니다. 일할 때, 공부할 때, 명상할 때, 잠들기 전에 틀어 두세요. 노래는 없습니다.\n\n매주 새로운 일본 선 음악이 올라옵니다. 다음 음악도 듣고 싶다면 구독해 주세요.\n\n#집중음악 #수면음악 #samuraimusic #zenmusic"
   ],
   "de": [
    "Samurai-Musik zum Lernen & Einschlafen | Der Hirsch im ersten Schnee — SHIKA (3 Std.)",
    "Ein Samurai geht allein durch einen Zedernwald, es ist der erste Schnee. Vom anderen Ufer des Bachs schaut ihm ein Hirsch zu. Er setzt sich hin, bleibt ruhig und will nichts von ihm. Nach einer Weile kommt der Hirsch und stellt sich neben ihn.\n\nDrei Stunden ruhige Musik mit Shakuhachi-Flöte und Koto. Zum Arbeiten, Lernen, Meditieren oder Einschlafen. Ohne Gesang.\n\nJede Woche gibt es hier neue japanische Zen-Musik. Abonniere den Kanal, wenn du die nächste hören möchtest.\n\n#Konzentrationsmusik #Einschlafmusik #samuraimusic #zenmusic"
   ],
   "fr": [
    "Musique samouraï pour étudier et dormir | Le cerf et la première neige — SHIKA (3 h)",
    "Un samouraï marche seul dans une forêt de cèdres, sous la première neige. De l'autre côté du ruisseau, un cerf le regarde. Il s'assoit et ne bouge plus, sans rien demander. Au bout d'un moment, le cerf vient se mettre à côté de lui.\n\nTrois heures de flûte shakuhachi et de koto, tout en douceur. Pour travailler, étudier, méditer ou s'endormir. Sans voix.\n\nIl y a de la nouvelle musique zen japonaise chaque semaine. Abonnez-vous si vous voulez entendre la prochaine.\n\n#musiquepouretudier #musiquepourdormir #samuraimusic #zenmusic"
   ],
   "ru": [
    "Самурайская музыка для работы, учёбы и сна | Олень и первый снег — SHIKA (3 часа)",
    "Самурай идёт один по кедровому лесу, только что выпал первый снег. С другого берега ручья на него смотрит олень. Самурай садится и просто сидит тихо, ничего от него не хочет. Через какое-то время олень сам подходит и встаёт рядом.\n\nТри часа спокойной музыки: флейта сякухати и кото. Для работы, учёбы, медитации или сна. Без вокала.\n\nКаждую неделю здесь выходит новая японская дзен-музыка. Подпишитесь, если хотите услышать следующую.\n\n#музыкадляработы #музыкадлясна #samuraimusic #zenmusic"
   ],
   "id": [
    "Musik samurai untuk fokus & tidur | Rusa dan salju pertama — SHIKA (3 Jam)",
    "Seorang samurai berjalan sendirian di hutan cedar saat salju pertama turun. Dari seberang sungai kecil, seekor rusa memandanginya. Dia duduk dan diam saja, tidak meminta apa-apa. Tidak lama kemudian, rusa itu datang dan berdiri di sampingnya.\n\nTiga jam musik tenang dengan seruling shakuhachi dan koto. Untuk bekerja, belajar, meditasi, atau tidur. Tanpa vokal.\n\nSetiap minggu ada musik zen Jepang baru di sini. Subscribe kalau ingin mendengar yang berikutnya.\n\n#musikbelajar #musiktidur #samuraimusic #zenmusic"
   ],
   "pl": [
    "Muzyka samurajska do nauki i snu | Jeleń i pierwszy śnieg — SHIKA (3 godz.)",
    "Samuraj idzie sam przez cedrowy las, spadł właśnie pierwszy śnieg. Z drugiego brzegu strumienia patrzy na niego jeleń. Samuraj siada i siedzi cicho, niczego od niego nie chce. Po chwili jeleń sam podchodzi i staje obok.\n\nTrzy godziny spokojnej muzyki na flet shakuhachi i koto. Do pracy, nauki, medytacji albo snu. Bez wokalu.\n\nCo tydzień pojawia się tu nowa japońska muzyka zen. Zasubskrybuj, jeśli chcesz usłyszeć następną.\n\n#muzykadonauki #muzykadosnu #samuraimusic #zenmusic"
   ],
   "he": [
    "מוזיקת סמוראים לריכוז ולשינה | האייל והשלג הראשון — SHIKA (3 שעות)",
    "סמוראי הולך לבד ביער ארזים, בדיוק ירד השלג הראשון. מהצד השני של הנחל מסתכל עליו אייל. הוא מתיישב ופשוט יושב בשקט, בלי לבקש כלום. אחרי כמה זמן האייל בא לבד ונעמד לידו.\n\nשלוש שעות של מוזיקה רגועה עם חליל שאקוהאצ'י וקוטו. לעבודה, ללימודים, למדיטציה או לשינה. בלי שירה.\n\nבכל שבוע עולה כאן מוזיקת זן יפנית חדשה. תירשמו לערוץ אם בא לכם לשמוע את הבאה.\n\n#מוזיקהלריכוז #מוזיקהלשינה #samuraimusic #zenmusic"
   ],
   "uk": [
    "Самурайська музика для роботи, навчання та сну | Олень і перший сніг — SHIKA (3 години)",
    "Самурай іде сам кедровим лісом, щойно випав перший сніг. З другого берега струмка на нього дивиться олень. Самурай сідає і просто тихо сидить, нічого від нього не хоче. За якийсь час олень сам підходить і стає поруч.\n\nТри години спокійної музики: флейта сякухаті й кото. Для роботи, навчання, медитації чи сну. Без вокалу.\n\nЩотижня тут виходить нова японська дзен-музика. Підпишіться, якщо хочете почути наступну.\n\n#музикадляроботи #музикадлясну #samuraimusic #zenmusic"
   ]
  }
 },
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
    "Pada suatu malam musim dingin, seorang pembuat tembikar tua di Jepang menerima mangkuk yang pecah menjadi tujuh keping. Seharusnya ada delapan. Ke mana keping yang terakhir?\n\nIni cerita pengantar tidur untuk orang dewasa, satu jam, dengan satu suara yang tenang dan tanpa musik. Setelah sekitar tiga menit layar menjadi hampir gelap, jadi bisa dibiarkan menyala di samping tempat tidur. Ceritanya dalam bahasa Inggris, dengan subtitle bahasa Inggris.\n\nAda cerita baru setiap minggu. Subscribe kalau ingin mendengar yang berikutnya.\n\n#ceritapengantartidur #kintsugi #sleepstory #zenstories"
   ],
   "he": [
    "סיפור זן לשינה | הקדר שתיקן את השבור (שעה, באנגלית)",
    "בערב חורף אחד מביאים לקדר יפני זקן קערה שנשברה לשבעה חלקים. היו צריכים להיות שמונה. לאן נעלם החלק האחרון?\n\nזה סיפור לפני השינה למבוגרים, באורך שעה, עם קול אחד רגוע ובלי מוזיקה. אחרי בערך שלוש דקות המסך כמעט נחשך, אז אפשר להשאיר אותו דולק ליד המיטה. הקריינות באנגלית, עם כתוביות באנגלית.\n\nסיפור חדש עולה בכל שבוע. תירשמו לערוץ אם בא לכם לשמוע את הבא.\n\n#סיפוריםלשינה #קינצוגי #sleepstory #zenstories"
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
