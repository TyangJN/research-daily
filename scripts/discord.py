#!/usr/bin/env python3
"""用你自己的 Discord 机器人读写频道。只用标准库。
Read and post in Discord with your own bot. Standard library only.

密钥放在 macOS 钥匙串里，程序自己去取，不显示出来。存的时候在终端里运行，它会问你两次，粘贴就行：
The token lives in the macOS Keychain. To store it, run this in a terminal and paste when asked:
    security add-generic-password -U -a bot -s research-daily-discord -w

只会动 config.md 里「机器人能动的地方」（Bot may touch）那一行写的频道和论坛，没有删除功能。
It only touches the channels listed in config.md on the line "机器人能动的地方" or "Bot may touch". It cannot delete.

用法 / usage：python3 -I scripts/discord.py <命令>
    check                                   机器人能不能用，看得到哪些频道
    invite                                  打印邀请链接，你自己点开，选服务器
    read <频道或帖子> [条数]                从旧到新列出消息：编号、作者、⭐ 数、回复的是哪条、正文
    send <频道或帖子> <文件> [--star] [--reply <消息>]
    edit <频道或帖子> <消息> <文件>         只能改机器人自己发的
    star <频道或帖子> <消息>                机器人自己点一个 ⭐
    post <论坛> <标题> <文件> [--tag <标签,标签>] 开新帖，打印帖子编号
    pin <帖子> / unpin <帖子>               论坛里同时只能置顶一个
    title <频道或帖子>                      看名字、上级、置顶没有
"""
import json, os, re, subprocess, sys, time, urllib.error, urllib.parse, urllib.request

API = 'https://discord.com/api/v10'
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONFIG = os.path.join(HERE, 'config.md')
SERVICE = 'research-daily-discord'
# 看频道、发消息、在帖子里发、开帖、读历史、点表情、管理帖子（置顶要用）
PERMS = sum(1 << b for b in (6, 10, 11, 16, 34, 35, 38))


def stop(msg):
    sys.exit('没做成：' + msg)


def token():
    r = subprocess.run(['security', 'find-generic-password', '-s', SERVICE, '-w'], capture_output=True, text=True)
    t = r.stdout.strip()
    if r.returncode or not t:
        stop('钥匙串里没有机器人的密钥。先按这个文件开头写的命令存进去。')
    return t


def call(method, path, body=None, tries=6):
    data = json.dumps(body).encode() if body is not None else None
    for n in range(tries):
        q = urllib.request.Request(API + path, data=data, method=method, headers={
            'Authorization': 'Bot ' + token(), 'User-Agent': 'DiscordBot (research-daily, 1.0)',
            'Content-Type': 'application/json'})
        try:
            with urllib.request.urlopen(q, timeout=30) as r:
                raw = r.read()
                return json.loads(raw) if raw else None
        except urllib.error.HTTPError as e:
            raw = e.read().decode('utf-8', 'replace')
            try: err = json.loads(raw)
            except ValueError: err = {}
            if e.code == 429 and n < tries - 1:
                time.sleep(float(err.get('retry_after', 2)) + 0.5); continue
            if e.code == 401: stop('密钥不对或已经换过，重新存一次。')
            stop(f'Discord 返回 {e.code}：{err.get("message", raw[:200])} {json.dumps(err.get("errors", ""), ensure_ascii=False)[:300]}')
        except OSError as e:
            # 发消息时断网，可能已经发出去了，不自动重试，免得发重
            if method == 'GET' and n < tries - 1: time.sleep(3); continue
            stop(f'连不上 Discord：{getattr(e, "reason", e)}。发消息时断的，先用 read 看有没有发出去，再决定要不要重发。')


def allowed():
    try: t = open(CONFIG, encoding='utf-8').read()
    except FileNotFoundError: stop('没有 config.md。')
    m = re.search(r'(?m)^.*(?:机器人能动的地方|Bot may touch).*$', t)
    ids = re.findall(r'\d{17,20}', m.group(0)) if m else []
    if not ids: stop('config.md 里没写「机器人能动的地方」。')
    return ids


def channel(cid):
    if not re.fullmatch(r'\d{17,20}', cid): stop(f'「{cid}」不是频道编号。')
    c = call('GET', f'/channels/{cid}')
    ok = allowed()
    if cid not in ok and c.get('parent_id') not in ok:
        stop(f'「{c.get("name")}」不在 config.md 允许的范围里。')
    return c


def text(path):
    s = open(path, encoding='utf-8').read().strip()
    n = len(s.encode('utf-16-le')) // 2
    if not s: stop('文件是空的。')
    if n > 2000: stop(f'正文 {n} 字，超过 2000，先缩短。')
    return s


def payload(path):
    return {'content': text(path), 'flags': 4, 'allowed_mentions': {'parse': []}}


def star(cid, mid):
    call('PUT', f'/channels/{cid}/messages/{mid}/reactions/{urllib.parse.quote("⭐")}/@me')


def opt(args, name):
    if name not in args: return None
    i = args.index(name)
    if i + 1 >= len(args): stop(f'{name} 后面少了内容。')
    v = args[i + 1]; del args[i:i + 2]
    return v


def read(cid, want):
    out, before = [], ''
    while len(out) < want:
        got = call('GET', f'/channels/{cid}/messages?limit={min(100, want - len(out))}' + (f'&before={before}' if before else ''))
        if not got: break
        out += got; before = got[-1]['id']
    for m in reversed(out):
        stars = sum(r['count'] for r in m.get('reactions', []) if r['emoji']['name'] == '⭐')
        ref = (m.get('message_reference') or {}).get('message_id')
        print(f'=== {m["id"]} | {m["author"]["username"]}{"（机器人）" if m["author"].get("bot") else ""} | {m["timestamp"][:16]} | ⭐ {stars}' + (f' | 回复 {ref}' if ref else ''))
        print(m['content'], '\n')


def main(a):
    if not a or a[0] in ('-h', '--help', 'help'): print(__doc__); return
    cmd, a = a[0], a[1:]
    need = {'read': 1, 'send': 2, 'edit': 3, 'star': 2, 'post': 3, 'pin': 1, 'unpin': 1, 'title': 1}
    tag, reply = opt(a, '--tag'), opt(a, '--reply')
    do_star = '--star' in a
    if do_star: a.remove('--star')
    if cmd in need and len(a) < need[cmd]: stop('参数不够，用法见 --help。')
    if cmd == 'invite':
        app = call('GET', '/applications/@me')
        print(f'https://discord.com/oauth2/authorize?client_id={app["id"]}&scope=bot&permissions={PERMS}')
    elif cmd == 'check':
        me = call('GET', '/users/@me'); app = call('GET', '/applications/@me')
        print('机器人：', me['username'])
        # 1<<18、1<<19 是「Message Content Intent」，没开就读不到别人写的正文
        print('能读别人写的正文：', '能' if app.get('flags', 0) & (1 << 18 | 1 << 19) else '不能。去 Bot 页打开 Message Content Intent')
        print('进了几个服务器：', len(call('GET', '/users/@me/guilds')))
        for i in allowed():
            c = call('GET', f'/channels/{i}'); print('看得到：', c['name'])
    elif cmd == 'read':
        channel(a[0]); read(a[0], int(a[1]) if len(a) > 1 else 100)
    elif cmd == 'title':
        c = channel(a[0]); print(json.dumps({k: c.get(k) for k in ('id', 'name', 'type', 'parent_id', 'flags', 'applied_tags', 'available_tags')}, ensure_ascii=False))
    elif cmd == 'send':
        body = payload(a[1]); channel(a[0])
        if reply: body['message_reference'] = {'message_id': reply, 'fail_if_not_exists': True}
        m = call('POST', f'/channels/{a[0]}/messages', body); print(m['id'], flush=True)
        if do_star: star(a[0], m['id'])
    elif cmd == 'edit':
        body = payload(a[2]); channel(a[0]); m = call('PATCH', f'/channels/{a[0]}/messages/{a[1]}', body); print(m['id'])
    elif cmd == 'star':
        channel(a[0]); star(a[0], a[1]); print('ok')
    elif cmd == 'post':
        msg = payload(a[2])
        if a[0] not in allowed(): stop('这个论坛不在 config.md 允许的范围里。')
        body = {'name': a[1], 'message': msg, 'auto_archive_duration': 10080}
        if tag: body['applied_tags'] = tag.split(',')
        print(call('POST', f'/channels/{a[0]}/threads', body)['id'])
    elif cmd in ('pin', 'unpin'):
        c = channel(a[0]); f = c.get('flags', 0)
        call('PATCH', f'/channels/{a[0]}', {'flags': f | 2 if cmd == 'pin' else f & ~2}); print('ok')
    else: stop(f'没有「{cmd}」这个命令。')


if __name__ == '__main__': main(sys.argv[1:])
