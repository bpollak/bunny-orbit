"""Writes the three pages. Set SITE to the custom domain once it is live, then run: python3 build.py"""
import json
SITE='https://bpollak.github.io/bunny-orbit/'
CONTACT='https://brettcpollak.com/contact'
def page(path,title,desc,body,script='',ld=''):
    up='../' if path else ''
    here=SITE+path
    html=f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{here}">
<meta property="og:type" content="website"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">
<meta property="og:url" content="{here}"><meta property="og:image" content="{SITE}assets/share.png"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0d1142">
<link rel="icon" href="{up}assets/icon.png"><link rel="apple-touch-icon" href="{up}assets/icon.png">
<link rel="preload" href="{up}assets/fredoka.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{up}style.css">{ld}
</head>
<body class="{'home' if not path else 'text'}">
<a class="skip" href="#main">Skip to content</a>
<header><a class="logo" href="{up or './'}" aria-label="Bunny Orbit home">Bunny <span>Orbit</span></a>
<nav aria-label="Main"><a href="{up}#games">Games</a><a href="{up}support/">Support</a></nav></header>
<main id="main">{body}</main>
<footer><p>Bunny Orbit is made by <a href="https://brettcpollak.com">Brett Pollak</a>.</p>
<nav aria-label="Footer"><a href="{up}support/">Support</a><a href="{up}privacy/">Privacy</a></nav></footer>{script}
</body>
</html>
'''
    open((path or '')+'index.html','w').write(html)

games=[('hop','Moon Hop',54,'Tap on each mint arc to jump one orbit closer to the moon.'),
('sling','Star Sling',18,'Shoot a star into every mint slot on the wheel.'),
('flip','Switchback',18,'Every hit reverses the spin.'),
('twin','Twin Stars',18,'One tap fires both ways. Line up a pair.'),
('eclipse','Eclipse',18,'Find the gaps between moving red shields.'),
('lane','Lane Leap',18,'Switch orbits to catch gold stars and dodge rocks.'),
('gravity','Gravity Flip',18,'Flip between two rails to collect every crystal.'),
('comet','Comet Dash',18,'Hold to rise, let go to dive.'),
('orbit','Orbit Breaker',18,'Launch from planet to planet until you reach the moon.')]
bunnies=[('Snow','Yours from the start'),('Astronaut','Clear 10 levels'),('Ninja','Earn 30 stars'),('Golden','Perfect 10 levels'),
('Galaxy','Clear the first chapter of six games'),('Shadow','Beat 5 bosses'),('Rainbow','Clear 7 Daily Hops'),('Legendary Moon','Clear all 144 levels in the first six games')]
g=''.join(f'<li><img src="assets/game-{k}.webp" width="96" height="96" alt="" loading="lazy"><div><h3>{n}</h3><p>{d}</p><small>{c} levels</small></div></li>' for k,n,c,d in games)
b=''.join(f'<li><img src="assets/bunny-{i}.webp" width="160" height="160" alt="" loading="lazy"><h3>{n}</h3><p>{d}</p></li>' for i,(n,d) in enumerate(bunnies))
home=f'''
<section class="hero">
<div class="pitch"><h1>One tap to the moon</h1>
<p class="lead">Bunny Orbit is nine one-tap games, 198 levels and one very sleepy moon.</p>
<p class="soon">Coming soon to iPhone and iPad</p></div>
<div class="demo"><canvas id="orbit" width="960" height="960" role="img" aria-label="A bunny circles a sleeping moon. Tap when it reaches the mint arc."></canvas>
<button id="hop" type="button">Tap to hop</button><p id="say" role="status">Tap when the bunny is on the mint arc</p></div>
</section>
<section id="games" class="band"><h2>Nine games, all open from the start</h2>
<ul class="games">{g}</ul></section>
<section class="shots" aria-label="Bunny Orbit on iPad and iPhone"><div class="devices">
<img class="ipad" src="assets/ipad-lane.webp" width="1600" height="1200" alt="A Lane Leap boss level on iPad in landscape, with the controls beside the board" loading="lazy">
<img class="phone" src="assets/iphone-hop.webp" width="720" height="1564" alt="A Moon Hop level on iPhone" loading="lazy"></div>
<div class="about"><h2>Good for two minutes. Or twenty.</h2>
<p>A run takes seconds and a retry takes one tap. Longer levels save your progress halfway, and Slow mode is there when you want it.</p>
<p>Plays offline, with no ads and no account. Sign in to Game Center only if you want to compete.</p></div></section>
<section class="band daily"><div><h2>Something new every midnight</h2>
<p>Daily Hop builds a fresh course from one of the nine games, often with a twist like gusting wind or a slow, floaty moonwalk. Miss a day and your streak survives, once a week.</p></div>
<div><h2>One score for everything</h2>
<p>Stars, perfect clears, 33 boss gems, dailies and achievements all add up to your Moon Score. Compare it with friends or the world.</p></div></section>
<section class="den"><h2>Eight bunnies to unlock</h2><ul class="bunnies">{b}</ul>
<p>Boss gems also open trails, scarves and new faces for the moon.</p></section>
<section class="last"><img src="assets/moon-awake.webp" width="300" height="300" alt="" loading="lazy"><h2>The moon is nearly awake</h2><p>Bunny Orbit is in testing now and will be on the App Store for iPhone and iPad.</p></section>'''
ld='\n<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"VideoGame","name":"Bunny Orbit","url":SITE,"image":SITE+"assets/share.png","description":"Nine one-tap games and 198 levels for iPhone and iPad.","gamePlatform":["iPhone","iPad"],"operatingSystem":"iOS 17 or later","applicationCategory":"GameApplication","author":{"@type":"Person","name":"Brett Pollak","url":"https://brettcpollak.com"}})+'</script>'
page('','Bunny Orbit: nine one-tap games for iPhone and iPad','Hop a bunny to the moon. Nine one-tap games, 198 levels, a new course every day. Coming soon to iPhone and iPad.',home,'\n<script src="play.js"></script>',ld)

page('support/','Bunny Orbit support','How to play Bunny Orbit, keep your progress, use Game Center and get help.',f'''
<h1>Support</h1>
<p class="lead">Can’t find it here? <a href="{CONTACT}">Send a message</a> and say which iPhone or iPad you have.</p>
<h2>How do I play?</h2><p>Most games use one tap anywhere on the screen. Mint green is always your target and red is always trouble. Each game shows a one-line instruction under the button.</p>
<h2>How do I earn three stars?</h2><p>Finish a level for one star, then hit every target dead center for all three. You get two for coming close, and Moon Hop is the most forgiving about that. In Lane Leap, accuracy means no extra lane switches.</p>
<h2>A level is too hard</h2><p>After three misses, tap <b>Practice</b> to rehearse at a slower pace. You can also turn on <b>Slow mode</b> in Settings on the Home screen. Slow mode still earns stars. Full-speed bonuses and daily ranking points need it off.</p>
<h2>What does “From halfway” mean?</h2><p>Levels with eight or more targets save your place at the middle. Continuing from there earns up to two stars. Use the restart button to try again for three.</p>
<h2>Will my progress move to a new device?</h2><p>Yes, if you’re signed in to iCloud with iCloud Drive on. Your best scores sync between your iPhone and iPad. Open Bunny Orbit once on the old device while it’s online, then open it on the new one.</p>
<h2>My streak ended</h2><p>Daily Hop changes at midnight where you are. You can miss one day and keep your streak, once every seven days. Missing two days in a row, or missing another day too soon, starts it over. Your best streak is always kept.</p>
<h2>Game Center isn’t showing my score</h2><p>Open <b>Compete</b> and choose <b>World ranking</b> to connect. If nothing happens, check that you’re signed in under Settings &gt; Game Center on your device. The shared daily ranking changes over at 08:00 UTC, so it may not match your own midnight.</p>
<h2>How do I turn off the reminder?</h2><p>Go to Settings on the Bunny Orbit Home screen, or Settings &gt; Notifications &gt; Bunny Orbit on your device. There’s no reminder unless you asked for one.</p>''')

page('privacy/','Bunny Orbit privacy policy','What Bunny Orbit saves, what syncs through iCloud and Game Center, and what this website collects.',f'''
<h1>Privacy policy</h1><p class="lead">Bunny Orbit doesn’t send your information to the developer. There are no ads, no analytics and no accounts to create.</p>
<p>Effective December 30, 2026. This covers the Bunny Orbit app for iPhone and iPad, this website, and messages you send to Brett Pollak, the developer.</p>
<h2>On your device</h2><p>The app stores your scores, stars, streaks, unlocked items and settings on your device. It doesn’t ask for your location, contacts, photos, camera or microphone.</p>
<h2>iCloud</h2><p>If you’re signed in to iCloud, Bunny Orbit keeps a copy of your best scores and unlocks in your own iCloud account so they can sync between your devices. The developer can’t see it.</p>
<h2>Game Center</h2><p>Game Center is optional. If you connect by opening a leaderboard or challenge, the app sends your scores and achievements to Apple, and reconnects when you open it again. Other players may see your scores and Game Center profile, depending on your Game Center settings. To stop, sign out of Game Center in your device’s Settings.</p>
<h2>Reminders</h2><p>If you turn on the Daily Hop reminder, your device schedules it. Nothing is sent to a server.</p>
<h2>Sharing a result</h2><p>When you choose Share, the app makes a picture of your result and opens the share sheet. You decide where it goes.</p>
<h2>Apple and TestFlight</h2><p>Apple handles downloads under its <a href="https://www.apple.com/legal/privacy/">privacy policy</a>. If you test a beta, TestFlight shares crash logs, usage information and any feedback you send with Apple and the developer.</p>
<h2>This website</h2><p>The site has no cookies, ads or analytics, and serves its own fonts and images. It’s hosted on GitHub Pages, which logs visitors’ IP addresses for security. See the <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement">GitHub privacy statement</a>.</p>
<h2>Contacting support</h2><p>The <a href="{CONTACT}">contact form</a> is on brettcpollak.com. It shares your name, email address and message with the developer, who uses them only to reply and fix problems. You can ask for your message to be deleted at any time.</p>
<h2>Deleting your data</h2><p>Deleting the app removes what’s on that device. A copy of your scores can stay in your iCloud account, so they return if you reinstall. Apple holds any Game Center scores you’ve sent. The developer has no copy of either. If you want help removing them, <a href="{CONTACT}">send a message</a>.</p>
<h2>Changes</h2><p>If this policy changes, the new version will be posted here with a new date.</p>''')
open('404.html','w').write(f'<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Page not found · Bunny Orbit</title><link rel="stylesheet" href="{SITE}style.css"><body class="text"><main><h1>That page drifted off</h1><p><a href="{SITE}">Back to Bunny Orbit</a></p></main></body></html>')
open('robots.txt','w').write(f'User-agent: *\nAllow: /\nSitemap: {SITE}sitemap.xml\n')
open('sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{SITE}{p}</loc></url>' for p in ('','support/','privacy/'))+'</urlset>\n')
