"""Альбом из треков Treblo API (модель v3): N запросов по одному промпту → опрос статуса → скачивание.

Один запрос POST /v1/generations/v3 с num_songs=2 даёт 2 задачи (2 трека). length_range [240, 300] — треки 4–5 минут.
Теги проверяются по словарю Treblo: неизвестный тег (например «sleep music», «relaxing», «vocals») → ошибка 422.
Рабочий набор см. в DEFAULT_TAGS / DEFAULT_NEG.

Внимание: параметр ?credits_check=true НЕ «пробный» — он тоже запускает генерацию.

Ключ API в коде не хранится: в облачной сессии его подставляет прокси для api.treblo.com, поэтому
в заголовке уходит заглушка. Локально: задайте переменную TREBLO_API_KEY.

  python treblo_album.py --prompt-file prompt.txt --requests 3 --out album/      # 6 треков
  python treblo_album.py --ids <uuid>,<uuid> --out album/                          # только скачать готовые
  python treblo_album.py --balance
"""
import argparse
import json
import os
import time
import urllib.request

API = 'https://api.treblo.com'
KEY = os.environ.get('TREBLO_API_KEY', 'proxy-injected')

DEFAULT_TAGS = ['ambient', 'healing', 'meditation', 'drone', 'soft piano', 'calm', 'slow', 'new age', 'atmospheric']
DEFAULT_NEG = ['drums', 'percussion', 'beat', 'loud', 'vocal']


def call(method, path, body=None):
    req = urllib.request.Request(API + path, method=method,
                                 headers={'Authorization': 'Bearer ' + KEY, 'Content-Type': 'application/json'},
                                 data=json.dumps(body).encode() if body is not None else None)
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.load(r)


def balance():
    return call('GET', '/v1/credits/balance')['num_credits']


def generate(prompt, tags, neg, num=2, length=(240, 300), fmt='mp3'):
    body = {'prompt': prompt, 'tags': tags, 'negative_tags': neg, 'instrumental': True, 'num_songs': num,
            'length_range': list(length), 'output_format': fmt}
    if fmt == 'mp3':
        body['output_bit_rate'] = 320
    return call('POST', '/v1/generations/v3', body)['task_ids']


def wait(ids, timeout=1800, every=20):
    t0 = time.time()
    while True:
        tasks = [call('GET', f'/v1/generations/{i}') for i in ids]
        # промежуточные статусы: QUEUED, GENERATING, SAVING … — ждём SUCCESS или явную ошибку
        if all(t['status'] == 'SUCCESS' or t.get('error_message') or t['status'] in ('FAILED', 'ERROR')
               for t in tasks):
            return tasks
        if time.time() - t0 > timeout:
            raise TimeoutError(' '.join(f"{t['id']}:{t['status']}" for t in tasks))
        time.sleep(every)


def download(tasks, out):
    os.makedirs(out, exist_ok=True)
    got = []
    for t in tasks:
        paths = t.get('song_paths') or []
        if not paths:
            print(f"  {t['id']}: {t['status']} {t.get('error_message') or ''}")
            continue
        for k, url in enumerate(paths):
            ext = url.split('?')[0].rsplit('.', 1)[-1][:4] or 'mp3'
            path = os.path.join(out, f"{t['id'][:8]}{'-' + str(k) if k else ''}.{ext}")
            urllib.request.urlretrieve(url, path)
            got.append(path)
            print(f'  {t["id"]} → {path}')
    return got


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--prompt-file')
    ap.add_argument('--requests', type=int, default=1, help='число запросов (каждый = 2 трека)')
    ap.add_argument('--ids', help='скачать уже сгенерированные: uuid через запятую')
    ap.add_argument('--out', default='album')
    ap.add_argument('--balance', action='store_true')
    a = ap.parse_args()

    if a.balance:
        print('остаток:', balance())
        return
    ids = a.ids.split(',') if a.ids else []
    if not ids:
        prompt = open(a.prompt_file, encoding='utf-8').read().strip()
        print(f'остаток до: {balance()}')
        for i in range(a.requests):
            new = generate(prompt, DEFAULT_TAGS, DEFAULT_NEG)
            print(f'запрос {i + 1}/{a.requests}: {new}')
            ids += new
        os.makedirs(a.out, exist_ok=True)
        with open(os.path.join(a.out, 'treblo_ids.txt'), 'a') as f:
            f.write(','.join(ids) + '\n')
    download(wait(ids), a.out)
    print(f'остаток после: {balance()}')


if __name__ == '__main__':
    main()
