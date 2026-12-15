#!/usr/bin/env python3
"""Сборка концепта страницы /referral (RU и EN) поверх шапки из концепта шапки.

Запуск: uv run -q --with qrcode python3 build.py
Берет index.html / en.html из ../header-redesign-20261215 (шапка, меню, поиск),
заменяет <main> на страницу рефералки, добавляет ref.css, ref.js и недостающие иконки.
"""
import json
import re
from html import escape
from pathlib import Path
from urllib.parse import quote

D = Path(__file__).resolve().parent
HDR = D.parent / 'header-redesign-20261215'
SPRITE = json.loads((D / 'icons.json').read_text(encoding='utf-8'))
CODE = 'aN7kQ2xMp4Rt'
LINK = f'https://enterno.io/register?ref={CODE}'

ICONS = ['gift', 'link', 'copy', 'send', 'mail', 'users', 'percent', 'check', 'circle-check', 'clock',
         'download', 'message-circle', 'sparkles', 'monitor-check', 'timer', 'calendar', 'scan-line',
         'arrow-right-from-line', 'user', 'layout-dashboard', 'code', 'building-2', 'circle-help',
         'mail-check', 'zap', 'rocket']


def qr_svg():
    import qrcode
    import qrcode.image.svg
    img = qrcode.make(LINK, image_factory=qrcode.image.svg.SvgPathImage, box_size=10, border=2)
    svg = img.to_string(encoding='unicode')
    m = re.search(r'<path d="([^"]+)"', svg)
    vb = re.search(r'viewBox="([^"]+)"', svg).group(1)
    return f'<svg class="qr__img" viewBox="{vb}" role="img" aria-label="{{qr_alt}}"><path d="{m.group(1)}"/></svg>'


T = {
    'ru': {
        'lang': 'ru', 'file': 'index.html', 'other': 'en.html',
        'title': 'enterno.io: реферальная программа, концепт',
        'proto': 'Прототип страницы enterno.io/referral', 'proto_aria': 'Состояние прототипа',
        'st_guest': 'Гость', 'st_empty': 'Вошел, приглашений нет', 'st_full': 'Вошел, есть приглашения',
        'eyebrow': 'Реферальная программа',
        'h1': 'Приглашайте коллег и получайте месяц «Штурмана» за каждого',
        'lead': 'Друг получает 14 дней тарифа «Штурман», вы получаете 30 дней. Дни начисляются обоим сразу, как только друг подтвердит почту.',
        'cta_reg': 'Получить свою ссылку', 'cta_login': 'У меня есть аккаунт',
        'guest_note': 'Регистрация бесплатная, ссылка появится сразу после входа.',
        'link_label': 'Ваша ссылка', 'copy': 'Копировать', 'copied': 'Скопировано',
        'share_label': 'Отправить',
        'shares': [('send', 'Telegram', 'https://t.me/share/url?url={u}&text={t}'),
                   ('message-circle', 'MAX', 'https://max.ru/:share?text={t}%20{u}'),
                   ('message-circle', 'WhatsApp', 'https://wa.me/?text={t}%20{u}'),
                   ('message-circle', 'ВКонтакте', 'https://vk.com/share.php?url={u}'),
                   ('mail', 'Почта', 'mailto:?subject={s}&body={t}%0A%0A{u}')],
        'qr': 'QR-код', 'more': 'Еще', 'qr_alt': 'QR-код вашей реферальной ссылки',
        'qr_hint': 'Наведите камеру телефона: откроется регистрация по вашей ссылке. Удобно на встречах и конференциях.',
        'share_text': 'Мониторинг сайтов и 69 проверок в одном кабинете. По моей ссылке 14 дней тарифа «Штурман» бесплатно',
        'share_subject': 'Попробуй enterno.io',
        'gift_you': 'Вам', 'gift_friend': 'Другу', 'days30': '+30 дней', 'days14': '+14 дней',
        'gift_plan': 'тарифа «Штурман»', 'gift_worth': 'Месяц «Штурмана» стоит 1 490 ₽',
        'perks': ['150 мониторов', 'Проверка раз в минуту', 'История 90 дней'],
        'stats_h': 'Ваши приглашения',
        'stats': [('users', 'Перешли и зарегистрировались', '0', '3'),
                  ('mail-check', 'Подтвердили почту', '0', '2'),
                  ('gift', 'Получено дней «Штурмана»', '0', '60')],
        'empty_h': 'Пока никого',
        'empty_p': 'Начните с готового сообщения ниже: его можно отправить в рабочий чат или коллеге, который ведет сайт.',
        'empty_cta': 'Выбрать сообщение',
        'hist': [('ma***@gmail.com', '02.12.2026', 3, 'Награда начислена: вам +30 дней, другу +14'),
                 ('de***@yandex.ru', '09.12.2026', 3, 'Награда начислена: вам +30 дней, другу +14'),
                 ('k.***@studio.example', '14.12.2026', 2, 'Ждем, когда друг подтвердит почту')],
        'steps_short': ['Зарегистрировался', 'Подтвердил почту', 'Дни начислены'],
        'hist_note': 'Почту друзей показываем частично. Награда приходит автоматически, письмо об этом получите вы оба.',
        'how_h': 'Как это работает',
        'how': [('link', 'Отправьте ссылку', 'Скопируйте ее или отправьте в Telegram, WhatsApp или по почте. Код ссылки уникален для вашего аккаунта.'),
                ('user', 'Друг регистрируется', 'Он переходит по ссылке, создает бесплатный аккаунт и подтверждает почту.'),
                ('gift', 'Дни приходят обоим', 'Вам 30 дней «Штурмана», другу 14. Если у вас уже платный тариф, дни добавятся к его сроку.')],
        'calc_h': 'Сколько можно получить',
        'calc_lbl': 'Сколько коллег вы пригласите', 'calc_unit': ['коллега', 'коллеги', 'коллег'],
        'calc_days': 'дней «Штурмана»', 'calc_money': 'столько стоит подписка за это время',
        'calc_note': 'Дни за каждого друга складываются. Ограничения на число приглашений нет.',
        'rub': True, 'price': 1490,
        'cmp_h': 'Что даст «Штурман» вам и другу',
        'cmp_cols': ['', 'Бесплатно, «Разведчик»', 'С наградой, «Штурман»'],
        'cmp': [('Мониторы сайтов', '10', '150'), ('Как часто проверяем', 'раз в 5 минут', 'раз в минуту'),
                ('Запросов к API в день', '200', '10 000'), ('Проверки инструментами', 'с дневным лимитом', 'базовые без лимита')],
        'msg_h': 'Готовые сообщения', 'msg_p': 'Выберите, кому пишете: ссылка уже вставлена в текст.',
        'msgs': [('code', 'Коллеге-разработчику', 'Посмотри enterno.io: мониторинг аптайма и SSL, алерты в Telegram, API и MCP-сервер. По моей ссылке 14 дней тарифа «Штурман» бесплатно: {u}'),
                 ('building-2', 'Владельцу сайта', 'Чтобы узнавать о падении сайта раньше клиентов, я пользуюсь enterno.io. Сайт проверяется каждую минуту, сообщения приходят в Telegram и на почту. Попробуй по моей ссылке, первые 14 дней «Штурмана» бесплатно: {u}'),
                 ('users', 'В чат команды', 'Коллеги, кому нужен мониторинг сайтов и 69 проверок (SSL, DNS, скорость, SEO) в одном кабинете: enterno.io. По ссылке 14 дней тарифа «Штурман» в подарок: {u}')],
        'msg_copy': 'Скопировать текст',
        'more_h': 'Еще способы', 'more_card': 'Картинка для соцсетей', 'more_badge': 'Бейдж на ваш сайт',
        'ag_eyebrow': 'Для агентств и фрилансеров',
        'ag_h': 'Ведете сайты клиентов? Получайте деньги, а не дни',
        'ag_p': 'Партнерская программа платит 30% с оплат приведенных вами клиентов.',
        'ag_cols': [('gift', 'Реферальная программа', ['Для всех пользователей', 'Награда: дни тарифа «Штурман»', 'Начисляется за подтвержденную почту']),
                    ('percent', 'Партнерская программа', ['Для агентств и фрилансеров', 'Награда: 30% с оплат клиентов', 'Заявка проверяется'])],
        'ag_cta': 'Условия партнерской программы',
        'faq_h': 'Вопросы и ответы',
        'faq': [('Когда начисляются дни?', 'Сразу после того, как друг подтвердит почту. Вы оба получите письмо, дни видны в разделе «Тариф и оплата».'),
                ('У меня уже платный тариф. Что будет?', 'Дни добавятся к сроку текущей подписки. Если ваш тариф выше «Штурмана», он сохранится, просто станет длиннее.'),
                ('Сколько друзей можно пригласить?', 'Ограничения нет: дни за каждого друга складываются.'),
                ('Можно ли пригласить себя или второй аккаунт?', 'Нет. Ссылка не срабатывает для своего аккаунта, а один аккаунт можно привязать только к одному пригласившему.'),
                ('Друг уже зарегистрирован. Можно привязать его сейчас?', 'Нет, награда положена только за новый аккаунт, созданный по ссылке.'),
                ('Чем это отличается от партнерской программы?', 'Рефералка дарит дни тарифа вам и другу. Партнерская программа для агентств платит деньги: 30% с оплат клиентов.')],
        'lb_h': 'Лучшие участники', 'lb_p': 'Блок появляется, как только у программы есть первые награды.', 'lb_cols': ['Место', 'Участник', 'Приглашено', 'Получено дней'], 'lb_rows': [('Игорь В.', 'RU', 6, 180), ('Мария К.', 'RU', 4, 120), ('Участник скрыл имя', '', 3, 90), ('Алексей Д.', 'KZ', 2, 60), ('Анна С.', 'RU', 2, 60)], 'lb_me': 'Показывать меня в рейтинге (имя и первая буква фамилии)',
        'final_h': 'Ссылка появится сразу после регистрации',
        'final_p': 'Бесплатный аккаунт: 10 мониторов и 69 инструментов. Приглашайте коллег, и дни «Штурмана» будут накапливаться.',
        'note': 'Прототип для согласования. Ссылки ведут на настоящие страницы enterno.io; вход, почта друзей, код ссылки и счетчики вымышлены. Награды (30 и 14 дней), состав тарифов и условия партнерской программы взяты с сайта и из настроек 15.12.2026.',
    },
    'en': {
        'lang': 'en', 'file': 'en.html', 'other': 'index.html',
        'title': 'enterno.io: referral program, concept',
        'proto': 'Prototype of enterno.io/en/referral', 'proto_aria': 'Prototype state',
        'st_guest': 'Guest', 'st_empty': 'Signed in, no invites', 'st_full': 'Signed in, with invites',
        'eyebrow': 'Referral program',
        'h1': 'Invite your colleagues and get a month of Navigator for each one',
        'lead': 'Your friend gets 14 days of the Navigator plan, you get 30. Both rewards land the moment your friend confirms their email.',
        'cta_reg': 'Get your link', 'cta_login': 'I have an account',
        'guest_note': 'Signing up is free; your link appears right after you log in.',
        'link_label': 'Your link', 'copy': 'Copy', 'copied': 'Copied',
        'share_label': 'Send',
        'shares': [('send', 'X', 'https://x.com/intent/post?text={t}&url={u}'),
                   ('link', 'LinkedIn', 'https://www.linkedin.com/sharing/share-offsite/?url={u}'),
                   ('message-circle', 'WhatsApp', 'https://wa.me/?text={t}%20{u}'),
                   ('mail', 'Email', 'mailto:?subject={s}&body={t}%0A%0A{u}')],
        'qr': 'QR code', 'more': 'More', 'qr_alt': 'QR code of your referral link',
        'qr_hint': 'Point a phone camera at it to open sign-up with your link. Handy at meetups and conferences.',
        'share_text': 'Website monitoring and 69 checks in one dashboard. Get 14 days of the Navigator plan free with my link',
        'share_subject': 'Try enterno.io',
        'gift_you': 'You', 'gift_friend': 'Your friend', 'days30': '+30 days', 'days14': '+14 days',
        'gift_plan': 'of Navigator', 'gift_worth': 'A month of Navigator costs $19',
        'perks': ['150 monitors', 'Checks every minute', '90 days of history'],
        'stats_h': 'Your invites',
        'stats': [('users', 'Signed up via your link', '0', '3'),
                  ('mail-check', 'Confirmed their email', '0', '2'),
                  ('gift', 'Navigator days earned', '0', '60')],
        'empty_h': 'No one yet',
        'empty_p': 'Start with a ready-made message below: drop it in your team chat or send it to a colleague who runs a website.',
        'empty_cta': 'Pick a message',
        'hist': [('ma***@gmail.com', 'Dec 2, 2026', 3, 'Rewarded: you +30 days, friend +14'),
                 ('de***@outlook.com', 'Dec 9, 2026', 3, 'Rewarded: you +30 days, friend +14'),
                 ('k.***@studio.example', 'Dec 14, 2026', 2, 'Waiting for your friend to confirm their email')],
        'steps_short': ['Signed up', 'Confirmed email', 'Days added'],
        'hist_note': 'We only show part of your friends’ emails. Rewards are automatic, and you both get an email about it.',
        'how_h': 'How it works',
        'how': [('link', 'Send your link', 'Copy it or share it on X, LinkedIn, WhatsApp or by email. The code is unique to your account.'),
                ('user', 'Your friend signs up', 'They follow the link, create a free account and confirm their email.'),
                ('gift', 'You both get days', '30 days of Navigator for you, 14 for your friend. On a paid plan already? The days extend it.')],
        'calc_h': 'How much you can earn',
        'calc_lbl': 'How many colleagues you invite', 'calc_unit': ['colleague', 'colleagues', 'colleagues'],
        'calc_days': 'days of Navigator', 'calc_money': 'what that time would cost',
        'calc_note': 'Days add up for every friend. There is no cap on invites.',
        'rub': False, 'price': 19,
        'cmp_h': 'What Navigator gives you and your friend',
        'cmp_cols': ['', 'Free, Scout', 'With the reward, Navigator'],
        'cmp': [('Website monitors', '10', '150'), ('Check frequency', 'every 5 minutes', 'every minute'),
                ('API requests per day', '200', '10,000'), ('Tool checks', 'with a daily limit', 'basic ones unlimited')],
        'msg_h': 'Ready-made messages', 'msg_p': 'Pick who you are writing to: your link is already in the text.',
        'msgs': [('code', 'To a developer', 'Have a look at enterno.io: uptime and SSL monitoring, Telegram alerts, an API and an MCP server. My link gives you 14 days of the Navigator plan free: {u}'),
                 ('building-2', 'To a site owner', 'I use enterno.io to hear about downtime before customers do. It checks the site every minute and alerts you by Telegram and email. Try it with my link, the first 14 days of Navigator are free: {u}'),
                 ('users', 'To your team chat', 'If anyone needs website monitoring plus 69 checks (SSL, DNS, speed, SEO) in one dashboard: enterno.io. This link gives 14 days of the Navigator plan free: {u}')],
        'msg_copy': 'Copy text',
        'more_h': 'More ways', 'more_card': 'Social media image', 'more_badge': 'Badge for your website',
        'ag_eyebrow': 'For agencies and freelancers',
        'ag_h': 'Run websites for clients? Earn money, not days',
        'ag_p': 'The partner program pays 30% of what the clients you bring pay.',
        'ag_cols': [('gift', 'Referral program', ['For every user', 'Reward: days of the Navigator plan', 'Granted when a friend confirms their email']),
                    ('percent', 'Partner program', ['For agencies and freelancers', 'Reward: 30% of client payments', 'Applications are reviewed'])],
        'ag_cta': 'Partner program terms',
        'faq_h': 'Questions and answers',
        'faq': [('When do the days arrive?', 'Right after your friend confirms their email. You both get an email, and the days show up under Plan and billing.'),
                ('I am on a paid plan. What happens?', 'The days extend your current subscription. If your plan is above Navigator, you keep it; it just lasts longer.'),
                ('How many friends can I invite?', 'There is no cap: days add up for every friend.'),
                ('Can I invite myself or a second account?', 'No. The link does not work for your own account, and an account can be linked to one referrer only.'),
                ('My friend already has an account. Can I link them now?', 'No, the reward is only for a new account created through the link.'),
                ('How is this different from the partner program?', 'The referral program gives plan days to you and your friend. The partner program for agencies pays money: 30% of client payments.')],
        'lb_h': 'Top referrers', 'lb_p': 'This block appears as soon as the program has its first rewards.', 'lb_cols': ['Rank', 'Member', 'Invited', 'Days earned'], 'lb_rows': [('Igor V.', 'RU', 6, 180), ('Maria K.', 'RU', 4, 120), ('Hidden by member', '', 3, 90), ('Alex D.', 'KZ', 2, 60), ('Anna S.', 'RU', 2, 60)], 'lb_me': 'Show me in the ranking (first name and last initial)',
        'final_h': 'Your link appears right after you sign up',
        'final_p': 'A free account includes 10 monitors and 69 tools. Invite colleagues and your Navigator days add up.',
        'note': 'Prototype for review. Links go to real enterno.io pages; the sign-in, friends’ emails, the link code and counters are made up. Rewards (30 and 14 days), plan limits and partner terms were taken from the site and its settings on Dec 15, 2026.',
    },
}


def ico(name, cls='ico'):
    return f'<svg class="{cls}" aria-hidden="true"><use href="#i-{name}"></use></svg>'


def plural(n, forms, lang):
    if lang == 'en':
        return forms[0] if n == 1 else forms[1]
    n10, n100 = n % 10, n % 100
    if n10 == 1 and n100 != 11:
        return forms[0]
    if 2 <= n10 <= 4 and not 12 <= n100 <= 14:
        return forms[1]
    return forms[2]


def money(v, t):
    if t['rub']:
        return f'{v:,}'.replace(',', ' ') + ' ₽'
    return f'${v:,}'


def main_html(t, qr):
    e = escape
    u, txt, subj = quote(LINK, safe=''), quote(t['share_text'], safe=''), quote(t['share_subject'], safe='')
    shares = ''.join(
        f'<!--noindex--><a class="share" href="{e(h.format(u=u, t=txt, s=subj))}" target="_blank" rel="noopener noreferrer nofollow">{ico(i)}<span>{e(n)}</span></a><!--/noindex-->'
        if not h.startswith('mailto') else f'<a class="share" href="{e(h.format(u=u, t=txt, s=subj))}">{ico(i)}<span>{e(n)}</span></a>'
        for i, n, h in t['shares'])
    stats = ''.join(
        f'<div class="stat">{ico(i, "ico stat__i")}<b class="stat__v"><span class="v-empty">{a}</span><span class="v-full">{b}</span></b><span class="stat__l">{e(l)}</span></div>'
        for i, l, a, b in t['stats'])
    rows = ''
    for mail, date, done, label in t['hist']:
        steps = ''.join(f'<li class="{"on" if k < done else ""}">{ico("check", "ico ico--sm")}<span>{e(s)}</span></li>' for k, s in enumerate(t['steps_short']))
        rows += (f'<li class="inv"><div class="inv__who"><b>{e(mail)}</b><small>{e(date)}</small></div>'
                 f'<ol class="inv__steps" aria-label="{e(label)}">{steps}</ol><p class="inv__st{" inv__st--ok" if done == 3 else ""}">{e(label)}</p></li>')
    how = ''.join(f'<li class="step"><span class="step__n">{k + 1}</span><span class="tile">{ico(i)}</span><h3>{e(h)}</h3><p>{e(p)}</p></li>' for k, (i, h, p) in enumerate(t['how']))
    cmp_rows = ''.join(f'<tr><th scope="row">{e(a)}</th><td>{e(b)}</td><td class="hi">{e(c)}</td></tr>' for a, b, c in t['cmp'])
    msgs = ''.join(
        f'<article class="msg"><h3>{ico(i)}{e(h)}</h3><p class="msg__t" id="msg{k}">{e(m.format(u=LINK))}</p>'
        f'<button type="button" class="btn btn--ghost btn--sm" data-copy-from="msg{k}">{ico("copy", "ico ico--sm")}<span>{e(t["msg_copy"])}</span></button></article>'
        for k, (i, h, m) in enumerate(t['msgs']))
    ag = ''.join(f'<div class="ag__col"><h3>{ico(i)}{e(h)}</h3><ul>{"".join(f"<li>{ico(chr(99)+"heck", "ico ico--sm")}{e(x)}</li>" for x in li)}</ul></div>' for i, h, li in t['ag_cols'])
    faq = ''.join(f'<details class="faq__i"><summary>{e(q)}{ico("chevron-down", "ico chev")}</summary><p>{e(a)}</p></details>' for q, a in t['faq'])
    perks = ''.join(f'<li>{ico("check", "ico ico--sm")}{e(p)}</li>' for p in t['perks'])
    base = 'https://enterno.io' + ('/en' if t['lang'] == 'en' else '')
    calc_data = json.dumps({'unit': t['calc_unit'], 'price': t['price'], 'rub': t['rub'], 'lang': t['lang']}, ensure_ascii=False)
    return f'''<main id="main" class="ref" data-copied="{e(t['copied'])}">
  <div class="proto" role="group" aria-label="{e(t['proto_aria'])}">
    <span class="proto__l">{e(t['proto'])}</span>
    <button type="button" class="chip chip--sm" data-ref-state="guest" aria-pressed="true">{e(t['st_guest'])}</button><button type="button" class="chip chip--sm" data-ref-state="empty" aria-pressed="false">{e(t['st_empty'])}</button><button type="button" class="chip chip--sm" data-ref-state="full" aria-pressed="false">{e(t['st_full'])}</button>
  </div>

  <section class="hero" aria-labelledby="ref-h1">
    <div class="hero__copy">
      <p class="eyebrow">{ico('gift', 'ico ico--sm')}{e(t['eyebrow'])}</p>
      <h1 id="ref-h1">{e(t['h1'])}</h1>
      <p class="lead">{e(t['lead'])}</p>
      <div class="guest">
        <div class="hero__cta"><a class="btn btn--primary btn--lg" href="{base}/register">{e(t['cta_reg'])}</a><a class="btn btn--ghost btn--lg" href="{base}/login">{e(t['cta_login'])}</a></div>
        <p class="hint">{e(t['guest_note'])}</p>
      </div>
      <div class="member linkbox">
        <label class="linkbox__l" for="ref-link">{e(t['link_label'])}</label>
        <div class="linkbox__row"><input id="ref-link" class="linkbox__in" type="text" readonly value="{e(LINK)}"><button type="button" class="btn btn--primary" data-copy-from="ref-link">{ico('copy', 'ico ico--sm')}<span>{e(t['copy'])}</span></button></div>
        <p class="linkbox__share-l">{e(t['share_label'])}</p>
        <div class="shares">{shares}<button type="button" class="share" aria-expanded="false" aria-controls="qr-panel" data-qr>{ico('scan-line')}<span>{e(t['qr'])}</span></button><button type="button" class="share" data-native hidden data-title="{e(t['share_subject'])}" data-text="{e(t['share_text'])}">{ico('arrow-right-from-line')}<span>{e(t['more'])}</span></button></div>
        <div class="qr" id="qr-panel" hidden>{qr.replace('{qr_alt}', e(t['qr_alt']))}<p>{e(t['qr_hint'])}</p></div>
      </div>
    </div>
    <div class="hero__art" aria-hidden="true">
      <div class="ticket ticket--you"><span class="ticket__who">{e(t['gift_you'])}</span><b class="ticket__d">{e(t['days30'])}</b><span class="ticket__p">{e(t['gift_plan'])}</span></div>
      <div class="ticket ticket--friend"><span class="ticket__who">{e(t['gift_friend'])}</span><b class="ticket__d">{e(t['days14'])}</b><span class="ticket__p">{e(t['gift_plan'])}</span></div>
      <div class="plan-chip"><span>{e(t['gift_worth'])}</span><ul>{perks}</ul></div>
    </div>
  </section>

  <section class="sec member" aria-labelledby="st-h">
    <h2 id="st-h">{e(t['stats_h'])}</h2>
    <div class="stats">{stats}</div>
    <div class="empty only-empty">{ico('sparkles', 'ico empty__i')}<div><h3>{e(t['empty_h'])}</h3><p>{e(t['empty_p'])}</p></div><a class="btn btn--ghost" href="#msgs">{e(t['empty_cta'])}</a></div>
    <div class="only-full"><ul class="invs">{rows}</ul><p class="hint">{e(t['hist_note'])}</p></div>
  </section>

  <section class="sec" aria-labelledby="how-h"><h2 id="how-h">{e(t['how_h'])}</h2><ol class="steps">{how}</ol></section>

  <section class="sec split" aria-labelledby="calc-h">
    <div class="calc" data-calc='{e(calc_data)}'>
      <h2 id="calc-h">{e(t['calc_h'])}</h2>
      <label class="calc__l" for="calc-n">{e(t['calc_lbl'])}: <b><output id="calc-out" for="calc-n">3</output> <span id="calc-unit">{e(plural(3, t['calc_unit'], t['lang']))}</span></b></label>
      <input id="calc-n" class="calc__r" type="range" min="1" max="12" step="1" value="3">
      <div class="calc__res"><div><b id="calc-days">90</b><span>{e(t['calc_days'])}</span></div><div><b id="calc-money">{money(t['price'] * 3, t)}</b><span>{e(t['calc_money'])}</span></div></div>
      <p class="hint">{e(t['calc_note'])}</p>
    </div>
    <div class="cmp">
      <h2>{e(t['cmp_h'])}</h2>
      <div class="cmp__wrap"><table><thead><tr><th scope="col"><span class="sr">{e(t['cmp_cols'][0] or '—')}</span></th><th scope="col">{e(t['cmp_cols'][1])}</th><th scope="col" class="hi">{e(t['cmp_cols'][2])}</th></tr></thead><tbody>{cmp_rows}</tbody></table></div>
    </div>
  </section>

  <section class="sec member" id="msgs" aria-labelledby="msg-h" tabindex="-1">
    <h2 id="msg-h">{e(t['msg_h'])}</h2><p class="sec__p">{e(t['msg_p'])}</p>
    <div class="msgs">{msgs}</div>
    <div class="more"><span>{e(t['more_h'])}</span><a class="btn btn--ghost btn--sm" href="{base}/referral">{ico('download', 'ico ico--sm')}{e(t['more_card'])}</a><a class="btn btn--ghost btn--sm" href="{base}/badges">{ico('code', 'ico ico--sm')}{e(t['more_badge'])}</a></div>
  </section>

  <section class="sec ag" aria-labelledby="ag-h">
    <div class="ag__head"><p class="eyebrow eyebrow--alt">{ico('building-2', 'ico ico--sm')}{e(t['ag_eyebrow'])}</p><h2 id="ag-h">{e(t['ag_h'])}</h2><p class="sec__p">{e(t['ag_p'])}</p><a class="btn btn--ghost" href="{base}/partners">{e(t['ag_cta'])}</a></div>
    <div class="ag__cols">{ag}</div>
  </section>

  <section class="sec lb only-full" aria-labelledby="lb-h"><h2 id="lb-h">{e(t['lb_h'])}</h2><p class="sec__p">{e(t['lb_p'])}</p>
    <div class="cmp__wrap"><table class="lb__t"><thead><tr>{''.join(f'<th scope="col">{e(c)}</th>' for c in t['lb_cols'])}</tr></thead><tbody>{''.join(f'<tr><td class="lb__n">{k + 1}</td><td>{e(n)}{f' <span class="lb__c">{c}</span>' if c else ''}</td><td>{q}</td><td class="hi">+{d}</td></tr>' for k, (n, c, q, d) in enumerate(t['lb_rows']))}</tbody></table></div>
    <label class="lb__me member"><input type="checkbox" checked> <span>{e(t['lb_me'])}</span></label></section>

  <section class="sec faq" aria-labelledby="faq-h"><h2 id="faq-h">{e(t['faq_h'])}</h2><div class="faq__list">{faq}</div></section>

  <section class="sec final guest" aria-labelledby="fin-h"><h2 id="fin-h">{e(t['final_h'])}</h2><p class="sec__p">{e(t['final_p'])}</p><a class="btn btn--primary btn--lg" href="{base}/register">{e(t['cta_reg'])}</a></section>

  <p class="note">{e(t['note'])}</p>
</main>'''


def build(lang):
    t = T[lang]
    src = (HDR / t['file']).read_text(encoding='utf-8')
    head, rest = src.split('<main id="main">', 1)
    tail = rest.split('</main>', 1)[1]
    head = re.sub(r'<title>.*?</title>', f'<title>{escape(t["title"])}</title>', head)
    head = head.replace('<link rel="stylesheet" href="header.css">',
                        '<link rel="stylesheet" href="header.css">\n<link rel="stylesheet" href="ref.css">')
    head = head.replace(f'href="{t["file"]}"', 'href="#"').replace('href="index.html"', 'href="index.html"')
    syms = ''.join(f'<symbol id="i-{k}" viewBox="0 0 24 24">{SPRITE[k]}</symbol>' for k in ICONS if k in SPRITE and f'id="i-{k}"' not in head)
    head = head.replace('<body ', '<body data-refs="0" ', 1)
    sprite = f'<svg width="0" height="0" class="sprite-x" aria-hidden="true"><defs>{syms}</defs></svg>\n'
    tail = tail.replace('<script src="header.js"></script>', '<script src="header.js"></script>\n<script src="ref.js"></script>')
    out = head + sprite + main_html(t, QR) + tail
    for k in ICONS:
        assert k in SPRITE, k
    out = out.replace('30% с оплат клиентов 12 месяцев', '30% с оплат клиентов').replace('30% of client payments for 12 months', '30% of client payments')
    (D / t['file']).write_text(out, encoding='utf-8')
    print(t['file'], len(out))


QR = qr_svg()
for L in ('ru', 'en'):
    build(L)
