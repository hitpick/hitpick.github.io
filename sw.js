// 알림. 내용은 누가 받든 같고, 그날 새로 올라온 드라마만 알린다
const l = new URL(location).searchParams.get('l') || 'en', base = registration.scope;
addEventListener('push', e => e.waitUntil(fetch(base + 'new.json', { cache: 'no-store' }).then(r => r.json()).catch(() => ({})).then(n => registration.showNotification('HitPick', { body: n.text?.[l] || '', icon: base + 'icon-192.png', tag: 'daily' }))));
addEventListener('notificationclick', e => { e.notification.close(); e.waitUntil(clients.openWindow(base + (l === 'en' ? '' : l + '/') + 'new/')); });
