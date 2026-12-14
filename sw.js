/* 闪小米五行珠宝设计助手 · Service Worker
   策略：网络优先（保证页面与名单始终最新），离线回退缓存。
   keys.json 刻意不缓存 —— 名单若被撤销必须立刻失效，离线时页面自动回退总密码。 */
var CACHE = 'shanxiaomi-v9';
var CORE = [
  './', './index.html', './install.html',
  './manifest.json?sharecode=LB4WTSTLMX&v=3',
  './sxm-icon-192.png?sharecode=LB4WTSTLMX&v=20261214',
  './sxm-icon-512.png?sharecode=LB4WTSTLMX&v=20261214',
  './sxm-ios-icon-180.png?sharecode=LB4WTSTLMX&v=20261214',
  './sxm-icon-maskable-512.png?sharecode=LB4WTSTLMX&v=20261214'
];

self.addEventListener('install', function(e){
  e.waitUntil(
    caches.open(CACHE).then(function(c){
      return Promise.all(CORE.map(function(u){
        return c.add(u).catch(function(){ return null; });   /* 单个资源失败不阻断安装 */
      }));
    }).then(function(){ return self.skipWaiting(); })
  );
});

self.addEventListener('activate', function(e){
  e.waitUntil(
    caches.keys().then(function(ks){
      return Promise.all(ks.filter(function(k){ return k !== CACHE; }).map(function(k){ return caches.delete(k); }));
    }).then(function(){ return self.clients.claim(); })
  );
});

self.addEventListener('fetch', function(e){
  var req = e.request;
  if(req.method !== 'GET') return;
  var url;
  try { url = new URL(req.url); } catch(err){ return; }
  if(url.origin !== self.location.origin) return;
  if(url.pathname.indexOf('keys.json') !== -1) return;   /* 名单永不缓存 */

  e.respondWith(
    fetch(req).then(function(res){
      if(res && res.status === 200 && res.type === 'basic'){
        var copy = res.clone();
        /* 导航请求（?k=xxx 专属链接）统一缓存到 index.html，避免每人一条缓存膨胀 */
        var key = (req.mode === 'navigate') ? new URL('./index.html', self.location.origin).href : req;
        caches.open(CACHE).then(function(c){ c.put(key, copy); });
      }
      return res;
    }).catch(function(){
      return caches.match(req).then(function(r){ return r || caches.match('./index.html'); });
    })
  );
});
