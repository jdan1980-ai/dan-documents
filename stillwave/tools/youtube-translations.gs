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

// Добавляет недостающие языки у старых видео. Уже стоящие переводы не трогает.
// Если не успеет за один раз, запустите ещё раз: продолжит с того же места.
function step7_old_videos() {
  checkChannel_();
  var start = Date.now(), ids = Object.keys(OLD), ready = 0, done = 0, bad = [], rest = 0;
  for (var i = 0; i < ids.length; i += 50) {
    var part = ids.slice(i, i + 50), found = {};
    var q = YouTube.Videos.list('snippet,localizations,contentDetails', { id: part.join(','), maxResults: 50 });
    (q.items || []).forEach(function (v) { found[v.id] = v; });
    part.forEach(function (id) {
      var v = found[id];
      if (!v) { bad.push(id + ': не нашёл'); return; }
      var old = v.localizations || {}, themes = OLD[id][3], body = { id: id, localizations: {} }, c, s = v.snippet;
      var miss = Object.keys(themes).filter(function (l) { return !codes_(old, l).length; });
      if (!miss.length) { ready++; return; }
      if (Date.now() - start > 240000) { rest++; return; }
      for (c in old) body.localizations[c] = old[c];
      miss.forEach(function (l) { body.localizations[PUT[l] || l] = oldText_(id, l, seconds_(v.contentDetails.duration)); });
      var parts = 'localizations';
      if (!s.defaultLanguage) {
        parts = 'snippet,localizations';
        body.snippet = { title: s.title, description: s.description, categoryId: s.categoryId, defaultLanguage: 'en' };
        if (s.tags) body.snippet.tags = s.tags;
        if (s.defaultAudioLanguage) body.snippet.defaultAudioLanguage = s.defaultAudioLanguage;
      }
      try { save_(body, parts, s); done++; }
      catch (e) { bad.push(id + ' ' + s.title.slice(0, 40) + ': ' + e.message); }
      Utilities.sleep(200);
    });
  }
  Logger.log('Добавил переводы сейчас: ' + done + ' видео. Уже были готовы: ' + ready + '.');
  bad.slice(0, 15).forEach(function (x) { Logger.log('⚠️ ' + x); });
  if (bad.length) Logger.log('⚠️ С ошибкой: ' + bad.length + '. Пришлите снимок этого окна Claude.');
  if (rest) Logger.log('⏳ Осталось ' + rest + '. Запустите step7_old_videos ещё раз.');
  if (!rest && !bad.length) Logger.log('✅ Готово. Через пару минут проверьте: step0_all_videos.');
}
// Если YouTube не видит язык названия, сначала ставит английский, потом переводы
function save_(body, parts, s) {
  try { YouTube.Videos.update(body, parts); return; }
  catch (e) { if (!/default language/i.test(e.message)) throw e; }
  var err, langs = 'язык названия ' + (s.defaultLanguage || 'нет') + ', язык видео ' + (s.defaultAudioLanguage || 'нет');
  for (var step = 0; step < 2; step++) {
    var sn = { title: s.title, description: s.description, categoryId: s.categoryId, defaultLanguage: 'en' };
    if (s.tags) sn.tags = s.tags;
    sn.defaultAudioLanguage = step || !s.defaultAudioLanguage ? 'en' : s.defaultAudioLanguage;
    try {
      YouTube.Videos.update({ id: body.id, snippet: sn }, 'snippet');
      Utilities.sleep(1500);
      YouTube.Videos.update({ id: body.id, snippet: sn, localizations: body.localizations }, 'snippet,localizations');
      return;
    } catch (e2) { err = e2; }
  }
  throw new Error(err.message + ' [' + langs + ']');
}
function oldText_(id, l, sec) {
  var o = OLD[id], k = KINDS[o[0]][l], theme = o[3][l], hz = /^\d+$/.test(o[1]), name = hz ? '' : o[1];
  var head = k[0].replace('{}', o[1]), d = duration_(sec, l), title;
  if (l === 'ja') title = head + '｜' + (name ? (o[2] ? o[2] + ' ' : '') + name + '　' : '') + theme + '（' + d + '）';
  else {
    title = head + ' | ' + theme + (name ? ' — ' + name : '') + ' (' + d + ')';
    if (title.length > 100) title = head + ' | ' + theme + ' (' + d + ')';
  }
  var end = l === 'ja' ? '。' : '.';
  return { title: title, description: theme + end + '\n\n' + k[1] };
}
function duration_(sec, l) {
  var h = Math.round(sec / 1800) / 2, m = Math.round(sec / 60), min = h < 1, n = min ? m : h, t = String(n);
  if (l !== 'ja' && l !== 'ko' && l !== 'he') t = t.replace('.', ',');
  var pick = function (one, few, many, half) {
    if (n % 1) return half;
    var a = n % 10, b = n % 100;
    if (a === 1 && b !== 11 && (l !== 'pl' || n === 1)) return one;
    return a >= 2 && a <= 4 && (b < 12 || b > 14) ? few : many;
  };
  if (min) return { ja: t + '分', ko: t + '분', es: t + ' min', pt: t + ' min', de: t + ' Min.', fr: t + ' min', ru: t + ' мин', id: t + ' menit', pl: t + ' min', he: t + ' דקות', uk: t + ' хв' }[l];
  return { ja: t + '時間', ko: t + '시간', es: t + (n === 1 ? ' hora' : ' horas'), pt: t + (n < 2 ? ' hora' : ' horas'), de: t + ' Std.', fr: t + ' h',
    ru: t + ' ' + pick('час', 'часа', 'часов', 'часа'), id: t + ' jam', pl: t + ' godz.',
    he: n === 1 ? 'שעה' : n === 2 ? 'שעתיים' : t + ' שעות', uk: t + ' ' + pick('година', 'години', 'годин', 'години') }[l];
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

// Старые видео: фразы по видам музыки и тема каждого видео
var KINDS = {"zf": {"ja": ["集中できる和の禅音楽", "仕事や勉強のときに、うしろで静かに流しておくのにぴったりです。再生したら、あとは自分のことに集中してください。\n\n毎週、新しい和の禅音楽を公開しています。よかったらチャンネル登録してください。\n\n#作業用BGM #zenmusic #japanesemusic"], "es": ["Música zen japonesa para concentrarse", "Va bien de fondo para trabajar o estudiar. Ponla bajita y a lo tuyo.\n\nCada semana hay música zen japonesa nueva. Suscríbete si quieres escuchar la próxima.\n\n#musicaparaestudiar #zenmusic #japanesemusic"], "pt": ["Música zen japonesa para foco", "Boa para deixar tocando enquanto você trabalha ou estuda. Coloque baixinho e siga com as suas coisas.\n\nToda semana tem música zen japonesa nova. Se inscreva para ouvir a próxima.\n\n#musicaparaestudar #zenmusic #japanesemusic"], "ko": ["집중을 위한 일본 선 음악", "일하거나 공부할 때 잔잔하게 틀어 두기 좋습니다. 틀어 놓고 하던 일에 집중하세요.\n\n매주 새로운 일본 선 음악이 올라옵니다. 다음 음악도 듣고 싶다면 구독해 주세요.\n\n#집중음악 #zenmusic #japanesemusic"], "de": ["Japanische Zen-Musik zum Lernen", "Läuft gut im Hintergrund, wenn du arbeitest oder lernst. Leise anmachen und einfach loslegen.\n\nJede Woche gibt es hier neue japanische Zen-Musik. Abonniere den Kanal, wenn du die nächste hören möchtest.\n\n#Konzentrationsmusik #zenmusic #japanesemusic"], "fr": ["Musique zen japonaise pour se concentrer", "Parfait en fond pour travailler ou étudier. Mettez-la doucement et faites ce que vous avez à faire.\n\nIl y a de la nouvelle musique zen japonaise chaque semaine. Abonnez-vous si vous voulez entendre la prochaine.\n\n#musiquepouretudier #zenmusic #japanesemusic"], "ru": ["Японская музыка для работы и учёбы", "Хорошо звучит фоном, когда работаешь или учишься. Включите негромко и занимайтесь своим делом.\n\nКаждую неделю здесь выходит новая японская дзен-музыка. Подпишитесь, если хотите услышать следующую.\n\n#музыкадляработы #zenmusic #japanesemusic"], "id": ["Musik zen Jepang untuk fokus", "Enak jadi latar saat bekerja atau belajar. Putar pelan saja, lalu lanjutkan kegiatanmu.\n\nSetiap minggu ada musik zen Jepang baru di sini. Subscribe kalau ingin mendengar yang berikutnya.\n\n#musikbelajar #zenmusic #japanesemusic"], "pl": ["Japońska muzyka do nauki i pracy", "Dobrze brzmi w tle, gdy pracujesz albo się uczysz. Włącz cicho i rób swoje.\n\nCo tydzień pojawia się tu nowa japońska muzyka zen. Zasubskrybuj, jeśli chcesz usłyszeć następną.\n\n#muzykadonauki #zenmusic #japanesemusic"], "he": ["מוזיקת זן יפנית לריכוז", "עובד טוב ברקע כשעובדים או לומדים. שימו בשקט ותעשו את שלכם.\n\nבכל שבוע עולה כאן מוזיקת זן יפנית חדשה. תירשמו לערוץ אם בא לכם לשמוע את הבאה.\n\n#מוזיקהלריכוז #zenmusic #japanesemusic"], "uk": ["Японська музика для роботи й навчання", "Добре звучить тлом, коли працюєш чи вчишся. Увімкніть тихенько й займайтеся своєю справою.\n\nЩотижня тут виходить нова японська дзен-музика. Підпишіться, якщо хочете почути наступну.\n\n#музикадляроботи #zenmusic #japanesemusic"]}, "zs": {"ja": ["眠れる和の音楽", "小さめの音で流して、布団に入ってください。途中で眠ってしまって大丈夫です。\n\n毎週、新しい和の禅音楽を公開しています。よかったらチャンネル登録してください。\n\n#睡眠用BGM #zenmusic #japanesemusic"], "es": ["Música japonesa para dormir", "Ponla bajita y métete en la cama. No pasa nada si te duermes a la mitad.\n\nCada semana hay música zen japonesa nueva. Suscríbete si quieres escuchar la próxima.\n\n#musicaparadormir #zenmusic #japanesemusic"], "pt": ["Música japonesa para dormir", "Coloque baixinho e vá para a cama. Pode dormir no meio, não tem problema.\n\nToda semana tem música zen japonesa nova. Se inscreva para ouvir a próxima.\n\n#musicaparadormir #zenmusic #japanesemusic"], "ko": ["잠잘 때 듣는 일본 음악", "소리를 작게 해 두고 편하게 누우세요. 듣다가 잠들어도 괜찮습니다.\n\n매주 새로운 일본 선 음악이 올라옵니다. 다음 음악도 듣고 싶다면 구독해 주세요.\n\n#수면음악 #zenmusic #japanesemusic"], "de": ["Japanische Musik zum Einschlafen", "Leise anmachen und ins Bett legen. Es macht gar nichts, wenn du mittendrin einschläfst.\n\nJede Woche gibt es hier neue japanische Zen-Musik. Abonniere den Kanal, wenn du die nächste hören möchtest.\n\n#Einschlafmusik #zenmusic #japanesemusic"], "fr": ["Musique japonaise pour dormir", "Mettez-la tout doucement et allongez-vous. Ce n'est pas grave si vous vous endormez au milieu.\n\nIl y a de la nouvelle musique zen japonaise chaque semaine. Abonnez-vous si vous voulez entendre la prochaine.\n\n#musiquepourdormir #zenmusic #japanesemusic"], "ru": ["Японская музыка для сна", "Включите негромко и ложитесь. Если уснёте на середине, так и задумано.\n\nКаждую неделю здесь выходит новая японская дзен-музыка. Подпишитесь, если хотите услышать следующую.\n\n#музыкадлясна #zenmusic #japanesemusic"], "id": ["Musik Jepang untuk tidur", "Putar pelan, lalu rebahan. Tidak apa-apa kalau tertidur di tengah jalan.\n\nSetiap minggu ada musik zen Jepang baru di sini. Subscribe kalau ingin mendengar yang berikutnya.\n\n#musiktidur #zenmusic #japanesemusic"], "pl": ["Japońska muzyka do snu", "Włącz cicho i połóż się. Nic nie szkodzi, jeśli zaśniesz w połowie.\n\nCo tydzień pojawia się tu nowa japońska muzyka zen. Zasubskrybuj, jeśli chcesz usłyszeć następną.\n\n#muzykadosnu #zenmusic #japanesemusic"], "he": ["מוזיקה יפנית לשינה", "שימו בשקט ותיכנסו למיטה. אם נרדמתם באמצע, זה בסדר גמור.\n\nבכל שבוע עולה כאן מוזיקת זן יפנית חדשה. תירשמו לערוץ אם בא לכם לשמוע את הבאה.\n\n#מוזיקהלשינה #zenmusic #japanesemusic"], "uk": ["Японська музика для сну", "Увімкніть тихенько й лягайте. Якщо заснете посередині, так і задумано.\n\nЩотижня тут виходить нова японська дзен-музика. Підпишіться, якщо хочете почути наступну.\n\n#музикадлясну #zenmusic #japanesemusic"]}, "zm": {"ja": ["和の瞑想音楽", "楽な姿勢で座って、ただ聴いてください。瞑想やヨガのとき、忙しかった一日の終わりにもどうぞ。\n\n毎週、新しい和の禅音楽を公開しています。よかったらチャンネル登録してください。\n\n#瞑想音楽 #zenmusic #japanesemusic"], "es": ["Música zen para meditar", "Siéntate cómodo y solo escucha. Sirve para meditar, para hacer yoga o para desconectar después de un día largo.\n\nCada semana hay música zen japonesa nueva. Suscríbete si quieres escuchar la próxima.\n\n#musicaparameditar #zenmusic #japanesemusic"], "pt": ["Música zen para meditar", "Sente de um jeito confortável e só escute. Serve para meditar, fazer ioga ou desligar depois de um dia cheio.\n\nToda semana tem música zen japonesa nova. Se inscreva para ouvir a próxima.\n\n#musicaparameditar #zenmusic #japanesemusic"], "ko": ["일본 명상 음악", "편하게 앉아서 그냥 들어 보세요. 명상이나 요가를 할 때, 힘든 하루를 마친 뒤에도 좋습니다.\n\n매주 새로운 일본 선 음악이 올라옵니다. 다음 음악도 듣고 싶다면 구독해 주세요.\n\n#명상음악 #zenmusic #japanesemusic"], "de": ["Zen-Musik zum Meditieren", "Setz dich bequem hin und hör einfach zu. Passt zum Meditieren, zum Yoga oder nach einem langen Tag.\n\nJede Woche gibt es hier neue japanische Zen-Musik. Abonniere den Kanal, wenn du die nächste hören möchtest.\n\n#Meditationsmusik #zenmusic #japanesemusic"], "fr": ["Musique zen pour méditer", "Installez-vous bien et écoutez, tout simplement. Pour méditer, faire du yoga ou souffler après une longue journée.\n\nIl y a de la nouvelle musique zen japonaise chaque semaine. Abonnez-vous si vous voulez entendre la prochaine.\n\n#musiquedemeditation #zenmusic #japanesemusic"], "ru": ["Дзен-музыка для медитации", "Сядьте поудобнее и просто слушайте. Подойдёт для медитации, йоги или чтобы выдохнуть после трудного дня.\n\nКаждую неделю здесь выходит новая японская дзен-музыка. Подпишитесь, если хотите услышать следующую.\n\n#музыкадлямедитации #zenmusic #japanesemusic"], "id": ["Musik zen untuk meditasi", "Duduk yang nyaman dan dengarkan saja. Cocok untuk meditasi, yoga, atau melepas lelah setelah hari yang panjang.\n\nSetiap minggu ada musik zen Jepang baru di sini. Subscribe kalau ingin mendengar yang berikutnya.\n\n#musikmeditasi #zenmusic #japanesemusic"], "pl": ["Muzyka zen do medytacji", "Usiądź wygodnie i po prostu słuchaj. Do medytacji, jogi albo żeby odetchnąć po długim dniu.\n\nCo tydzień pojawia się tu nowa japońska muzyka zen. Zasubskrybuj, jeśli chcesz usłyszeć następną.\n\n#muzykadomedytacji #zenmusic #japanesemusic"], "he": ["מוזיקת זן למדיטציה", "שבו בנוח ופשוט תקשיבו. מתאים למדיטציה, ליוגה או כדי להירגע אחרי יום ארוך.\n\nבכל שבוע עולה כאן מוזיקת זן יפנית חדשה. תירשמו לערוץ אם בא לכם לשמוע את הבאה.\n\n#מוזיקהלמדיטציה #zenmusic #japanesemusic"], "uk": ["Дзен-музика для медитації", "Сядьте зручніше й просто слухайте. Підійде для медитації, йоги або щоб видихнути після важкого дня.\n\nЩотижня тут виходить нова японська дзен-музика. Підпишіться, якщо хочете почути наступну.\n\n#музикадлямедитації #zenmusic #japanesemusic"]}, "zr": {"ja": ["心が落ち着く和の音楽", "楽な姿勢で座って、ただ聴いてください。瞑想やヨガのとき、忙しかった一日の終わりにもどうぞ。\n\n毎週、新しい和の禅音楽を公開しています。よかったらチャンネル登録してください。\n\n#瞑想音楽 #zenmusic #japanesemusic"], "es": ["Música japonesa para relajarse", "Siéntate cómodo y solo escucha. Sirve para meditar, para hacer yoga o para desconectar después de un día largo.\n\nCada semana hay música zen japonesa nueva. Suscríbete si quieres escuchar la próxima.\n\n#musicaparameditar #zenmusic #japanesemusic"], "pt": ["Música japonesa para relaxar", "Sente de um jeito confortável e só escute. Serve para meditar, fazer ioga ou desligar depois de um dia cheio.\n\nToda semana tem música zen japonesa nova. Se inscreva para ouvir a próxima.\n\n#musicaparameditar #zenmusic #japanesemusic"], "ko": ["마음이 편안해지는 일본 음악", "편하게 앉아서 그냥 들어 보세요. 명상이나 요가를 할 때, 힘든 하루를 마친 뒤에도 좋습니다.\n\n매주 새로운 일본 선 음악이 올라옵니다. 다음 음악도 듣고 싶다면 구독해 주세요.\n\n#명상음악 #zenmusic #japanesemusic"], "de": ["Japanische Musik zum Entspannen", "Setz dich bequem hin und hör einfach zu. Passt zum Meditieren, zum Yoga oder nach einem langen Tag.\n\nJede Woche gibt es hier neue japanische Zen-Musik. Abonniere den Kanal, wenn du die nächste hören möchtest.\n\n#Meditationsmusik #zenmusic #japanesemusic"], "fr": ["Musique japonaise pour se détendre", "Installez-vous bien et écoutez, tout simplement. Pour méditer, faire du yoga ou souffler après une longue journée.\n\nIl y a de la nouvelle musique zen japonaise chaque semaine. Abonnez-vous si vous voulez entendre la prochaine.\n\n#musiquedemeditation #zenmusic #japanesemusic"], "ru": ["Спокойная японская музыка", "Сядьте поудобнее и просто слушайте. Подойдёт для медитации, йоги или чтобы выдохнуть после трудного дня.\n\nКаждую неделю здесь выходит новая японская дзен-музыка. Подпишитесь, если хотите услышать следующую.\n\n#музыкадлямедитации #zenmusic #japanesemusic"], "id": ["Musik Jepang yang menenangkan", "Duduk yang nyaman dan dengarkan saja. Cocok untuk meditasi, yoga, atau melepas lelah setelah hari yang panjang.\n\nSetiap minggu ada musik zen Jepang baru di sini. Subscribe kalau ingin mendengar yang berikutnya.\n\n#musikmeditasi #zenmusic #japanesemusic"], "pl": ["Spokojna japońska muzyka", "Usiądź wygodnie i po prostu słuchaj. Do medytacji, jogi albo żeby odetchnąć po długim dniu.\n\nCo tydzień pojawia się tu nowa japońska muzyka zen. Zasubskrybuj, jeśli chcesz usłyszeć następną.\n\n#muzykadomedytacji #zenmusic #japanesemusic"], "he": ["מוזיקה יפנית רגועה", "שבו בנוח ופשוט תקשיבו. מתאים למדיטציה, ליוגה או כדי להירגע אחרי יום ארוך.\n\nבכל שבוע עולה כאן מוזיקת זן יפנית חדשה. תירשמו לערוץ אם בא לכם לשמוע את הבאה.\n\n#מוזיקהלמדיטציה #zenmusic #japanesemusic"], "uk": ["Спокійна японська музика", "Сядьте зручніше й просто слухайте. Підійде для медитації, йоги або щоб видихнути після важкого дня.\n\nЩотижня тут виходить нова японська дзен-музика. Підпишіться, якщо хочете почути наступну.\n\n#музикадлямедитації #zenmusic #japanesemusic"]}, "sf": {"ja": ["侍の音楽 集中・作業用BGM", "仕事や勉強のときに、うしろで静かに流しておくのにぴったりです。再生したら、あとは自分のことに集中してください。\n\n毎週、新しい和の禅音楽を公開しています。よかったらチャンネル登録してください。\n\n#作業用BGM #zenmusic #japanesemusic"], "es": ["Música samurái para concentrarse", "Va bien de fondo para trabajar o estudiar. Ponla bajita y a lo tuyo.\n\nCada semana hay música zen japonesa nueva. Suscríbete si quieres escuchar la próxima.\n\n#musicaparaestudiar #zenmusic #japanesemusic"], "pt": ["Música samurai para foco", "Boa para deixar tocando enquanto você trabalha ou estuda. Coloque baixinho e siga com as suas coisas.\n\nToda semana tem música zen japonesa nova. Se inscreva para ouvir a próxima.\n\n#musicaparaestudar #zenmusic #japanesemusic"], "ko": ["집중할 때 듣는 사무라이 음악", "일하거나 공부할 때 잔잔하게 틀어 두기 좋습니다. 틀어 놓고 하던 일에 집중하세요.\n\n매주 새로운 일본 선 음악이 올라옵니다. 다음 음악도 듣고 싶다면 구독해 주세요.\n\n#집중음악 #zenmusic #japanesemusic"], "de": ["Samurai-Musik zum Lernen & Arbeiten", "Läuft gut im Hintergrund, wenn du arbeitest oder lernst. Leise anmachen und einfach loslegen.\n\nJede Woche gibt es hier neue japanische Zen-Musik. Abonniere den Kanal, wenn du die nächste hören möchtest.\n\n#Konzentrationsmusik #zenmusic #japanesemusic"], "fr": ["Musique samouraï pour se concentrer", "Parfait en fond pour travailler ou étudier. Mettez-la doucement et faites ce que vous avez à faire.\n\nIl y a de la nouvelle musique zen japonaise chaque semaine. Abonnez-vous si vous voulez entendre la prochaine.\n\n#musiquepouretudier #zenmusic #japanesemusic"], "ru": ["Самурайская музыка для работы и учёбы", "Хорошо звучит фоном, когда работаешь или учишься. Включите негромко и занимайтесь своим делом.\n\nКаждую неделю здесь выходит новая японская дзен-музыка. Подпишитесь, если хотите услышать следующую.\n\n#музыкадляработы #zenmusic #japanesemusic"], "id": ["Musik samurai untuk fokus", "Enak jadi latar saat bekerja atau belajar. Putar pelan saja, lalu lanjutkan kegiatanmu.\n\nSetiap minggu ada musik zen Jepang baru di sini. Subscribe kalau ingin mendengar yang berikutnya.\n\n#musikbelajar #zenmusic #japanesemusic"], "pl": ["Muzyka samurajska do nauki i pracy", "Dobrze brzmi w tle, gdy pracujesz albo się uczysz. Włącz cicho i rób swoje.\n\nCo tydzień pojawia się tu nowa japońska muzyka zen. Zasubskrybuj, jeśli chcesz usłyszeć następną.\n\n#muzykadonauki #zenmusic #japanesemusic"], "he": ["מוזיקת סמוראים לריכוז", "עובד טוב ברקע כשעובדים או לומדים. שימו בשקט ותעשו את שלכם.\n\nבכל שבוע עולה כאן מוזיקת זן יפנית חדשה. תירשמו לערוץ אם בא לכם לשמוע את הבאה.\n\n#מוזיקהלריכוז #zenmusic #japanesemusic"], "uk": ["Самурайська музика для роботи й навчання", "Добре звучить тлом, коли працюєш чи вчишся. Увімкніть тихенько й займайтеся своєю справою.\n\nЩотижня тут виходить нова японська дзен-музика. Підпишіться, якщо хочете почути наступну.\n\n#музикадляроботи #zenmusic #japanesemusic"]}, "sm": {"ja": ["侍の瞑想音楽", "楽な姿勢で座って、ただ聴いてください。瞑想やヨガのとき、忙しかった一日の終わりにもどうぞ。\n\n毎週、新しい和の禅音楽を公開しています。よかったらチャンネル登録してください。\n\n#瞑想音楽 #zenmusic #japanesemusic"], "es": ["Música samurái para meditar", "Siéntate cómodo y solo escucha. Sirve para meditar, para hacer yoga o para desconectar después de un día largo.\n\nCada semana hay música zen japonesa nueva. Suscríbete si quieres escuchar la próxima.\n\n#musicaparameditar #zenmusic #japanesemusic"], "pt": ["Música samurai para meditar", "Sente de um jeito confortável e só escute. Serve para meditar, fazer ioga ou desligar depois de um dia cheio.\n\nToda semana tem música zen japonesa nova. Se inscreva para ouvir a próxima.\n\n#musicaparameditar #zenmusic #japanesemusic"], "ko": ["사무라이 명상 음악", "편하게 앉아서 그냥 들어 보세요. 명상이나 요가를 할 때, 힘든 하루를 마친 뒤에도 좋습니다.\n\n매주 새로운 일본 선 음악이 올라옵니다. 다음 음악도 듣고 싶다면 구독해 주세요.\n\n#명상음악 #zenmusic #japanesemusic"], "de": ["Samurai-Musik zum Meditieren", "Setz dich bequem hin und hör einfach zu. Passt zum Meditieren, zum Yoga oder nach einem langen Tag.\n\nJede Woche gibt es hier neue japanische Zen-Musik. Abonniere den Kanal, wenn du die nächste hören möchtest.\n\n#Meditationsmusik #zenmusic #japanesemusic"], "fr": ["Musique samouraï pour méditer", "Installez-vous bien et écoutez, tout simplement. Pour méditer, faire du yoga ou souffler après une longue journée.\n\nIl y a de la nouvelle musique zen japonaise chaque semaine. Abonnez-vous si vous voulez entendre la prochaine.\n\n#musiquedemeditation #zenmusic #japanesemusic"], "ru": ["Самурайская музыка для медитации", "Сядьте поудобнее и просто слушайте. Подойдёт для медитации, йоги или чтобы выдохнуть после трудного дня.\n\nКаждую неделю здесь выходит новая японская дзен-музыка. Подпишитесь, если хотите услышать следующую.\n\n#музыкадлямедитации #zenmusic #japanesemusic"], "id": ["Musik samurai untuk meditasi", "Duduk yang nyaman dan dengarkan saja. Cocok untuk meditasi, yoga, atau melepas lelah setelah hari yang panjang.\n\nSetiap minggu ada musik zen Jepang baru di sini. Subscribe kalau ingin mendengar yang berikutnya.\n\n#musikmeditasi #zenmusic #japanesemusic"], "pl": ["Muzyka samurajska do medytacji", "Usiądź wygodnie i po prostu słuchaj. Do medytacji, jogi albo żeby odetchnąć po długim dniu.\n\nCo tydzień pojawia się tu nowa japońska muzyka zen. Zasubskrybuj, jeśli chcesz usłyszeć następną.\n\n#muzykadomedytacji #zenmusic #japanesemusic"], "he": ["מוזיקת סמוראים למדיטציה", "שבו בנוח ופשוט תקשיבו. מתאים למדיטציה, ליוגה או כדי להירגע אחרי יום ארוך.\n\nבכל שבוע עולה כאן מוזיקת זן יפנית חדשה. תירשמו לערוץ אם בא לכם לשמוע את הבאה.\n\n#מוזיקהלמדיטציה #zenmusic #japanesemusic"], "uk": ["Самурайська музика для медитації", "Сядьте зручніше й просто слухайте. Підійде для медитації, йоги або щоб видихнути після важкого дня.\n\nЩотижня тут виходить нова японська дзен-музика. Підпишіться, якщо хочете почути наступну.\n\n#музикадлямедитації #zenmusic #japanesemusic"]}, "rf": {"ja": ["雨の音 作業用・勉強用BGM", "仕事や勉強のときに、うしろで静かに流しておくのにぴったりです。再生したら、あとは自分のことに集中してください。\n\n毎週、新しい和の禅音楽を公開しています。よかったらチャンネル登録してください。\n\n#作業用BGM #zenmusic #japanesemusic"], "es": ["Lluvia para estudiar y trabajar", "Va bien de fondo para trabajar o estudiar. Ponla bajita y a lo tuyo.\n\nCada semana hay música zen japonesa nueva. Suscríbete si quieres escuchar la próxima.\n\n#musicaparaestudiar #zenmusic #japanesemusic"], "pt": ["Chuva para estudar e trabalhar", "Boa para deixar tocando enquanto você trabalha ou estuda. Coloque baixinho e siga com as suas coisas.\n\nToda semana tem música zen japonesa nova. Se inscreva para ouvir a próxima.\n\n#musicaparaestudar #zenmusic #japanesemusic"], "ko": ["공부할 때 듣는 빗소리", "일하거나 공부할 때 잔잔하게 틀어 두기 좋습니다. 틀어 놓고 하던 일에 집중하세요.\n\n매주 새로운 일본 선 음악이 올라옵니다. 다음 음악도 듣고 싶다면 구독해 주세요.\n\n#집중음악 #zenmusic #japanesemusic"], "de": ["Regen zum Lernen & Arbeiten", "Läuft gut im Hintergrund, wenn du arbeitest oder lernst. Leise anmachen und einfach loslegen.\n\nJede Woche gibt es hier neue japanische Zen-Musik. Abonniere den Kanal, wenn du die nächste hören möchtest.\n\n#Konzentrationsmusik #zenmusic #japanesemusic"], "fr": ["Pluie pour étudier et travailler", "Parfait en fond pour travailler ou étudier. Mettez-la doucement et faites ce que vous avez à faire.\n\nIl y a de la nouvelle musique zen japonaise chaque semaine. Abonnez-vous si vous voulez entendre la prochaine.\n\n#musiquepouretudier #zenmusic #japanesemusic"], "ru": ["Дождь для работы и учёбы", "Хорошо звучит фоном, когда работаешь или учишься. Включите негромко и занимайтесь своим делом.\n\nКаждую неделю здесь выходит новая японская дзен-музыка. Подпишитесь, если хотите услышать следующую.\n\n#музыкадляработы #zenmusic #japanesemusic"], "id": ["Suara hujan untuk belajar & bekerja", "Enak jadi latar saat bekerja atau belajar. Putar pelan saja, lalu lanjutkan kegiatanmu.\n\nSetiap minggu ada musik zen Jepang baru di sini. Subscribe kalau ingin mendengar yang berikutnya.\n\n#musikbelajar #zenmusic #japanesemusic"], "pl": ["Deszcz do nauki i pracy", "Dobrze brzmi w tle, gdy pracujesz albo się uczysz. Włącz cicho i rób swoje.\n\nCo tydzień pojawia się tu nowa japońska muzyka zen. Zasubskrybuj, jeśli chcesz usłyszeć następną.\n\n#muzykadonauki #zenmusic #japanesemusic"], "he": ["גשם ללימודים ולעבודה", "עובד טוב ברקע כשעובדים או לומדים. שימו בשקט ותעשו את שלכם.\n\nבכל שבוע עולה כאן מוזיקת זן יפנית חדשה. תירשמו לערוץ אם בא לכם לשמוע את הבאה.\n\n#מוזיקהלריכוז #zenmusic #japanesemusic"], "uk": ["Дощ для роботи й навчання", "Добре звучить тлом, коли працюєш чи вчишся. Увімкніть тихенько й займайтеся своєю справою.\n\nЩотижня тут виходить нова японська дзен-музика. Підпишіться, якщо хочете почути наступну.\n\n#музикадляроботи #zenmusic #japanesemusic"]}, "rs": {"ja": ["眠れる雨の音", "小さめの音で流して、布団に入ってください。途中で眠ってしまって大丈夫です。\n\n毎週、新しい和の禅音楽を公開しています。よかったらチャンネル登録してください。\n\n#睡眠用BGM #zenmusic #japanesemusic"], "es": ["Sonido de lluvia para dormir", "Ponla bajita y métete en la cama. No pasa nada si te duermes a la mitad.\n\nCada semana hay música zen japonesa nueva. Suscríbete si quieres escuchar la próxima.\n\n#musicaparadormir #zenmusic #japanesemusic"], "pt": ["Som de chuva para dormir", "Coloque baixinho e vá para a cama. Pode dormir no meio, não tem problema.\n\nToda semana tem música zen japonesa nova. Se inscreva para ouvir a próxima.\n\n#musicaparadormir #zenmusic #japanesemusic"], "ko": ["잠잘 때 듣는 빗소리", "소리를 작게 해 두고 편하게 누우세요. 듣다가 잠들어도 괜찮습니다.\n\n매주 새로운 일본 선 음악이 올라옵니다. 다음 음악도 듣고 싶다면 구독해 주세요.\n\n#수면음악 #zenmusic #japanesemusic"], "de": ["Regengeräusche zum Einschlafen", "Leise anmachen und ins Bett legen. Es macht gar nichts, wenn du mittendrin einschläfst.\n\nJede Woche gibt es hier neue japanische Zen-Musik. Abonniere den Kanal, wenn du die nächste hören möchtest.\n\n#Einschlafmusik #zenmusic #japanesemusic"], "fr": ["Bruit de pluie pour dormir", "Mettez-la tout doucement et allongez-vous. Ce n'est pas grave si vous vous endormez au milieu.\n\nIl y a de la nouvelle musique zen japonaise chaque semaine. Abonnez-vous si vous voulez entendre la prochaine.\n\n#musiquepourdormir #zenmusic #japanesemusic"], "ru": ["Шум дождя для сна", "Включите негромко и ложитесь. Если уснёте на середине, так и задумано.\n\nКаждую неделю здесь выходит новая японская дзен-музыка. Подпишитесь, если хотите услышать следующую.\n\n#музыкадлясна #zenmusic #japanesemusic"], "id": ["Suara hujan untuk tidur", "Putar pelan, lalu rebahan. Tidak apa-apa kalau tertidur di tengah jalan.\n\nSetiap minggu ada musik zen Jepang baru di sini. Subscribe kalau ingin mendengar yang berikutnya.\n\n#musiktidur #zenmusic #japanesemusic"], "pl": ["Odgłosy deszczu do snu", "Włącz cicho i połóż się. Nic nie szkodzi, jeśli zaśniesz w połowie.\n\nCo tydzień pojawia się tu nowa japońska muzyka zen. Zasubskrybuj, jeśli chcesz usłyszeć następną.\n\n#muzykadosnu #zenmusic #japanesemusic"], "he": ["צלילי גשם לשינה", "שימו בשקט ותיכנסו למיטה. אם נרדמתם באמצע, זה בסדר גמור.\n\nבכל שבוע עולה כאן מוזיקת זן יפנית חדשה. תירשמו לערוץ אם בא לכם לשמוע את הבאה.\n\n#מוזיקהלשינה #zenmusic #japanesemusic"], "uk": ["Шум дощу для сну", "Увімкніть тихенько й лягайте. Якщо заснете посередині, так і задумано.\n\nЩотижня тут виходить нова японська дзен-музика. Підпишіться, якщо хочете почути наступну.\n\n#музикадлясну #zenmusic #japanesemusic"]}, "wf": {"ja": ["作業用・勉強用BGM", "仕事や勉強のときに、うしろで静かに流しておくのにぴったりです。再生したら、あとは自分のことに集中してください。\n\n毎週、新しい和の禅音楽を公開しています。よかったらチャンネル登録してください。\n\n#作業用BGM #zenmusic #japanesemusic"], "es": ["Música para estudiar y programar", "Va bien de fondo para trabajar o estudiar. Ponla bajita y a lo tuyo.\n\nCada semana hay música zen japonesa nueva. Suscríbete si quieres escuchar la próxima.\n\n#musicaparaestudiar #zenmusic #japanesemusic"], "pt": ["Música para estudar e programar", "Boa para deixar tocando enquanto você trabalha ou estuda. Coloque baixinho e siga com as suas coisas.\n\nToda semana tem música zen japonesa nova. Se inscreva para ouvir a próxima.\n\n#musicaparaestudar #zenmusic #japanesemusic"], "ko": ["공부하고 코딩할 때 듣는 음악", "일하거나 공부할 때 잔잔하게 틀어 두기 좋습니다. 틀어 놓고 하던 일에 집중하세요.\n\n매주 새로운 일본 선 음악이 올라옵니다. 다음 음악도 듣고 싶다면 구독해 주세요.\n\n#집중음악 #zenmusic #japanesemusic"], "de": ["Musik zum Lernen & Programmieren", "Läuft gut im Hintergrund, wenn du arbeitest oder lernst. Leise anmachen und einfach loslegen.\n\nJede Woche gibt es hier neue japanische Zen-Musik. Abonniere den Kanal, wenn du die nächste hören möchtest.\n\n#Konzentrationsmusik #zenmusic #japanesemusic"], "fr": ["Musique pour étudier et coder", "Parfait en fond pour travailler ou étudier. Mettez-la doucement et faites ce que vous avez à faire.\n\nIl y a de la nouvelle musique zen japonaise chaque semaine. Abonnez-vous si vous voulez entendre la prochaine.\n\n#musiquepouretudier #zenmusic #japanesemusic"], "ru": ["Музыка для учёбы и программирования", "Хорошо звучит фоном, когда работаешь или учишься. Включите негромко и занимайтесь своим делом.\n\nКаждую неделю здесь выходит новая японская дзен-музыка. Подпишитесь, если хотите услышать следующую.\n\n#музыкадляработы #zenmusic #japanesemusic"], "id": ["Musik untuk belajar & coding", "Enak jadi latar saat bekerja atau belajar. Putar pelan saja, lalu lanjutkan kegiatanmu.\n\nSetiap minggu ada musik zen Jepang baru di sini. Subscribe kalau ingin mendengar yang berikutnya.\n\n#musikbelajar #zenmusic #japanesemusic"], "pl": ["Muzyka do nauki i programowania", "Dobrze brzmi w tle, gdy pracujesz albo się uczysz. Włącz cicho i rób swoje.\n\nCo tydzień pojawia się tu nowa japońska muzyka zen. Zasubskrybuj, jeśli chcesz usłyszeć następną.\n\n#muzykadonauki #zenmusic #japanesemusic"], "he": ["מוזיקה ללימודים ולתכנות", "עובד טוב ברקע כשעובדים או לומדים. שימו בשקט ותעשו את שלכם.\n\nבכל שבוע עולה כאן מוזיקת זן יפנית חדשה. תירשמו לערוץ אם בא לכם לשמוע את הבאה.\n\n#מוזיקהלריכוז #zenmusic #japanesemusic"], "uk": ["Музика для навчання й програмування", "Добре звучить тлом, коли працюєш чи вчишся. Увімкніть тихенько й займайтеся своєю справою.\n\nЩотижня тут виходить нова японська дзен-музика. Підпишіться, якщо хочете почути наступну.\n\n#музикадляроботи #zenmusic #japanesemusic"]}, "bs": {"ja": ["眠れる和の音楽 黒い画面", "最初の2分のあと、画面は真っ暗になります。 小さめの音で流して、布団に入ってください。途中で眠ってしまって大丈夫です。\n\n毎週、新しい和の禅音楽を公開しています。よかったらチャンネル登録してください。\n\n#睡眠用BGM #zenmusic #japanesemusic"], "es": ["Música japonesa para dormir, pantalla negra", "A los dos minutos la pantalla se queda en negro. Ponla bajita y métete en la cama. No pasa nada si te duermes a la mitad.\n\nCada semana hay música zen japonesa nueva. Suscríbete si quieres escuchar la próxima.\n\n#musicaparadormir #zenmusic #japanesemusic"], "pt": ["Música japonesa para dormir, tela preta", "Depois de dois minutos a tela fica preta. Coloque baixinho e vá para a cama. Pode dormir no meio, não tem problema.\n\nToda semana tem música zen japonesa nova. Se inscreva para ouvir a próxima.\n\n#musicaparadormir #zenmusic #japanesemusic"], "ko": ["잠잘 때 듣는 일본 음악, 검은 화면", "2분쯤 지나면 화면이 까맣게 꺼집니다. 소리를 작게 해 두고 편하게 누우세요. 듣다가 잠들어도 괜찮습니다.\n\n매주 새로운 일본 선 음악이 올라옵니다. 다음 음악도 듣고 싶다면 구독해 주세요.\n\n#수면음악 #zenmusic #japanesemusic"], "de": ["Japanische Einschlafmusik, schwarzer Bildschirm", "Nach zwei Minuten wird der Bildschirm schwarz. Leise anmachen und ins Bett legen. Es macht gar nichts, wenn du mittendrin einschläfst.\n\nJede Woche gibt es hier neue japanische Zen-Musik. Abonniere den Kanal, wenn du die nächste hören möchtest.\n\n#Einschlafmusik #zenmusic #japanesemusic"], "fr": ["Musique japonaise pour dormir, écran noir", "Au bout de deux minutes, l'écran devient noir. Mettez-la tout doucement et allongez-vous. Ce n'est pas grave si vous vous endormez au milieu.\n\nIl y a de la nouvelle musique zen japonaise chaque semaine. Abonnez-vous si vous voulez entendre la prochaine.\n\n#musiquepourdormir #zenmusic #japanesemusic"], "ru": ["Японская музыка для сна, чёрный экран", "Через две минуты экран гаснет. Включите негромко и ложитесь. Если уснёте на середине, так и задумано.\n\nКаждую неделю здесь выходит новая японская дзен-музыка. Подпишитесь, если хотите услышать следующую.\n\n#музыкадлясна #zenmusic #japanesemusic"], "id": ["Musik tidur Jepang, layar hitam", "Setelah dua menit layar menjadi hitam. Putar pelan, lalu rebahan. Tidak apa-apa kalau tertidur di tengah jalan.\n\nSetiap minggu ada musik zen Jepang baru di sini. Subscribe kalau ingin mendengar yang berikutnya.\n\n#musiktidur #zenmusic #japanesemusic"], "pl": ["Japońska muzyka do snu, czarny ekran", "Po dwóch minutach ekran robi się czarny. Włącz cicho i połóż się. Nic nie szkodzi, jeśli zaśniesz w połowie.\n\nCo tydzień pojawia się tu nowa japońska muzyka zen. Zasubskrybuj, jeśli chcesz usłyszeć następną.\n\n#muzykadosnu #zenmusic #japanesemusic"], "he": ["מוזיקה יפנית לשינה, מסך שחור", "אחרי שתי דקות המסך נהיה שחור. שימו בשקט ותיכנסו למיטה. אם נרדמתם באמצע, זה בסדר גמור.\n\nבכל שבוע עולה כאן מוזיקת זן יפנית חדשה. תירשמו לערוץ אם בא לכם לשמוע את הבאה.\n\n#מוזיקהלשינה #zenmusic #japanesemusic"], "uk": ["Японська музика для сну, чорний екран", "Через дві хвилини екран гасне. Увімкніть тихенько й лягайте. Якщо заснете посередині, так і задумано.\n\nЩотижня тут виходить нова японська дзен-музика. Підпишіться, якщо хочете почути наступну.\n\n#музикадлясну #zenmusic #japanesemusic"]}, "hs": {"ja": ["{} Hz 眠れる音楽", "小さめの音で流して、布団に入ってください。途中で眠ってしまって大丈夫です。\n\n毎週、新しい和の禅音楽を公開しています。よかったらチャンネル登録してください。\n\n#睡眠用BGM #zenmusic #japanesemusic"], "es": ["Música {} Hz para dormir", "Ponla bajita y métete en la cama. No pasa nada si te duermes a la mitad.\n\nCada semana hay música zen japonesa nueva. Suscríbete si quieres escuchar la próxima.\n\n#musicaparadormir #zenmusic #japanesemusic"], "pt": ["Música {} Hz para dormir", "Coloque baixinho e vá para a cama. Pode dormir no meio, não tem problema.\n\nToda semana tem música zen japonesa nova. Se inscreva para ouvir a próxima.\n\n#musicaparadormir #zenmusic #japanesemusic"], "ko": ["잠잘 때 듣는 {}Hz 음악", "소리를 작게 해 두고 편하게 누우세요. 듣다가 잠들어도 괜찮습니다.\n\n매주 새로운 일본 선 음악이 올라옵니다. 다음 음악도 듣고 싶다면 구독해 주세요.\n\n#수면음악 #zenmusic #japanesemusic"], "de": ["{}-Hz-Musik zum Einschlafen", "Leise anmachen und ins Bett legen. Es macht gar nichts, wenn du mittendrin einschläfst.\n\nJede Woche gibt es hier neue japanische Zen-Musik. Abonniere den Kanal, wenn du die nächste hören möchtest.\n\n#Einschlafmusik #zenmusic #japanesemusic"], "fr": ["Musique {} Hz pour dormir", "Mettez-la tout doucement et allongez-vous. Ce n'est pas grave si vous vous endormez au milieu.\n\nIl y a de la nouvelle musique zen japonaise chaque semaine. Abonnez-vous si vous voulez entendre la prochaine.\n\n#musiquepourdormir #zenmusic #japanesemusic"], "ru": ["Музыка {} Гц для сна", "Включите негромко и ложитесь. Если уснёте на середине, так и задумано.\n\nКаждую неделю здесь выходит новая японская дзен-музыка. Подпишитесь, если хотите услышать следующую.\n\n#музыкадлясна #zenmusic #japanesemusic"], "id": ["Musik {} Hz untuk tidur", "Putar pelan, lalu rebahan. Tidak apa-apa kalau tertidur di tengah jalan.\n\nSetiap minggu ada musik zen Jepang baru di sini. Subscribe kalau ingin mendengar yang berikutnya.\n\n#musiktidur #zenmusic #japanesemusic"], "pl": ["Muzyka {} Hz do snu", "Włącz cicho i połóż się. Nic nie szkodzi, jeśli zaśniesz w połowie.\n\nCo tydzień pojawia się tu nowa japońska muzyka zen. Zasubskrybuj, jeśli chcesz usłyszeć następną.\n\n#muzykadosnu #zenmusic #japanesemusic"], "he": ["מוזיקה {} הרץ לשינה", "שימו בשקט ותיכנסו למיטה. אם נרדמתם באמצע, זה בסדר גמור.\n\nבכל שבוע עולה כאן מוזיקת זן יפנית חדשה. תירשמו לערוץ אם בא לכם לשמוע את הבאה.\n\n#מוזיקהלשינה #zenmusic #japanesemusic"], "uk": ["Музика {} Гц для сну", "Увімкніть тихенько й лягайте. Якщо заснете посередині, так і задумано.\n\nЩотижня тут виходить нова японська дзен-музика. Підпишіться, якщо хочете почути наступну.\n\n#музикадлясну #zenmusic #japanesemusic"]}, "hr": {"ja": ["{} Hz 心が落ち着く音楽", "楽な姿勢で座って、ただ聴いてください。瞑想やヨガのとき、忙しかった一日の終わりにもどうぞ。\n\n毎週、新しい和の禅音楽を公開しています。よかったらチャンネル登録してください。\n\n#瞑想音楽 #zenmusic #japanesemusic"], "es": ["Música {} Hz para relajarse", "Siéntate cómodo y solo escucha. Sirve para meditar, para hacer yoga o para desconectar después de un día largo.\n\nCada semana hay música zen japonesa nueva. Suscríbete si quieres escuchar la próxima.\n\n#musicaparameditar #zenmusic #japanesemusic"], "pt": ["Música {} Hz para relaxar", "Sente de um jeito confortável e só escute. Serve para meditar, fazer ioga ou desligar depois de um dia cheio.\n\nToda semana tem música zen japonesa nova. Se inscreva para ouvir a próxima.\n\n#musicaparameditar #zenmusic #japanesemusic"], "ko": ["마음이 편안해지는 {}Hz 음악", "편하게 앉아서 그냥 들어 보세요. 명상이나 요가를 할 때, 힘든 하루를 마친 뒤에도 좋습니다.\n\n매주 새로운 일본 선 음악이 올라옵니다. 다음 음악도 듣고 싶다면 구독해 주세요.\n\n#명상음악 #zenmusic #japanesemusic"], "de": ["{}-Hz-Musik zum Entspannen", "Setz dich bequem hin und hör einfach zu. Passt zum Meditieren, zum Yoga oder nach einem langen Tag.\n\nJede Woche gibt es hier neue japanische Zen-Musik. Abonniere den Kanal, wenn du die nächste hören möchtest.\n\n#Meditationsmusik #zenmusic #japanesemusic"], "fr": ["Musique {} Hz pour se détendre", "Installez-vous bien et écoutez, tout simplement. Pour méditer, faire du yoga ou souffler après une longue journée.\n\nIl y a de la nouvelle musique zen japonaise chaque semaine. Abonnez-vous si vous voulez entendre la prochaine.\n\n#musiquedemeditation #zenmusic #japanesemusic"], "ru": ["Музыка {} Гц для отдыха", "Сядьте поудобнее и просто слушайте. Подойдёт для медитации, йоги или чтобы выдохнуть после трудного дня.\n\nКаждую неделю здесь выходит новая японская дзен-музыка. Подпишитесь, если хотите услышать следующую.\n\n#музыкадлямедитации #zenmusic #japanesemusic"], "id": ["Musik {} Hz untuk bersantai", "Duduk yang nyaman dan dengarkan saja. Cocok untuk meditasi, yoga, atau melepas lelah setelah hari yang panjang.\n\nSetiap minggu ada musik zen Jepang baru di sini. Subscribe kalau ingin mendengar yang berikutnya.\n\n#musikmeditasi #zenmusic #japanesemusic"], "pl": ["Muzyka {} Hz na odpoczynek", "Usiądź wygodnie i po prostu słuchaj. Do medytacji, jogi albo żeby odetchnąć po długim dniu.\n\nCo tydzień pojawia się tu nowa japońska muzyka zen. Zasubskrybuj, jeśli chcesz usłyszeć następną.\n\n#muzykadomedytacji #zenmusic #japanesemusic"], "he": ["מוזיקה {} הרץ למנוחה", "שבו בנוח ופשוט תקשיבו. מתאים למדיטציה, ליוגה או כדי להירגע אחרי יום ארוך.\n\nבכל שבוע עולה כאן מוזיקת זן יפנית חדשה. תירשמו לערוץ אם בא לכם לשמוע את הבאה.\n\n#מוזיקהלמדיטציה #zenmusic #japanesemusic"], "uk": ["Музика {} Гц для відпочинку", "Сядьте зручніше й просто слухайте. Підійде для медитації, йоги або щоб видихнути після важкого дня.\n\nЩотижня тут виходить нова японська дзен-музика. Підпишіться, якщо хочете почути наступну.\n\n#музикадлямедитації #zenmusic #japanesemusic"]}, "hm": {"ja": ["{} Hz 瞑想音楽", "楽な姿勢で座って、ただ聴いてください。瞑想やヨガのとき、忙しかった一日の終わりにもどうぞ。\n\n毎週、新しい和の禅音楽を公開しています。よかったらチャンネル登録してください。\n\n#瞑想音楽 #zenmusic #japanesemusic"], "es": ["Música {} Hz para meditar", "Siéntate cómodo y solo escucha. Sirve para meditar, para hacer yoga o para desconectar después de un día largo.\n\nCada semana hay música zen japonesa nueva. Suscríbete si quieres escuchar la próxima.\n\n#musicaparameditar #zenmusic #japanesemusic"], "pt": ["Música {} Hz para meditar", "Sente de um jeito confortável e só escute. Serve para meditar, fazer ioga ou desligar depois de um dia cheio.\n\nToda semana tem música zen japonesa nova. Se inscreva para ouvir a próxima.\n\n#musicaparameditar #zenmusic #japanesemusic"], "ko": ["{}Hz 명상 음악", "편하게 앉아서 그냥 들어 보세요. 명상이나 요가를 할 때, 힘든 하루를 마친 뒤에도 좋습니다.\n\n매주 새로운 일본 선 음악이 올라옵니다. 다음 음악도 듣고 싶다면 구독해 주세요.\n\n#명상음악 #zenmusic #japanesemusic"], "de": ["{}-Hz-Musik zum Meditieren", "Setz dich bequem hin und hör einfach zu. Passt zum Meditieren, zum Yoga oder nach einem langen Tag.\n\nJede Woche gibt es hier neue japanische Zen-Musik. Abonniere den Kanal, wenn du die nächste hören möchtest.\n\n#Meditationsmusik #zenmusic #japanesemusic"], "fr": ["Musique {} Hz pour méditer", "Installez-vous bien et écoutez, tout simplement. Pour méditer, faire du yoga ou souffler après une longue journée.\n\nIl y a de la nouvelle musique zen japonaise chaque semaine. Abonnez-vous si vous voulez entendre la prochaine.\n\n#musiquedemeditation #zenmusic #japanesemusic"], "ru": ["Музыка {} Гц для медитации", "Сядьте поудобнее и просто слушайте. Подойдёт для медитации, йоги или чтобы выдохнуть после трудного дня.\n\nКаждую неделю здесь выходит новая японская дзен-музыка. Подпишитесь, если хотите услышать следующую.\n\n#музыкадлямедитации #zenmusic #japanesemusic"], "id": ["Musik {} Hz untuk meditasi", "Duduk yang nyaman dan dengarkan saja. Cocok untuk meditasi, yoga, atau melepas lelah setelah hari yang panjang.\n\nSetiap minggu ada musik zen Jepang baru di sini. Subscribe kalau ingin mendengar yang berikutnya.\n\n#musikmeditasi #zenmusic #japanesemusic"], "pl": ["Muzyka {} Hz do medytacji", "Usiądź wygodnie i po prostu słuchaj. Do medytacji, jogi albo żeby odetchnąć po długim dniu.\n\nCo tydzień pojawia się tu nowa japońska muzyka zen. Zasubskrybuj, jeśli chcesz usłyszeć następną.\n\n#muzykadomedytacji #zenmusic #japanesemusic"], "he": ["מוזיקה {} הרץ למדיטציה", "שבו בנוח ופשוט תקשיבו. מתאים למדיטציה, ליוגה או כדי להירגע אחרי יום ארוך.\n\nבכל שבוע עולה כאן מוזיקת זן יפנית חדשה. תירשמו לערוץ אם בא לכם לשמוע את הבאה.\n\n#מוזיקהלמדיטציה #zenmusic #japanesemusic"], "uk": ["Музика {} Гц для медитації", "Сядьте зручніше й просто слухайте. Підійде для медитації, йоги або щоб видихнути після важкого дня.\n\nЩотижня тут виходить нова японська дзен-музика. Підпишіться, якщо хочете почути наступну.\n\n#музикадлямедитації #zenmusic #japanesemusic"]}};
var OLD = {
"8t8QiNw4rEg": ["zf", "GAMAN", "我慢", {"ja": "辛いときに耐える静かな強さ", "es": "Paciencia y fuerza interior", "pt": "Paciência e força interior", "ko": "묵묵히 버티는 힘", "de": "Geduld und innere Stärke", "fr": "Patience et force intérieure", "ru": "Терпение и внутренняя сила", "id": "Kesabaran dan kekuatan batin", "pl": "Cierpliwość i wewnętrzna siła", "he": "סבלנות וכוח פנימי", "uk": "Терпіння і внутрішня сила"}],
"5DgN_T5TaLs": ["zr", "KIRI", "霧", {"ja": "朝霧と竹笛の音", "es": "Flauta de bambú en la niebla de la mañana", "pt": "Flauta de bambu na névoa da manhã", "ko": "아침 안개 속 대나무 피리", "de": "Bambusflöte im Morgennebel", "fr": "Une flûte de bambou dans la brume du matin", "ru": "Бамбуковая флейта в утреннем тумане", "id": "Seruling bambu di kabut pagi", "pl": "Bambusowy flet w porannej mgle", "he": "חליל במבוק בערפל של הבוקר", "uk": "Бамбукова флейта в ранковому тумані"}],
"nnrqkIsmVjs": ["zr", "NAGOMI", "和み", {"ja": "家にいるような安らぎ", "es": "Como estar en casa", "pt": "Como estar em casa", "ko": "집에 있는 듯한 편안함", "de": "Ein Gefühl wie zu Hause", "fr": "Comme à la maison", "ru": "Тепло и покой, как дома", "id": "Hangat dan tenang seperti di rumah", "pl": "Ciepło i spokój jak w domu", "he": "שקט וחום כמו בבית", "uk": "Тепло і спокій, як удома"}],
"YE8jEtZMoxA": ["zr", "WABI-SABI", "侘寂", {"ja": "不完全なものの美しさ", "es": "La belleza de lo imperfecto", "pt": "A beleza do imperfeito", "ko": "완벽하지 않아서 아름다운 것", "de": "Die Schönheit des Unvollkommenen", "fr": "La beauté de l'imparfait", "ru": "Красота несовершенного", "id": "Indahnya yang tidak sempurna", "pl": "Piękno tego, co niedoskonałe", "he": "היופי שבלא מושלם", "uk": "Краса недосконалого"}],
"mG57SVU4kgo": ["zm", "SATORI", "悟り", {"ja": "山の息づかい", "es": "La respiración de la montaña", "pt": "A respiração da montanha", "ko": "산의 숨결", "de": "Der Atem des Berges", "fr": "Le souffle de la montagne", "ru": "Дыхание горы", "id": "Napas gunung", "pl": "Oddech góry", "he": "הנשימה של ההר", "uk": "Дихання гори"}],
"uJjutWmnImc": ["hm", "852", "", {"ja": "心の声に耳をすます", "es": "Escucha tu intuición", "pt": "Escute sua intuição", "ko": "내 마음의 소리 듣기", "de": "Auf die innere Stimme hören", "fr": "Écouter son intuition", "ru": "Прислушаться к себе", "id": "Mendengarkan kata hati", "pl": "Wsłuchaj się w siebie", "he": "להקשיב לעצמך", "uk": "Прислухатися до себе"}],
"uzQvbpJnbtg": ["zf", "IKIGAI", "生き甲斐", {"ja": "朝、起きる理由", "es": "Una razón para levantarse por la mañana", "pt": "Um motivo para levantar de manhã", "ko": "아침에 일어나는 이유", "de": "Wofür man morgens aufsteht", "fr": "Une raison de se lever le matin", "ru": "То, ради чего встаёшь по утрам", "id": "Alasan untuk bangun pagi", "pl": "To, dla czego wstajesz rano", "he": "הסיבה לקום בבוקר", "uk": "Те, заради чого встаєш уранці"}],
"WxqidZzyv4M": ["sf", "TAKA", "鷹", {"ja": "鷹の静かなまなざし", "es": "La mirada tranquila del halcón", "pt": "O olhar calmo do falcão", "ko": "매의 고요한 눈빛", "de": "Der ruhige Blick des Falken", "fr": "Le regard calme du faucon", "ru": "Спокойный взгляд ястреба", "id": "Tatapan tenang sang elang", "pl": "Spokojne spojrzenie jastrzębia", "he": "המבט השקט של הנץ", "uk": "Спокійний погляд яструба"}],
"ujYOkplvF-k": ["sf", "OKAMI", "狼", {"ja": "狼と静かな夜", "es": "El lobo y la calma de la noche", "pt": "O lobo e a calma da noite", "ko": "늑대와 고요한 밤", "de": "Der Wolf und die stille Nacht", "fr": "Le loup et le calme de la nuit", "ru": "Волк и ночная тишина", "id": "Serigala dan malam yang sunyi", "pl": "Wilk i cisza nocy", "he": "הזאב והשקט של הלילה", "uk": "Вовк і нічна тиша"}],
"ettv02P8u0U": ["zr", "ICHIGO ICHIE", "一期一会", {"ja": "この瞬間は一度きり", "es": "Este momento no se repite", "pt": "Este momento não se repete", "ko": "다시 오지 않을 이 순간", "de": "Dieser Moment kommt nur einmal", "fr": "Ce moment n'arrive qu'une fois", "ru": "Этот миг бывает только раз", "id": "Momen ini hanya datang sekali", "pl": "Ta chwila zdarza się tylko raz", "he": "הרגע הזה קורה רק פעם אחת", "uk": "Ця мить буває лише раз"}],
"8KvXRGCmucc": ["zr", "KOKORO", "心", {"ja": "心を休める場所", "es": "Un lugar tranquilo para el corazón", "pt": "Um lugar calmo para o coração", "ko": "마음이 쉬어 가는 곳", "de": "Ein ruhiger Ort fürs Herz", "fr": "Un endroit calme pour le cœur", "ru": "Тихое место, где отдыхает сердце", "id": "Tempat tenang untuk hati", "pl": "Spokojne miejsce dla serca", "he": "מקום שקט ללב", "uk": "Тихе місце, де відпочиває серце"}],
"kLP3c5VMEb0": ["sf", "YUKI", "雪", {"ja": "外は吹雪", "es": "Afuera hay tormenta de nieve", "pt": "Lá fora, uma tempestade de neve", "ko": "창밖에는 눈보라", "de": "Draußen tobt ein Schneesturm", "fr": "Dehors, la tempête de neige", "ru": "За окном метель", "id": "Badai salju di luar sana", "pl": "Za oknem zamieć", "he": "בחוץ סופת שלג", "uk": "За вікном хуртовина"}],
"09s6xEuu3dQ": ["sf", "MICHI", "道", {"ja": "長い道のり", "es": "El largo camino", "pt": "O longo caminho", "ko": "먼 길", "de": "Der lange Weg", "fr": "Le long chemin", "ru": "Долгий путь", "id": "Jalan yang panjang", "pl": "Długa droga", "he": "הדרך הארוכה", "uk": "Довгий шлях"}],
"rkdYDrXNOSY": ["zf", "ZANSHIN", "残心", {"ja": "最後まで心を切らさない", "es": "Atento hasta el final", "pt": "Atento até o fim", "ko": "끝까지 놓지 않는 마음", "de": "Aufmerksam bis zum Schluss", "fr": "Attentif jusqu'au bout", "ru": "Внимание до самого конца", "id": "Tetap fokus sampai akhir", "pl": "Uważność do samego końca", "he": "קשוב עד הסוף", "uk": "Увага до самого кінця"}],
"zbtuZPssE0g": ["sf", "TSURU", "鶴", {"pl": "Żurawie na zimowej rzece", "he": "עגורים על נהר בחורף", "uk": "Журавлі на зимовій річці"}],
"aUujtRQZGaw": ["rf", "", "", {"ja": "東京の夜の雨", "es": "Noche de lluvia en Tokio", "pt": "Noite de chuva em Tóquio", "ko": "도쿄의 비 오는 밤", "de": "Regennacht in Tokio", "fr": "Nuit de pluie à Tokyo", "ru": "Дождливая ночь в Токио", "id": "Malam hujan di Tokyo", "pl": "Deszczowa noc w Tokio", "he": "לילה גשום בטוקיו", "uk": "Дощова ніч у Токіо"}],
"SwRNFkhkulA": ["sf", "INU", "犬", {"pl": "Przez śnieg z psem akita", "he": "בשלג עם כלב אקיטה", "uk": "Крізь сніг із собакою акіта"}],
"CWhus0UqoME": ["zf", "BENZAITEN", "弁財天", {"ja": "水の女神", "es": "La diosa del agua", "pt": "A deusa da água", "ko": "물의 여신", "de": "Die Göttin des Wassers", "fr": "La déesse de l'eau", "ru": "Богиня воды", "id": "Dewi air", "pl": "Bogini wody", "he": "אלת המים", "uk": "Богиня води"}],
"Y8XNe-8BfkQ": ["zs", "SEIRYU", "青龍", {"ja": "東の青い龍", "es": "El dragón azul del este", "pt": "O dragão azul do leste", "ko": "동쪽의 푸른 용", "de": "Der blaue Drache des Ostens", "fr": "Le dragon bleu de l'est", "ru": "Синий дракон востока", "id": "Naga biru dari timur", "pl": "Błękitny smok wschodu", "he": "הדרקון הכחול של המזרח", "uk": "Синій дракон сходу"}],
"CEZEXRsYEeA": ["zr", "SHAKUHACHI", "尺八", {"ja": "考えごとが止まらないときに", "es": "Para cuando no paras de pensar", "pt": "Para quando a cabeça não para", "ko": "생각이 멈추지 않을 때", "de": "Wenn der Kopf nicht zur Ruhe kommt", "fr": "Quand la tête ne s'arrête pas", "ru": "Когда мысли не дают покоя", "id": "Saat pikiran tidak bisa berhenti", "pl": "Gdy myśli nie dają spokoju", "he": "כשהראש לא נרגע", "uk": "Коли думки не дають спокою"}],
"zH_eo09q7EA": ["sf", "SHOGUN", "将軍", {"ja": "静かな力", "es": "Fuerza tranquila", "pt": "Força tranquila", "ko": "고요한 힘", "de": "Ruhige Kraft", "fr": "La force tranquille", "ru": "Спокойная сила", "id": "Kekuatan yang tenang", "pl": "Spokojna siła", "he": "כוח שקט", "uk": "Спокійна сила"}],
"3gEs15njujE": ["zf", "KARYU", "火龍", {"ja": "胸の中の火", "es": "El fuego que llevas dentro", "pt": "O fogo que você tem por dentro", "ko": "가슴속의 불", "de": "Das Feuer in dir", "fr": "Le feu en soi", "ru": "Огонь внутри тебя", "id": "Api di dalam dirimu", "pl": "Ogień, który masz w sobie", "he": "האש שבתוכך", "uk": "Вогонь усередині тебе"}],
"esV2qbkdG1c": ["sf", "KITSUNE", "狐", {"uk": "Прогулянка з лисицею"}],
"30KJI5VZm9E": ["zr", "MIZU", "水", {"ja": "庭の石とゆっくり流れる水", "es": "Piedra y agua en un jardín japonés", "pt": "Pedra e água num jardim japonês", "ko": "일본 정원의 돌과 물", "de": "Stein und Wasser im japanischen Garten", "fr": "Pierre et eau dans un jardin japonais", "ru": "Камень и вода в японском саду", "id": "Batu dan air di taman Jepang", "pl": "Kamień i woda w japońskim ogrodzie", "he": "אבן ומים בגן יפני", "uk": "Камінь і вода в японському саду"}],
"Rn_1SL9ahp4": ["zf", "SHOSHIN", "初心", {"ja": "はじめての日の気持ちで", "es": "Como si fuera el primer día", "pt": "Como se fosse o primeiro dia", "ko": "처음 시작하던 마음으로", "de": "Wie am ersten Tag", "fr": "Comme au premier jour", "ru": "Как в первый день", "id": "Seperti hari pertama", "pl": "Jak pierwszego dnia", "he": "כמו ביום הראשון", "uk": "Як першого дня"}],
"GyGWArlZ6ow": ["zs", "UNRYU", "雲龍", {"ja": "雲の中の龍", "es": "El dragón entre las nubes", "pt": "O dragão entre as nuvens", "ko": "구름 속의 용", "de": "Der Drache in den Wolken", "fr": "Le dragon dans les nuages", "ru": "Дракон в облаках", "id": "Naga di balik awan", "pl": "Smok w chmurach", "he": "הדרקון שבעננים", "uk": "Дракон у хмарах"}],
"pxjc2GIyvBY": ["sf", "BUSHIDO", "武士道", {"ja": "静かに自分を律する", "es": "Disciplina sin ruido", "pt": "Disciplina em silêncio", "ko": "조용한 절제", "de": "Stille Disziplin", "fr": "Une discipline tranquille", "ru": "Тихая дисциплина", "id": "Disiplin dalam diam", "pl": "Cicha dyscyplina", "he": "משמעת שקטה", "uk": "Тиха дисципліна"}],
"Sa3lkcmeUBk": ["zr", "KINTSUGI", "金継ぎ", {"ja": "割れたところに金を", "es": "Oro donde se rompió", "pt": "Ouro onde quebrou", "ko": "깨진 자리에 금을", "de": "Gold, wo es zerbrochen war", "fr": "De l'or là où c'était cassé", "ru": "Золото там, где было разбито", "id": "Emas di tempat yang pernah pecah", "pl": "Złoto tam, gdzie pękło", "he": "זהב במקום שנשבר", "uk": "Золото там, де було розбито"}],
"44PHVTwg4Vk": ["zs", "SUIRYU", "水龍", {"ja": "滝に眠る水の龍", "es": "El dragón del agua", "pt": "O dragão da água", "ko": "물의 용", "de": "Der Wasserdrache", "fr": "Le dragon de l'eau", "ru": "Водяной дракон", "id": "Naga air", "pl": "Wodny smok", "he": "דרקון המים", "uk": "Водяний дракон"}],
"po4jmYdX2_w": ["hr", "528", "", {"ja": "考えすぎてしまう日に", "es": "Para los días en que piensas demasiado", "pt": "Para os dias em que você pensa demais", "ko": "생각이 너무 많은 날에", "de": "Für Tage, an denen du zu viel grübelst", "fr": "Pour les jours où l'on pense trop", "ru": "Для дней, когда мыслей слишком много", "id": "Untuk hari saat pikiran terlalu penuh", "pl": "Na dni, gdy myśli jest za dużo", "he": "לימים שיש בהם יותר מדי מחשבות", "uk": "Для днів, коли думок забагато"}],
"-N1ayPselW8": ["sm", "KUMA", "熊", {"ja": "熊の歩く森", "es": "El bosque donde camina el oso", "pt": "A floresta por onde anda o urso", "ko": "곰이 걷는 숲", "de": "Im Wald des Bären", "fr": "La forêt où marche l'ours", "ru": "Лес, по которому идёт медведь", "id": "Hutan tempat beruang berjalan", "pl": "Las, przez który idzie niedźwiedź", "he": "היער שבו הולך הדוב", "uk": "Ліс, яким іде ведмідь"}],
"_fDIyyxtpWQ": ["sm", "KATANA", "刀", {"ja": "剣と禅はひとつ", "es": "La espada y el zen son uno", "pt": "A espada e o zen são um só", "ko": "검과 선은 하나", "de": "Schwert und Zen sind eins", "fr": "Le sabre et le zen ne font qu'un", "ru": "Меч и дзен едины", "id": "Pedang dan zen adalah satu", "pl": "Miecz i zen to jedno", "he": "החרב והזן הם אחד", "uk": "Меч і дзен єдині"}],
"_odcC0KapJw": ["zs", "TSUKUYOMI", "月読", {"ja": "何も尋ねない夜", "es": "Una noche que no pregunta nada", "pt": "Uma noite que não pergunta nada", "ko": "아무것도 묻지 않는 밤", "de": "Eine Nacht, die nichts fragt", "fr": "Une nuit qui ne demande rien", "ru": "Ночь, которая ни о чём не спрашивает", "id": "Malam yang tidak bertanya apa-apa", "pl": "Noc, która o nic nie pyta", "he": "לילה שלא שואל כלום", "uk": "Ніч, яка ні про що не питає"}],
"X4-wXrf2tD8": ["zm", "ENSO", "円相", {"ja": "ひと息で描く円", "es": "Un círculo en una sola respiración", "pt": "Um círculo em uma só respiração", "ko": "한 호흡에 그린 원", "de": "Ein Kreis in einem Atemzug", "fr": "Un cercle en un seul souffle", "ru": "Круг на одном дыхании", "id": "Satu lingkaran dalam satu napas", "pl": "Krąg na jednym oddechu", "he": "עיגול בנשימה אחת", "uk": "Коло на одному подиху"}],
"-G-4BTCyoK4": ["zm", "", "", {"ja": "いにしえの日本", "es": "El Japón antiguo", "pt": "O Japão antigo", "ko": "옛 일본의 고요", "de": "Das alte Japan", "fr": "Le Japon d'autrefois", "ru": "Старая Япония", "id": "Jepang zaman dulu", "pl": "Dawna Japonia", "he": "יפן של פעם", "uk": "Давня Японія"}],
"wJb3Wywxhns": ["zr", "FUJIN", "風神", {"ja": "風にまかせて手放す", "es": "Que se lo lleve el viento", "pt": "Deixe o vento levar", "ko": "바람에 실어 보내기", "de": "Lass es den Wind forttragen", "fr": "Laisser le vent l'emporter", "ru": "Пусть унесёт ветер", "id": "Biarkan angin membawanya pergi", "pl": "Niech zabierze to wiatr", "he": "שהרוח תיקח את זה", "uk": "Хай забере вітер"}],
"2wnhymtzUAA": ["hr", "528", "", {"ja": "ゆっくり休む時間", "es": "Un rato para descansar de verdad", "pt": "Um tempo para descansar de verdade", "ko": "제대로 쉬는 시간", "de": "Zeit, richtig auszuruhen", "fr": "Le temps de bien se reposer", "ru": "Время как следует отдохнуть", "id": "Waktu untuk benar-benar istirahat", "pl": "Czas, żeby porządnie odpocząć", "he": "זמן לנוח באמת", "uk": "Час як слід відпочити"}],
"lP3zSErfCuw": ["sf", "UMA", "馬", {"uk": "Чорний кінь у тумані"}],
"e6UqLAHdVzE": ["zr", "KANNON", "観音", {"ja": "やさしさと静けさ", "es": "Bondad y silencio", "pt": "Bondade e silêncio", "ko": "자비와 고요", "de": "Güte und Stille", "fr": "Douceur et silence", "ru": "Милосердие и тишина", "id": "Kebaikan hati dan keheningan", "pl": "Dobroć i cisza", "he": "חמלה ושקט", "uk": "Милосердя і тиша"}],
"Ba9AMBpvc_A": ["zs", "", "", {"ja": "庭で眠る夜", "es": "Dormir en un jardín japonés", "pt": "Dormir num jardim japonês", "ko": "정원에서 잠드는 밤", "de": "Einschlafen im japanischen Garten", "fr": "S'endormir dans un jardin japonais", "ru": "Уснуть в японском саду", "id": "Tertidur di taman Jepang", "pl": "Zasnąć w japońskim ogrodzie", "he": "להירדם בגן יפני", "uk": "Заснути в японському саду"}],
"AC-zpqmwols": ["zm", "MUGA", "無我", {"ja": "自分を忘れる静けさ", "es": "El silencio en que te olvidas de ti", "pt": "O silêncio em que você se esquece de si", "ko": "나를 잊는 고요", "de": "Stille, in der man sich selbst vergisst", "fr": "Le silence où l'on s'oublie", "ru": "Тишина, в которой забываешь о себе", "id": "Hening sampai lupa diri sendiri", "pl": "Cisza, w której zapominasz o sobie", "he": "שקט שבו שוכחים את עצמך", "uk": "Тиша, у якій забуваєш про себе"}],
"fem64VDGWqI": ["zr", "AMATERASU", "天照", {"ja": "静かな朝、日の光が戻る", "es": "Una mañana tranquila y vuelve el sol", "pt": "Uma manhã calma e o sol de volta", "ko": "고요한 아침, 돌아온 햇살", "de": "Ein stiller Morgen, die Sonne kommt zurück", "fr": "Un matin calme, le soleil revient", "ru": "Тихое утро, возвращается солнце", "id": "Pagi yang tenang, matahari kembali", "pl": "Cichy poranek, wraca słońce", "he": "בוקר שקט והשמש חוזרת", "uk": "Тихий ранок, повертається сонце"}],
"4Ma4VDkc4AE": ["zs", "GARYU", "臥龍", {"ja": "眠る龍", "es": "El dragón dormido", "pt": "O dragão adormecido", "ko": "잠든 용", "de": "Der schlafende Drache", "fr": "Le dragon endormi", "ru": "Спящий дракон", "id": "Naga yang tertidur", "pl": "Śpiący smok", "he": "הדרקון הישן", "uk": "Сплячий дракон"}],
"92vRcSamYXY": ["zs", "YORU", "夜", {"ja": "静かな夜に", "es": "Una noche tranquila", "pt": "Uma noite tranquila", "ko": "조용한 밤에", "de": "Eine ruhige Nacht", "fr": "Une nuit tranquille", "ru": "Тихая ночь", "id": "Malam yang tenang", "pl": "Spokojna noc", "he": "לילה שקט", "uk": "Тиха ніч"}],
"OzDfAf0bwU0": ["sm", "MAKOTO", "誠", {"ja": "自分に正直に", "es": "Honor y sinceridad", "pt": "Honra e sinceridade", "ko": "명예와 진심", "de": "Ehre und Aufrichtigkeit", "fr": "Honneur et sincérité", "ru": "Честь и искренность", "id": "Kehormatan dan ketulusan", "pl": "Honor i szczerość", "he": "כבוד וכנות", "uk": "Честь і щирість"}],
"aleEGL01VO4": ["zf", "MUSHIN II", "無心", {"ja": "頭を空っぽにして", "es": "La mente vacía", "pt": "A mente vazia", "ko": "비워진 마음", "de": "Der leere Geist", "fr": "L'esprit vide", "ru": "Ум без лишних мыслей", "id": "Pikiran yang kosong", "pl": "Umysł wolny od myśli", "he": "ראש נקי ממחשבות", "uk": "Розум без зайвих думок"}],
"AqjsHlmKl9A": ["zs", "NARA", "奈良", {"ja": "古いお寺の夜", "es": "Noche en un templo antiguo", "pt": "Noite em um templo antigo", "ko": "오래된 절의 밤", "de": "Nacht im alten Tempel", "fr": "La nuit dans un vieux temple", "ru": "Ночь в старом храме", "id": "Malam di kuil tua", "pl": "Noc w starej świątyni", "he": "לילה במקדש עתיק", "uk": "Ніч у старому храмі"}],
"jkKiSuRTmZE": ["sf", "HACHIMAN", "八幡", {"ja": "武士の神の静けさ", "es": "El silencio del dios de los guerreros", "pt": "O silêncio do deus dos guerreiros", "ko": "무사들의 신, 그 고요", "de": "Die Stille des Kriegsgottes", "fr": "Le silence du dieu des guerriers", "ru": "Тишина бога воинов", "id": "Keheningan dewa para prajurit", "pl": "Cisza boga wojowników", "he": "השקט של אל הלוחמים", "uk": "Тиша бога воїнів"}],
"7Qw1JLDBCZ4": ["zf", "FUDOSHIN", "不動心", {"ja": "何があっても揺れない心", "es": "Una mente que nada altera", "pt": "Uma mente que nada abala", "ko": "흔들리지 않는 마음", "de": "Ein Geist, den nichts erschüttert", "fr": "Un esprit que rien n'ébranle", "ru": "Ум, который ничто не поколеблет", "id": "Pikiran yang tidak goyah", "pl": "Umysł, którym nic nie zachwieje", "he": "ראש ששום דבר לא מערער", "uk": "Розум, який ніщо не похитне"}],
"DtnQjBGgexA": ["sf", "MASAMUNE", "政宗", {"pl": "Jednooki smok", "he": "הדרקון בעל העין האחת", "uk": "Одноокий дракон"}],
"S76a_2Z-D9c": ["sm", "", "", {"ja": "雨と侍の静けさ", "es": "Lluvia y silencio", "pt": "Chuva e silêncio", "ko": "비와 고요", "de": "Regen und Stille", "fr": "Pluie et silence", "ru": "Дождь и тишина", "id": "Hujan dan keheningan", "pl": "Deszcz i cisza", "he": "גשם ושקט", "uk": "Дощ і тиша"}],
"78xVosjVNnk": ["zm", "ZAZEN", "坐禅", {"ja": "ただ座って、息をする", "es": "Solo sentarse y respirar", "pt": "Só sentar e respirar", "ko": "그저 앉아서 숨쉬기", "de": "Einfach sitzen und atmen", "fr": "Juste s'asseoir et respirer", "ru": "Просто сидеть и дышать", "id": "Cukup duduk dan bernapas", "pl": "Po prostu siedzieć i oddychać", "he": "פשוט לשבת ולנשום", "uk": "Просто сидіти й дихати"}],
"pVdGyXq9uMk": ["zr", "INARI", "稲荷", {"ja": "稲荷神社の静けさ", "es": "Silencio en el santuario de Inari", "pt": "Silêncio no santuário de Inari", "ko": "이나리 신사의 고요", "de": "Stille am Inari-Schrein", "fr": "Silence au sanctuaire d'Inari", "ru": "Тишина у святилища Инари", "id": "Keheningan di kuil Inari", "pl": "Cisza w chramie Inari", "he": "שקט במקדש של אינארי", "uk": "Тиша біля святилища Інарі"}],
"uMXFXKCovsU": ["zr", "YUGEN", "幽玄", {"ja": "山と山のあいだの静けさ", "es": "El silencio entre las montañas", "pt": "O silêncio entre as montanhas", "ko": "산과 산 사이의 고요", "de": "Die Stille zwischen den Bergen", "fr": "Le silence entre les montagnes", "ru": "Тишина между гор", "id": "Sunyi di antara gunung", "pl": "Cisza między górami", "he": "השקט שבין ההרים", "uk": "Тиша між горами"}],
"QojE3Jveh1Q": ["zr", "WA", "和", {"ja": "すべてがあるべき場所に", "es": "Cada cosa en su sitio", "pt": "Cada coisa no seu lugar", "ko": "모든 것이 제자리에", "de": "Alles an seinem Platz", "fr": "Chaque chose à sa place", "ru": "Всё на своих местах", "id": "Semua ada di tempatnya", "pl": "Wszystko na swoim miejscu", "he": "הכול במקום", "uk": "Усе на своїх місцях"}],
"HTM4HeRY9QY": ["zs", "", "", {"ja": "静かな森の夜", "es": "Noche en el bosque", "pt": "Noite na floresta", "ko": "고요한 숲의 밤", "de": "Nacht im stillen Wald", "fr": "La nuit dans la forêt", "ru": "Ночь в тихом лесу", "id": "Malam di hutan yang sunyi", "pl": "Noc w cichym lesie", "he": "לילה ביער שקט", "uk": "Ніч у тихому лісі"}],
"sV1xoJKKIw0": ["sf", "DOJO", "道場", {"ja": "誰もいない朝の道場", "es": "El dojo en silencio", "pt": "O dojo em silêncio", "ko": "고요한 도장", "de": "Das stille Dojo", "fr": "Le dojo silencieux", "ru": "Тишина в додзё", "id": "Dojo yang sunyi", "pl": "Cisza w dojo", "he": "הדוג'ו השקט", "uk": "Тиша в додзьо"}],
"FnqtDHdkAEU": ["zs", "RAIJIN", "雷神", {"ja": "雷の神が休む夜", "es": "La noche en que descansa el dios del trueno", "pt": "A noite em que o deus do trovão descansa", "ko": "천둥의 신이 쉬는 밤", "de": "Wenn der Donnergott ruht", "fr": "La nuit où le dieu du tonnerre se repose", "ru": "Ночь, когда бог грома отдыхает", "id": "Malam saat dewa petir beristirahat", "pl": "Noc, gdy bóg gromu odpoczywa", "he": "הלילה שבו אל הרעם נח", "uk": "Ніч, коли бог грому відпочиває"}],
"GNe88uwbsFg": ["sf", "RONIN", "浪人", {"ja": "主のいない侍", "es": "El samurái sin señor", "pt": "O samurai sem senhor", "ko": "주인 없는 사무라이", "de": "Der Samurai ohne Herrn", "fr": "Le samouraï sans maître", "ru": "Самурай без господина", "id": "Samurai tanpa tuan", "pl": "Samuraj bez pana", "he": "הסמוראי בלי אדון", "uk": "Самурай без пана"}],
"6FhN4K09Lm8": ["zf", "TAKUMI", "匠", {"ja": "職人の集中", "es": "La concentración del artesano", "pt": "A concentração do artesão", "ko": "장인의 집중", "de": "Konzentriert wie ein Handwerker", "fr": "La concentration de l'artisan", "ru": "Сосредоточенность мастера", "id": "Ketekunan seorang perajin", "pl": "Skupienie rzemieślnika", "he": "הריכוז של האומן", "uk": "Зосередженість майстра"}],
"G9yoIFuGtIs": ["hs", "639", "", {"ja": "一日の終わりに", "es": "Al final del día", "pt": "No fim do dia", "ko": "하루의 끝에", "de": "Am Ende des Tages", "fr": "En fin de journée", "ru": "В конце дня", "id": "Di penghujung hari", "pl": "Na koniec dnia", "he": "בסוף היום", "uk": "Наприкінці дня"}],
"3K2IS-ifTPM": ["zs", "MOMIJI", "紅葉", {"ja": "秋の落ち葉", "es": "Hojas de otoño", "pt": "Folhas de outono", "ko": "가을 낙엽", "de": "Herbstblätter", "fr": "Feuilles d'automne", "ru": "Осенние листья", "id": "Daun musim gugur", "pl": "Jesienne liście", "he": "עלי סתיו", "uk": "Осіннє листя"}],
"lO5gYFPkvGk": ["zs", "SHIKANTAZA", "只管打坐", {"ja": "雨の音と静かな心", "es": "Lluvia y mente en calma", "pt": "Chuva e mente tranquila", "ko": "빗소리와 고요한 마음", "de": "Regen und ein ruhiger Kopf", "fr": "La pluie et l'esprit calme", "ru": "Дождь и спокойные мысли", "id": "Hujan dan pikiran yang tenang", "pl": "Deszcz i spokojna głowa", "he": "גשם וראש שקט", "uk": "Дощ і спокійні думки"}],
"TSB5Xc_2olk": ["zf", "TENJIN", "天神", {"ja": "学問の神さまと", "es": "El dios del estudio", "pt": "O deus dos estudos", "ko": "학문의 신", "de": "Der Gott des Lernens", "fr": "Le dieu des études", "ru": "Бог учёбы", "id": "Dewa ilmu pengetahuan", "pl": "Bóg nauki", "he": "אל הלימוד", "uk": "Бог навчання"}],
"zjtGEZISKbg": ["rf", "", "", {"ja": "25分集中、5分休憩", "es": "25 minutos de trabajo, 5 de descanso", "pt": "25 minutos de foco, 5 de pausa", "ko": "25분 집중, 5분 휴식", "de": "25 Minuten Arbeit, 5 Minuten Pause", "fr": "25 minutes de travail, 5 de pause", "ru": "25 минут работы, 5 минут отдыха", "id": "25 menit fokus, 5 menit istirahat", "pl": "25 minut pracy, 5 minut przerwy", "he": "25 דקות עבודה, 5 דקות הפסקה", "uk": "25 хвилин роботи, 5 хвилин відпочинку"}],
"-1RE1P98_u8": ["hs", "528", "", {"ja": "東京の静かな夜", "es": "Noche tranquila en Tokio", "pt": "Noite tranquila em Tóquio", "ko": "도쿄의 고요한 밤", "de": "Eine ruhige Nacht in Tokio", "fr": "Une nuit calme à Tokyo", "ru": "Тихая ночь в Токио", "id": "Malam tenang di Tokyo", "pl": "Spokojna noc w Tokio", "he": "לילה שקט בטוקיו", "uk": "Тиха ніч у Токіо"}],
"Gr6RGpPGSd0": ["rf", "", "", {"ja": "竹林に降る雨", "es": "Lluvia en el bosque de bambú", "pt": "Chuva no bambuzal", "ko": "대나무 숲에 내리는 비", "de": "Regen im Bambuswald", "fr": "La pluie sur les bambous", "ru": "Дождь в бамбуковом лесу", "id": "Hujan di hutan bambu", "pl": "Deszcz w bambusowym lesie", "he": "גשם ביער במבוק", "uk": "Дощ у бамбуковому лісі"}],
"mJ3RMn3J4B8": ["sm", "", "", {"ja": "宮本武蔵の静けさ", "es": "La calma de Miyamoto Musashi", "pt": "A calma de Miyamoto Musashi", "ko": "미야모토 무사시의 고요", "de": "Die Ruhe des Miyamoto Musashi", "fr": "Le calme de Miyamoto Musashi", "ru": "Спокойствие Миямото Мусаси", "id": "Ketenangan Miyamoto Musashi", "pl": "Spokój Miyamoto Musashiego", "he": "השקט של מיאמוטו מוסאשי", "uk": "Спокій Міямото Мусасі"}],
"pwnoQYJjgOo": ["hm", "963", "", {"ja": "古いお寺の静けさ", "es": "El silencio de un templo antiguo", "pt": "O silêncio de um templo antigo", "ko": "오래된 절의 고요", "de": "Die Stille eines alten Tempels", "fr": "Le silence d'un vieux temple", "ru": "Тишина старого храма", "id": "Keheningan kuil tua", "pl": "Cisza starej świątyni", "he": "השקט של מקדש עתיק", "uk": "Тиша старого храму"}],
"-p3uwdasws8": ["zr", "KOMOREBI", "木漏れ日", {"ja": "葉のあいだからこぼれる光", "es": "El sol entre las hojas", "pt": "O sol entre as folhas", "ko": "나뭇잎 사이로 비치는 햇살", "de": "Sonnenlicht zwischen den Blättern", "fr": "Le soleil à travers les feuilles", "ru": "Солнце сквозь листву", "id": "Cahaya matahari di sela dedaunan", "pl": "Słońce między liśćmi", "he": "שמש בין העלים", "uk": "Сонце крізь листя"}],
"JyLQonXM6RM": ["zs", "SEIJAKU", "静寂", {"ja": "お寺の鐘の音", "es": "Campanas de un templo", "pt": "Sinos de um templo", "ko": "절의 종소리", "de": "Tempelglocken in der Nacht", "fr": "Les cloches du temple", "ru": "Колокола храма", "id": "Lonceng kuil di malam hari", "pl": "Dzwony świątyni", "he": "פעמוני המקדש", "uk": "Дзвони храму"}],
"kOoa3a41TzA": ["hr", "528", "", {"ja": "桜の下でひと休み", "es": "Un descanso bajo los cerezos", "pt": "Uma pausa sob as cerejeiras", "ko": "벚꽃 아래에서 쉬어 가기", "de": "Eine Pause unter Kirschblüten", "fr": "Une pause sous les cerisiers", "ru": "Отдых под сакурой", "id": "Istirahat di bawah sakura", "pl": "Odpoczynek pod sakurą", "he": "מנוחה מתחת לסאקורה", "uk": "Відпочинок під сакурою"}],
"3f1UiDlkMSY": ["zf", "MIZU NO KIOKU", "水の記憶", {"ja": "太鼓と水の記憶", "es": "Tambores suaves y agua", "pt": "Tambores suaves e água", "ko": "부드러운 북소리와 물", "de": "Sanfte Trommeln und Wasser", "fr": "Percussions douces et eau", "ru": "Мягкие барабаны и вода", "id": "Tabuhan lembut dan air", "pl": "Delikatne bębny i woda", "he": "תופים רכים ומים", "uk": "М'які барабани і вода"}],
"K1QEy3hRIEA": ["wf", "", "", {"ja": "雪の降る東京の夜", "es": "Nieva de noche en Tokio", "pt": "Noite de neve em Tóquio", "ko": "눈 내리는 도쿄의 밤", "de": "Schnee in der Nacht von Tokio", "fr": "Il neige la nuit à Tokyo", "ru": "Ночной снегопад в Токио", "id": "Malam bersalju di Tokyo", "pl": "Nocny śnieg w Tokio", "he": "לילה מושלג בטוקיו", "uk": "Нічний снігопад у Токіо"}],
"HPe_TUNPJt8": ["sf", "HI", "火", {"ja": "侍の中で燃える火", "es": "El fuego que arde en cada samurái", "pt": "O fogo que arde em todo samurai", "ko": "사무라이 안에서 타는 불", "de": "Das Feuer in jedem Samurai", "fr": "Le feu qui brûle en chaque samouraï", "ru": "Огонь внутри самурая", "id": "Api dalam diri setiap samurai", "pl": "Ogień w każdym samuraju", "he": "האש שבכל סמוראי", "uk": "Вогонь у кожному самураї"}],
"8aVXNamOLJM": ["hs", "528", "", {"ja": "桜の雨と琴", "es": "Lluvia de sakura y koto", "pt": "Chuva de sakura e koto", "ko": "벚꽃 비와 고토", "de": "Sakura-Regen und Koto", "fr": "Pluie de sakura et koto", "ru": "Дождь из сакуры и кото", "id": "Hujan sakura dan koto", "pl": "Deszcz sakury i koto", "he": "גשם של סאקורה וקוטו", "uk": "Дощ із сакури й кото"}],
"0k7DyP9SWv4": ["zf", "MA", "間", {"ja": "音と音のあいだ", "es": "El silencio entre los sonidos", "pt": "O silêncio entre os sons", "ko": "소리와 소리 사이", "de": "Die Stille zwischen den Tönen", "fr": "Le silence entre les sons", "ru": "Тишина между звуками", "id": "Jeda di antara bunyi", "pl": "Cisza między dźwiękami", "he": "השקט שבין הצלילים", "uk": "Тиша між звуками"}],
"fzP3Xo_PF74": ["zr", "AMAOTO", "雨音", {"ja": "雨の音を聴きながら", "es": "Escuchando la lluvia", "pt": "Ouvindo a chuva", "ko": "빗소리를 들으며", "de": "Dem Regen zuhören", "fr": "Écouter la pluie", "ru": "Слушая дождь", "id": "Mendengarkan hujan", "pl": "Słuchając deszczu", "he": "להקשיב לגשם", "uk": "Слухаючи дощ"}],
"V4xwN0RRdpw": ["rf", "", "", {"ja": "50分集中、10分休憩", "es": "50 minutos de trabajo, 10 de descanso", "pt": "50 minutos de foco, 10 de pausa", "ko": "50분 집중, 10분 휴식", "de": "50 Minuten Arbeit, 10 Minuten Pause", "fr": "50 minutes de travail, 10 de pause", "ru": "50 минут работы, 10 минут отдыха", "id": "50 menit fokus, 10 menit istirahat", "pl": "50 minut pracy, 10 minut przerwy", "he": "50 דקות עבודה, 10 דקות הפסקה", "uk": "50 хвилин роботи, 10 хвилин відпочинку"}],
"rOFTTL9PZfM": ["zs", "KARESANSUI", "枯山水", {"ja": "石と砂の庭", "es": "Un jardín de piedra y arena", "pt": "Um jardim de pedra e areia", "ko": "돌과 모래의 정원", "de": "Ein Garten aus Stein und Sand", "fr": "Un jardin de pierre et de sable", "ru": "Сад из камня и песка", "id": "Taman batu dan pasir", "pl": "Ogród z kamienia i piasku", "he": "גן של אבן וחול", "uk": "Сад із каменю й піску"}],
"SjFUA28aG3k": ["hs", "432", "", {"ja": "京都に降るやさしい雨", "es": "Lluvia suave en Kioto", "pt": "Chuva leve em Quioto", "ko": "교토에 내리는 부드러운 비", "de": "Sanfter Regen in Kyoto", "fr": "Une pluie douce à Kyoto", "ru": "Тихий дождь в Киото", "id": "Hujan lembut di Kyoto", "pl": "Łagodny deszcz w Kioto", "he": "גשם עדין בקיוטו", "uk": "Тихий дощ у Кіото"}],
"cMP_oHLEBUE": ["zr", "", "", {"ja": "頭の中が静かにならない夜に", "es": "Cuando la cabeza no se calla", "pt": "Quando a mente não sossega", "ko": "머릿속이 조용해지지 않을 때", "de": "Wenn die Gedanken nicht aufhören", "fr": "Quand les pensées ne s'arrêtent pas", "ru": "Когда мысли не останавливаются", "id": "Saat pikiran tak mau diam", "pl": "Gdy myśli nie chcą ucichnąć", "he": "כשהמחשבות לא נגמרות", "uk": "Коли думки не зупиняються"}],
"1oqZzTCZbsY": ["rs", "", "", {"ja": "屋久島の雨の森", "es": "El bosque lluvioso de Yakushima", "pt": "A floresta chuvosa de Yakushima", "ko": "야쿠시마의 비 내리는 숲", "de": "Im Regenwald von Yakushima", "fr": "La forêt de pluie de Yakushima", "ru": "Дождевой лес острова Якусима", "id": "Hutan hujan Yakushima", "pl": "Deszczowy las Yakushimy", "he": "יער הגשם של יאקושימה", "uk": "Дощовий ліс острова Якусіма"}],
"uXXjxibhZPc": ["bs", "", "", {"ja": "侍のように眠る", "es": "Duerme como un samurái", "pt": "Durma como um samurai", "ko": "사무라이처럼 잠들기", "de": "Einschlafen wie ein Samurai", "fr": "S'endormir comme un samouraï", "ru": "Усни как самурай", "id": "Tidur seperti samurai", "pl": "Zaśnij jak samuraj", "he": "להירדם כמו סמוראי", "uk": "Засни як самурай"}]
};
