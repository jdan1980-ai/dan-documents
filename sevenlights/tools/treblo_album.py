"""Альбом из треков Treblo API (бывший Sonauto): N генераций по одному промпту → ожидание → скачивание.

API (по документации treblo.com/developers/docs, найдено поиском 09.12.2026 — сайт из облака закрыт Cloudflare):
  POST https://api.treblo.com/v1/generations/v3          {"prompt": ..., ...} → {"task_id": ...}
  GET  https://api.treblo.com/v1/generations/status/<id>  → статус ("SUCCESS" / "FAILURE" / в работе)
  GET  https://api.treblo.com/v1/generations/<id>         → "song_paths": [ссылки на аудио]
Ключ — заголовок Authorization: Bearer <ключ>. В облаке его подставляет прокси (Network secret для api.treblo.com),
поэтому в коде заглушка. Локально: переменная TREBLO_API_KEY. Хосты: api.treblo.com, api-stream.treblo.com
(+ хост из song_paths, если он другой — скрипт напечатает его при ошибке скачивания).
Названия полей и статусов не проверены на живом ключе: первый запуск — проверочный (--requests 1),
при ошибке скрипт печатает ответ сервера целиком.

  python treblo_album.py --prompt-file prompt.txt --requests 1 --out treblo1/     # проба, 1 песня
  python treblo_album.py --prompt-file prompt.txt --requests 8 --out treblo1/     # альбом для проверки на заявки
  python treblo_album.py --ids <task_id>,<task_id> --out treblo1/                 # только скачать готовые
По умолчанию всегда: --prompt-strength 4 и --negative-tags piano,melody,drums,percussion,beats,guitar,vocal
(утверждено пользователем 09.12.2026; без --prompt-strength Treblo берёт 1 — минимум, промпт держится слабо).
"""
import argparse
import json
import os
import time
import urllib.error
import urllib.parse
import urllib.request

API = 'https://api.treblo.com/v1'
KEY = os.environ.get('TREBLO_API_KEY', 'proxy-injected')


def call(method, path, body=None):
    req = urllib.request.Request(API + path, method=method,
                                 headers={'Authorization': 'Bearer ' + KEY, 'Content-Type': 'application/json'},
                                 data=json.dumps(body).encode() if body is not None else None)
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            raw = r.read().decode()
    except urllib.error.HTTPError as e:
        raise RuntimeError(f'{method} {path}: HTTP {e.code} {e.read().decode(errors="replace")[:500]}')
    try:
        return json.loads(raw)
    except json.JSONDecodeError:
        return raw.strip().strip('"')


# Значения по умолчанию утверждены пользователем 09.12.2026 (проба 2). Теги проверяются по словарю Treblo:
# «lead» и «vocals» он не принимает (422) — вместо «vocals» «vocal», для «lead» замены нет.
DEFAULT_PROMPT_STRENGTH = 4.0
DEFAULT_NEGATIVE_TAGS = 'piano,melody,drums,percussion,beats,guitar,vocal'


def generate(prompt, instrumental=True, prompt_strength=DEFAULT_PROMPT_STRENGTH, negative_tags=None):
    body = {'prompt': prompt, 'prompt_strength': prompt_strength}
    # правило API (422): больше 1.0 может быть только prompt_strength ИЛИ style_scale (по умолчанию 2.3)
    if prompt_strength > 1.0:
        body['style_scale'] = 1.0
    if negative_tags:
        body['negative_tags'] = negative_tags
    if instrumental:
        body['instrumental'] = True   # если API не знает это поле — вернёт ошибку, тогда убрать и писать «no vocals» в промпте
    d = call('POST', '/generations/v3', body)
    # проверено 09.12.2026: ответ {"task_ids": [...]} (по одному id на песню, num_songs по умолчанию 1)
    tid = (d.get('task_ids') or [d.get('task_id')])[0] if isinstance(d, dict) else None
    if not tid:
        raise RuntimeError(f'generate: неожиданный ответ {d}')
    return tid


def status(tid):
    d = call('GET', f'/generations/status/{tid}')
    return (d.get('status') if isinstance(d, dict) else str(d)).upper()


def wait(ids, timeout=1200, every=15):
    t0 = time.time()
    left = set(ids)
    st = {}
    while left:
        for tid in list(left):
            s = status(tid)
            st[tid] = s
            if s in ('SUCCESS', 'FAILURE', 'FAILED', 'ERROR'):
                left.discard(tid)
        if left and time.time() - t0 > timeout:
            raise TimeoutError('не закончилось: ' + ', '.join(f'{t}:{st[t]}' for t in left))
        if left:
            time.sleep(every)
    return st


def download(tid, out):
    d = call('GET', f'/generations/{tid}')
    paths = d.get('song_paths') or [] if isinstance(d, dict) else []
    if not paths:
        print(f'  {tid}: нет song_paths, ответ: {json.dumps(d, ensure_ascii=False)[:500]}')
        return []
    got = []
    for k, url in enumerate(paths):
        ext = os.path.splitext(urllib.parse.urlparse(url).path)[1] or '.mp3'
        path = os.path.join(out, f'{tid}_{k + 1}{ext}' if len(paths) > 1 else f'{tid}{ext}')
        try:
            urllib.request.urlretrieve(url, path)
        except Exception as e:
            print(f'  {tid}: не скачалось с {urllib.parse.urlparse(url).netloc} ({e}) — добавить хост в сеть среды')
            continue
        got.append(path)
        print(f'  {tid}: → {path}')
    return got


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--prompt-file')
    ap.add_argument('--requests', type=int, default=1, help='сколько генераций запустить')
    ap.add_argument('--ids', help='скачать готовые: task_id через запятую')
    ap.add_argument('--out', default='treblo_album')
    ap.add_argument('--with-vocals', action='store_true', help='не просить инструментал (по умолчанию — без вокала)')
    ap.add_argument('--prompt-strength', type=float, default=DEFAULT_PROMPT_STRENGTH,
                    help=f'сила следования промпту, 1–12 (по умолчанию {DEFAULT_PROMPT_STRENGTH:g}; у Treblo без неё — 1)')
    ap.add_argument('--negative-tags', default=DEFAULT_NEGATIVE_TAGS,
                    help=f'запрещённые теги через запятую (по умолчанию {DEFAULT_NEGATIVE_TAGS}); "" — без них')
    a = ap.parse_args()
    neg = [t.strip() for t in a.negative_tags.split(',') if t.strip()]
    os.makedirs(a.out, exist_ok=True)
    ids = a.ids.split(',') if a.ids else []
    if not ids:
        prompt = open(a.prompt_file, encoding='utf-8').read().strip()
        for i in range(a.requests):
            tid = generate(prompt, instrumental=not a.with_vocals, prompt_strength=a.prompt_strength, negative_tags=neg)
            print(f'генерация {i + 1}/{a.requests}: {tid}')
            ids.append(tid)
        with open(os.path.join(a.out, 'treblo_ids.txt'), 'a') as f:
            f.write(','.join(ids) + '\n')
    st = wait(ids)
    for tid in ids:
        if st[tid] == 'SUCCESS':
            download(tid, a.out)
        else:
            print(f'  {tid}: {st[tid]}')


if __name__ == '__main__':
    main()
